"""CLEAR CC (After Effects preset footage/packs/aepack/CLEAR_CC.ffx: Sapphire Sharpen, BCC Unsharp Mask,
3x Magic Bullet Looks, Hue/Sat, Brightness & Contrast) imitation.
Model: color/spatial linear fit (tools/xs/clear/clear_model4.pkl) + small CNN (tools/xs/clear/cnn.pt), both trained on
pixel-aligned pairs of the source episode vs the user's own AE render (~2.5/255 mean error on those frames).
The model was trained on the 1080x1080 centre square of the 1920x1080 frame; coordinates are kept relative to it.
CLI (same as whdr_cc.py): clear_cc.py src ss dur out [pre_vf] [--mix X]
"""
import os, sys, subprocess, pickle
import numpy as np, cv2, torch, torch.nn as nn
sys.path.insert(0, os.path.dirname(__file__)); from fit_cc import feats
HERE = os.path.join(os.path.dirname(__file__), 'clear')
W4 = pickle.load(open(f'{HERE}/clear_model4.pkl', 'rb'))['W']
BL = (4, 12, 40, 120, 300); SIG = (0.7, 1.5, 3, 6); BLC = (6, 20, 60, 180)


def coords(H, W):
    s = H; ox = (W - H) / 2   # centre square of side H
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return yy / s, (xx - ox) / s   # 0..1 inside the square


def X_of(a, yy, xx):
    H = a.shape[0]; s = H / 1080; f = a.reshape(-1, 3); cols = [feats(f)]; Ly = a.mean(2)
    for sg in BL:
        g = cv2.GaussianBlur(a, (0, 0), sg * s).reshape(-1, 3); cols += [g, g * f, g.mean(1, keepdims=True) ** 2]
    prev = Ly
    for sg in SIG:
        g = cv2.GaussianBlur(Ly, (0, 0), sg * s); d = (prev - g).reshape(-1, 1); cols += [d, d * f]; prev = g
    r2 = (((xx - .5) * 2) ** 2 + ((yy - .5) * 2) ** 2).reshape(-1, 1)
    cols += [r2, r2 * f]
    return np.concatenate(cols, 1).astype(np.float32)


class Net(nn.Module):
    def __init__(s, ci=20, c=32):
        super().__init__()
        s.f = nn.Sequential(nn.Conv2d(ci, c, 3, padding=1), nn.GELU(), nn.Conv2d(c, c, 3, padding=2, dilation=2), nn.GELU(),
                            nn.Conv2d(c, c, 3, padding=4, dilation=4), nn.GELU(), nn.Conv2d(c, c, 3, padding=8, dilation=8), nn.GELU(),
                            nn.Conv2d(c, c, 3, padding=1), nn.GELU(), nn.Conv2d(c, 3, 1))
    def forward(s, x): return x[:, 3:6] + 0.3 * s.f(x)


NET = None
def grade(a):
    global NET
    if NET is None:
        NET = Net(); NET.load_state_dict(torch.load(f'{HERE}/cnn.pt')); NET.eval()
    H, W = a.shape[:2]; s = H / 1080; yy, xx = coords(H, W)
    p = np.clip(X_of(a, yy, xx) @ W4, 0, 1).reshape(a.shape)
    ch = [a, p] + [cv2.GaussianBlur(a, (0, 0), sg * s) for sg in BLC] + [np.stack([yy - .5, xx - .5], 2)]
    x = torch.from_numpy(np.concatenate(ch, 2).transpose(2, 0, 1).astype(np.float32))[None]
    with torch.no_grad(): y = NET(x)[0].numpy().transpose(1, 2, 0)
    return np.clip(y, 0, 1)


FK = np.load(f'{HERE}/fast_k.npy')
def grade_fast(a):
    """half-res model + full-res detail put back (fitted gains): ~10x faster, ~3.5/255 vs AE instead of ~2.5"""
    H, W = a.shape[:2]
    al = cv2.resize(a, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    up = lambda x: cv2.resize(x, (W, H), interpolation=cv2.INTER_CUBIC)
    base = up(grade(al)); det = a - up(al)
    b1 = a - cv2.GaussianBlur(a, (0, 0), 0.7); b2 = det - b1
    return np.clip(base + FK[0] * b1 + FK[1] * b2 + FK[2] * b1 * base + FK[3] * b2 * base, 0, 1)


def main():
    torch.set_num_threads(int(os.environ.get('CLEAR_THREADS', '1')))
    a = sys.argv[1:]; mix = 1.0
    if '--mix' in a: i = a.index('--mix'); mix = float(a[i + 1]); del a[i:i + 2]
    src, ss, dur, out = a[:4]; pre = a[4] if len(a) > 4 else None
    W, H = 1920, 1080
    vf = (pre + ',' if pre else '') + f'scale={W}:{H}'
    dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', ss, '-i', src, '-t', dur, '-an', '-vf', vf,
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                          '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', fps, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out],
                           stdin=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = dec.stdout.read(n)
        if len(b) < n: break
        x = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        y = grade(x) if os.environ.get('CLEAR_FULL') else grade_fast(x)
        if mix < 1: y = x + (y - x) * mix
        enc.stdin.write((y * 255 + 0.5).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()


if __name__ == '__main__': main()
