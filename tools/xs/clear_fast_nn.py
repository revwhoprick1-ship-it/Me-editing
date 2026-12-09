#!/usr/bin/env python3
"""Fast neural CLEAR CC grader (~600x faster than full clear_cc.py, beating AE MAE).

Architecture (ClearResNetV9):
  1. Zero-OpenCV C++ front-end + shared pyramid (clear_v9_prepare):
     - Computes full-res Ly, separable blurs g0 (0.7) / g1 (1.5), 1/2-res g2 (3.0) / g3 (6.0),
       exact BL=(4,12,40,120,300) + r2 folded into planar 1/4-res mb4 (12, h4, w4),
       and 1/8-res NHWC CNN input x8 (h8, w8, 20) = [a8, p8, BLC8(6,20,60,180), yy8-.5, xx8-.5].
  2. 4-layer residual dilated GELU CNN (c=48, d=1,2,4,1) at 1/8 res in zero-copy AMX-BF16 NHWC
     (~4.8 ms/frame at 1080p) predicts 19-ch grid (3x3 affine A, quadratic Q*p*(1-p), bias b,
     and 4-band spatial soft-clipped detail modulators).
  3. Gather-free 2x/4x/8x AVX-512 C++ kernel (clear_v9_apply_bf16) applies exact W4 + CNN grid +
     4-band nonlinear detail directly u8 -> u8.

CLI (same as clear_cc.py / whdr_cc.py):
  clear_fast_nn.py src ss dur out [pre_vf] [--mix X]
"""
import os
# Prevent OpenMP busy-spinning from starving concurrent C++/ffmpeg threads (must precede torch import)
os.environ.setdefault('GOMP_SPINCOUNT', '0')
os.environ.setdefault('OMP_WAIT_POLICY', 'PASSIVE')
os.environ.setdefault('KMP_BLOCKTIME', '0')

import sys, ctypes, hashlib, pickle, queue, subprocess, threading
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F

HERE = os.path.join(os.path.dirname(__file__), 'clear')


class ClearResNetV9(nn.Module):
    def __init__(self, c=48):
        super().__init__()
        self.c = c
        self.stem = nn.Conv2d(20, c, 3, padding=1)
        self.c1 = nn.Conv2d(c, c, 3, padding=2, dilation=2)
        self.c2 = nn.Conv2d(c, c, 3, padding=4, dilation=4)
        self.c3 = nn.Conv2d(c, c, 3, padding=1)
        self.head = nn.Conv2d(c, 19, 1)
        self.det_w = nn.Parameter(torch.zeros(4, 3, 4))
        self.raw_alpha = nn.Parameter(torch.tensor([3.0, 3.0, 3.0, 3.0]))

    def forward(self, x8):
        h = F.gelu(self.stem(x8))
        h.add_(F.gelu(self.c1(h)))
        h.add_(F.gelu(self.c2(h)))
        h.add_(F.gelu(self.c3(h)))
        return self.head(h)


def _load_cpp_kernel():
    src_path = os.path.join(HERE, 'clear_fast_kernel.cpp')
    h = hashlib.sha1(open(src_path, 'rb').read()).hexdigest()[:12]
    so_path = f'/tmp/clear_fast_kernel_{h}.so'
    if not os.path.exists(so_path):
        tmp_so = f'{so_path}.{os.getpid()}.tmp'
        subprocess.run(
            ['g++', '-O3', '-march=native', '-ffast-math', '-mrecip=all', '-pthread', '-shared', '-fPIC', src_path, '-o', tmp_so],
            check=True,
        )
        os.replace(tmp_so, so_path)
    lib = ctypes.CDLL(so_path)
    fp = ctypes.c_void_p
    lib.clear_v9_prepare.argtypes = [fp] * 15 + [ctypes.c_int] * 8 + [ctypes.c_float, ctypes.c_int]
    lib.clear_v9_apply_bf16.argtypes = [fp] * 13 + [ctypes.c_int] * 8 + [ctypes.c_float, ctypes.c_int]
    lib.clear_v9_apply_bf16_yuv420.argtypes = [fp] * 13 + [ctypes.c_int] * 8 + [ctypes.c_float, ctypes.c_int]
    return lib


class FastClearGrader:
    def __init__(self, nthreads=None):
        if nthreads is None:
            nthreads = int(os.environ.get('CLEAR_THREADS', str(max(1, (os.cpu_count() or 4)))))
        self.nthreads = max(1, int(nthreads))
        torch.set_num_threads(self.nthreads)

        W4 = pickle.load(open(os.path.join(HERE, 'clear_model4.pkl'), 'rb'))['W'].astype(np.float32)
        self.W_poly_T = np.ascontiguousarray(W4[0:20].T)             # (3, 20)
        self.W_bl = np.ascontiguousarray(W4[20:55])                  # (35, 3)
        self.W_sig_flat = np.ascontiguousarray(W4[55:71].reshape(4, 12))
        self.W_r2 = np.ascontiguousarray(W4[71:75])                  # (4, 3)

        ckpt = torch.load(os.path.join(HERE, 'clearnn.pt'), map_location='cpu', weights_only=False)
        net = ClearResNetV9(c=ckpt.get('c', 48))
        net.load_state_dict(ckpt['state_dict'])
        net.eval()
        self.det_w = np.ascontiguousarray(ckpt['det_w'].numpy().astype(np.float32).reshape(4, 12))
        self.alphas = np.ascontiguousarray(ckpt['alphas'].numpy().astype(np.float32))

        net = net.to(dtype=torch.bfloat16)
        for mod in (net.stem, net.c1, net.c2, net.c3, net.head):
            mod.to(memory_format=torch.channels_last)
        self.net = net
        self.lib = _load_cpp_kernel()
        self._cache = {}

    def _get_state(self, H, W):
        key = (H, W)
        st = self._cache.get(key)
        if st is not None:
            return st
        h2, w2 = H // 2, W // 2
        h4, w4 = H // 4, W // 4
        h8, w8 = H // 8, W // 8
        s = float(min(H, W))
        ox = (W - s) * 0.5
        oy = (H - s) * 0.5

        yy4 = ((np.arange(h4, dtype=np.float32) + 0.5) * (H / h4) - oy) / s
        xx4 = ((np.arange(w4, dtype=np.float32) + 0.5) * (W / w4) - ox) / s
        YY4, XX4 = np.meshgrid(yy4, xx4, indexing='ij')
        r2_4 = (((XX4 - 0.5) * 2.0) ** 2 + ((YY4 - 0.5) * 2.0) ** 2)[..., None].astype(np.float32)
        B4_r2 = r2_4 @ self.W_r2[0:1]
        M4_r2 = (r2_4[..., None] * self.W_r2[1:4][None, None, :, :]).reshape(h4, w4, 9)
        mb4_r2 = np.ascontiguousarray(np.concatenate([M4_r2, B4_r2], axis=2).astype(np.float32))

        yy8 = ((np.arange(h8, dtype=np.float32) + 0.5) * (H / h8) - oy) / s
        xx8 = ((np.arange(w8, dtype=np.float32) + 0.5) * (W / w8) - ox) / s
        YY8, XX8 = np.meshgrid(yy8, xx8, indexing='ij')
        coords8 = np.ascontiguousarray(np.stack([YY8 - 0.5, XX8 - 0.5], axis=2).astype(np.float32))

        st = dict(
            h2=h2, w2=w2, h4=h4, w4=w4, h8=h8, w8=w8, scale_s=s / 1080.0,
            mb4_r2=mb4_r2, coords8=coords8,
            mb4_planar=np.empty((12, h4, w4), dtype=np.float32),
            x8_nhwc=np.empty((1, h8, w8, 20), dtype=np.float32),
            ly=np.empty((H, W), dtype=np.float32),
            g0=np.empty((H, W), dtype=np.float32),
            g1=np.empty((H, W), dtype=np.float32),
            tmp0=np.empty((H, W), dtype=np.float32),
            tmp1=np.empty((H, W), dtype=np.float32),
            ly2=np.empty((h2, w2), dtype=np.float32),
            g2_h2=np.empty((h2, w2), dtype=np.float32),
            g3_h2=np.empty((h2, w2), dtype=np.float32),
            out_u8=np.empty((H, W, 3), dtype=np.uint8),
        )
        self._cache[key] = st
        return st

    @torch.no_grad()
    def grade_u8(self, a_u8, mix=1.0, out=None):
        a_u8 = np.ascontiguousarray(a_u8, dtype=np.uint8)
        H, W = a_u8.shape[:2]
        st = self._get_state(H, W)
        h2, w2, h4, w4, h8, w8 = st['h2'], st['w2'], st['h4'], st['w4'], st['h8'], st['w8']

        # 1. All-in-one zero-OpenCV C++ prepare: ly, g0..g3, shared pyramid, mb4_planar, x8_nhwc
        self.lib.clear_v9_prepare(
            a_u8.ctypes.data, st['ly'].ctypes.data, st['g0'].ctypes.data, st['g1'].ctypes.data,
            st['tmp0'].ctypes.data, st['tmp1'].ctypes.data, st['ly2'].ctypes.data,
            st['g2_h2'].ctypes.data, st['g3_h2'].ctypes.data,
            st['mb4_planar'].ctypes.data, st['x8_nhwc'].ctypes.data,
            st['mb4_r2'].ctypes.data, st['coords8'].ctypes.data,
            self.W_bl.ctypes.data, self.W_poly_T.ctypes.data,
            H, W, h2, w2, h4, w4, h8, w8, float(st['scale_s']), self.nthreads,
        )

        # 2. Zero-copy AMX-BF16 1/8-res CNN -> uint16 NHWC output (~4.8 ms)
        x8_t = torch.from_numpy(st['x8_nhwc']).to(torch.bfloat16).permute(0, 3, 1, 2)
        g19_u16 = self.net(x8_t).permute(0, 2, 3, 1).view(torch.uint16).numpy()

        # 3. Gather-free 2x/4x/8x AVX-512 apply (u8 -> u8)
        dst = st['out_u8'] if out is None else out
        self.lib.clear_v9_apply_bf16(
            a_u8.ctypes.data, st['ly'].ctypes.data, st['g0'].ctypes.data, st['g1'].ctypes.data,
            st['g2_h2'].ctypes.data, st['g3_h2'].ctypes.data,
            st['mb4_planar'].ctypes.data, g19_u16.ctypes.data,
            self.W_poly_T.ctypes.data, self.W_sig_flat.ctypes.data,
            self.det_w.ctypes.data, self.alphas.ctypes.data, dst.ctypes.data,
            H, W, h2, w2, h4, w4, h8, w8, float(mix), self.nthreads,
        )
        return dst.copy() if out is None else dst

    @torch.no_grad()
    def grade_u8_to_yuv420(self, a_u8, out_yuv, mix=1.0):
        a_u8 = np.ascontiguousarray(a_u8, dtype=np.uint8)
        H, W = a_u8.shape[:2]
        st = self._get_state(H, W)
        h2, w2, h4, w4, h8, w8 = st['h2'], st['w2'], st['h4'], st['w4'], st['h8'], st['w8']

        self.lib.clear_v9_prepare(
            a_u8.ctypes.data, st['ly'].ctypes.data, st['g0'].ctypes.data, st['g1'].ctypes.data,
            st['tmp0'].ctypes.data, st['tmp1'].ctypes.data, st['ly2'].ctypes.data,
            st['g2_h2'].ctypes.data, st['g3_h2'].ctypes.data,
            st['mb4_planar'].ctypes.data, st['x8_nhwc'].ctypes.data,
            st['mb4_r2'].ctypes.data, st['coords8'].ctypes.data,
            self.W_bl.ctypes.data, self.W_poly_T.ctypes.data,
            H, W, h2, w2, h4, w4, h8, w8, float(st['scale_s']), self.nthreads,
        )

        x8_t = torch.from_numpy(st['x8_nhwc']).to(torch.bfloat16).permute(0, 3, 1, 2)
        g19_u16 = self.net(x8_t).permute(0, 2, 3, 1).view(torch.uint16).numpy()

        self.lib.clear_v9_apply_bf16_yuv420(
            a_u8.ctypes.data, st['ly'].ctypes.data, st['g0'].ctypes.data, st['g1'].ctypes.data,
            st['g2_h2'].ctypes.data, st['g3_h2'].ctypes.data,
            st['mb4_planar'].ctypes.data, g19_u16.ctypes.data,
            self.W_poly_T.ctypes.data, self.W_sig_flat.ctypes.data,
            self.det_w.ctypes.data, self.alphas.ctypes.data, out_yuv.ctypes.data,
            H, W, h2, w2, h4, w4, h8, w8, float(mix), self.nthreads,
        )
        return out_yuv

    def grade(self, a, mix=1.0):
        a_u8 = (np.clip(a, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)
        return self.grade_u8(a_u8, mix=mix).astype(np.float32) * (1.0 / 255.0)


_GRADER = None


def get_grader():
    global _GRADER
    if _GRADER is None:
        _GRADER = FastClearGrader()
    return _GRADER


def grade(a, mix=1.0):
    return get_grader().grade(a, mix=mix)


def grade_u8(a_u8, mix=1.0, out=None):
    return get_grader().grade_u8(a_u8, mix=mix, out=out)


def _probe_video(src):
    out = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0',
         '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', src],
        capture_output=True, text=True, check=True,
    ).stdout.strip().splitlines()[0]
    w, h, fps = out.split(',')
    return int(w), int(h), fps.strip()


def _read_exact(stream, mv):
    n = len(mv)
    got = 0
    while got < n:
        r = stream.readinto(mv[got:])
        if not r:
            return False
        got += r
    return True


def main():
    a = sys.argv[1:]
    mix = 1.0
    if '--mix' in a:
        i = a.index('--mix')
        mix = float(a[i + 1])
        del a[i:i + 2]
    src, ss, dur, out = a[:4]
    pre = a[4] if len(a) > 4 else None

    src_w, src_h, fps = _probe_video(src)
    if src_h > src_w:
        W, H = 1080, 1920
    else:
        W, H = 1920, 1080

    # Default CLI thread split tuned for 4 cores: 4 grade + 2 dec + 2 enc (zero spin-wait)
    if 'CLEAR_THREADS' not in os.environ:
        os.environ['CLEAR_THREADS'] = str(os.cpu_count() or 4)
    grader = get_grader()

    vf_parts = []
    if pre:
        vf_parts.append(pre)
    if pre or src_w != W or src_h != H:
        vf_parts.append(f'scale={W}:{H}')

    dec_threads = os.environ.get('CLEAR_DEC_THREADS', '2')
    enc_threads = os.environ.get('CLEAR_ENC_THREADS', '2')

    dec_cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-threads', dec_threads, '-ss', ss, '-i', src, '-t', dur, '-an']
    if vf_parts:
        dec_cmd += ['-vf', ','.join(vf_parts)]
    dec_cmd += ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']

    enc_cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p',
               '-s', f'{W}x{H}', '-r', fps, '-i', '-',
               '-threads', enc_threads, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out]

    dec = subprocess.Popen(dec_cmd, stdout=subprocess.PIPE, bufsize=0)
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE, bufsize=0)

    # Zero-copy 5-slot ring buffers (keep prev_in pinned; write yuv420p directly to libx264!)
    SLOTS = 5
    yuv_bytes = H * W * 3 // 2
    in_bufs = [np.empty((H, W, 3), dtype=np.uint8) for _ in range(SLOTS)]
    out_bufs = [np.empty(yuv_bytes, dtype=np.uint8) for _ in range(SLOTS)]
    in_mvs = [memoryview(b).cast('B') for b in in_bufs]
    out_mvs = [memoryview(b).cast('B') for b in out_bufs]

    in_free = queue.Queue()
    in_ready = queue.Queue()
    out_free = queue.Queue()
    out_ready = queue.Queue()
    for i in range(SLOTS):
        in_free.put(i)
        out_free.put(i)

    err = []

    def reader():
        try:
            while True:
                idx = in_free.get()
                if not _read_exact(dec.stdout, in_mvs[idx]):
                    break
                in_ready.put(idx)
        except Exception as e:
            err.append(e)
        finally:
            in_ready.put(None)

    def writer():
        try:
            while True:
                idx = out_ready.get()
                if idx is None:
                    break
                enc.stdin.write(out_mvs[idx])
                out_free.put(idx)
        except Exception as e:
            err.append(e)
        finally:
            try:
                enc.stdin.close()
            except Exception:
                pass

    rt = threading.Thread(target=reader, daemon=True)
    wt = threading.Thread(target=writer, daemon=True)
    rt.start()
    wt.start()

    prev_in_idx = None
    prev_out_copy = None
    while True:
        in_idx = in_ready.get()
        if in_idx is None:
            break
        frame = in_bufs[in_idx]
        is_static = False
        if prev_in_idx is not None:
            pframe = in_bufs[prev_in_idx]
            if np.array_equal(frame[::64, ::64], pframe[::64, ::64]) and np.array_equal(frame, pframe):
                is_static = True

        out_idx = out_free.get()
        if is_static:
            if prev_out_copy is None:
                grader.grade_u8_to_yuv420(frame, out_bufs[out_idx], mix=mix)
                prev_out_copy = out_bufs[out_idx].copy()
            else:
                np.copyto(out_bufs[out_idx], prev_out_copy)
            in_free.put(in_idx)
        else:
            grader.grade_u8_to_yuv420(frame, out_bufs[out_idx], mix=mix)
            prev_out_copy = None
            if prev_in_idx is not None:
                in_free.put(prev_in_idx)
            prev_in_idx = in_idx
        out_ready.put(out_idx)

    if prev_in_idx is not None:
        in_free.put(prev_in_idx)

    out_ready.put(None)
    rt.join()
    wt.join()
    enc.wait()
    dec.wait()
    if err:
        raise err[0]


if __name__ == '__main__':
    main()
