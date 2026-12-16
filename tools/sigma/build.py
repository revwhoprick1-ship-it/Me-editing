"""SigmaOhio builder: project spec -> public/sigma/<name>/{base.mp4, mix.wav, caption PNGs, still} + src/sigma/<name>.json.

usage: python3 tools/sigma/build.py tools/sigma/projects/<name>.py
Spec (module-level dict P), all times in SOURCE seconds unless noted:
  name, src (video), words (words json [{w:[[t0,t1,word],...]}]), segs [(a,b), ...] kept in order,
  crop (x0,y0,x1,y1) source px of the 3:4 window (or per-seg list), grade ('sigma_warm'|'sigma_teal'|'sigma_neutral'|ffmpeg chain),
  caps [dict(text, color, font='b'|'bi', t=None (src time of 1st word, auto from words), cx=None, cy=None, until=None, lines=None,
             stroke=None, colors=None (per word list))],
  zooms [(t0, t1, s0, s1, ox, oy, ease)] (src times), flashes [(t, color, n_frames, op)], shakes [(t, n_frames, amp)],
  headers [dict(t0, t1, text, color, y=210, type=True)], labels [dict(t0, t1, text, x, y, color='yellow')],
  ending dict(t (src time to freeze), text, emoji (png path), color='red', tail=1.25, darken=False, ox, oy, s1=1.45),
  music (path, start_s, rel_db), sfx [(t_src, path, vol)], watermark ('@handle' or None), opening_zoom=True.
"""
import os, sys, json, math, subprocess, importlib.util, shutil
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stext as S
ROOT = S.ROOT
FPS, W, H = 60, 1440, 1920

GRADES = {
    # Topaz-like detail + hard contrast + crushed blacks + warm push (npc / IRL warm look)
    # tuned against deagzzz npc stats (HSV sat 0.30-0.40, luma std 61-73, Lab b* +4..+11, p1 0-6): warm curves, S curve, lift mids
    'sigma_warm': "hqdn3d=1.2:1.2:3:3,curves=r='0/0 0.5/0.53 1/1':g='0/0 0.5/0.5 1/0.98':b='0/0 0.5/0.46 1/0.92',"
                  "curves=m='0/0 0.07/0.03 0.5/0.5 0.86/0.93 1/1',eq=contrast=1.12:saturation=1.0:gamma=1.35,"
                  "unsharp=5:5:0.9:5:5:0.0,unsharp=13:13:0.45:13:13:0.0,cas=strength=0.5",
    # moody teal/green, crushed, desaturated (100m look)
    'sigma_teal': "hqdn3d=1.2:1.2:3:3,colorbalance=rs=-0.05:gs=0.02:bs=0.04:rh=0.06:gh=0.03:bh=-0.05,"
                  "curves=m='0/0 0.10/0.02 0.5/0.47 0.9/0.94 1/1',eq=contrast=1.18:saturation=0.85:gamma=0.95,"
                  "unsharp=5:5:0.9:5:5:0.0,unsharp=13:13:0.45:13:13:0.0,cas=strength=0.5,vignette=angle=0.55",
    'sigma_neutral': "hqdn3d=1.2:1.2:3:3,curves=m='0/0 0.07/0.02 0.5/0.5 0.86/0.93 1/1',eq=contrast=1.10:saturation=1.12,"
                     "unsharp=5:5:0.9:5:5:0.0,unsharp=13:13:0.45:13:13:0.0,cas=strength=0.5",
}
LOOKS = json.load(open(os.path.join(HERE, 'looks.json'))) if os.path.exists(os.path.join(HERE, 'looks.json')) else {}


def run(cmd):
    subprocess.run(cmd, check=True)


def load_spec(p):
    spec = importlib.util.spec_from_file_location('proj', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.P


class TMap:
    """source seconds -> output seconds over the kept segments."""
    def __init__(self, segs):
        self.segs = segs; self.off = np.cumsum([0] + [b - a for a, b in segs])[:-1]

    def __call__(self, t):
        for (a, b), o in zip(self.segs, self.off):
            if a - 1e-6 <= t <= b + 1e-6:
                return o + (t - a)
        # nearest following segment start
        for (a, b), o in zip(self.segs, self.off):
            if t < a:
                return o
        return self.off[-1] + self.segs[-1][1] - self.segs[-1][0]

    @property
    def dur(self):
        return float(sum(b - a for a, b in self.segs))


def look_for(color, stroke=None):
    k = color + ('+s' if stroke else '')
    if k in LOOKS:
        return json.loads(json.dumps(LOOKS[k]))
    st = json.loads(json.dumps(LOOKS.get(color) or LOOKS.get('yellow') or S.DEFAULT))
    if stroke:
        st['stroke_w'] = 3.0; st['stroke_color'] = '#ffffff'
    return st


def crop_layers(arrs):
    """arrs: list of HxW alpha-ish arrays; returns bbox covering all non-zero (with pad)."""
    m = np.zeros(arrs[0].shape[:2], bool)
    for a in arrs:
        m |= (a if a.ndim == 2 else a.max(2)) > 1.5 / 255
    ys, xs = np.where(m)
    if len(ys) == 0:
        return 0, 0, 2, 2
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def save_word(outdir, key, sha, glow, trgb, ta, shadow_color):
    x0, y0, x1, y1 = crop_layers([sha, glow, ta])
    sc = (S.hex2rgb(shadow_color) * 255).astype(np.uint8)
    a = (np.clip(sha[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8)
    Image.fromarray(np.dstack([np.full(a.shape + (3,), sc, np.uint8), a])).save(os.path.join(outdir, key + '_s.png'), optimize=True)
    Image.fromarray((np.clip(glow[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8)).save(os.path.join(outdir, key + '_g.png'), optimize=True)
    rgba = np.dstack([np.clip(trgb[y0:y1, x0:x1], 0, 1), np.clip(ta[y0:y1, x0:x1], 0, 1)])
    Image.fromarray((rgba * 255).astype(np.uint8)).save(os.path.join(outdir, key + '_t.png'), optimize=True)
    return dict(x=x0, y=y0, w=x1 - x0, h=y1 - y0, sh=key + '_s.png', gl=key + '_g.png', tx=key + '_t.png')


def render_text_block(outdir, key, lines, fonts, geo, styles, ss=3):
    """Renders each word to its own 3 layers. styles: per-word style dicts. Returns list of word asset dicts."""
    masks, bands = S.layout(lines, fonts, geo, W, H, ss)
    bpw = []
    for li, ws in enumerate(lines):
        bpw += [bands[li]] * len(ws)
    out = []
    for i, (m, b) in enumerate(zip(masks, bpw)):
        sha, glow, trgb, ta = S.word_layers([m], [b], styles[i], H, W)
        out.append(save_word(outdir, f'{key}_{i}', sha, glow, trgb, ta, styles[i]['shadow']['color']))
    return out


def split_lines(words, max_chars=17):
    txt = ' '.join(words)
    if len(txt) <= max_chars + 4 or len(words) < 3:
        return [words]
    best = None
    for k in range(1, len(words)):
        a, b = ' '.join(words[:k]), ' '.join(words[k:])
        sc = max(len(a), len(b)) + (0 if len(a) >= len(b) else 2)
        if best is None or sc < best[0]:
            best = (sc, k)
    return [words[:best[1]], words[best[1]:]]


def main(path):
    P = load_spec(path)
    name = P['name']
    pub = os.path.join(ROOT, 'public/sigma', name)
    reuse = os.environ.get('SIGMA_REUSE') == '1' and os.path.exists(os.path.join(pub, 'base.mp4'))  # text-only rebuild
    if reuse:
        for fn in os.listdir(pub):
            if fn.endswith('.png'):
                os.remove(os.path.join(pub, fn))
    else:
        if os.path.isdir(pub):
            shutil.rmtree(pub)
        os.makedirs(pub)
    segs = [tuple(s) for s in P['segs']]
    tm = TMap(segs)
    tail = P.get('ending', {}).get('tail', 1.25) if P.get('ending') else 0.0
    body = tm.dur
    total = body + tail
    frames = int(round(total * FPS))
    src = os.path.join(ROOT, P['src'])
    crops = P['crop'] if isinstance(P['crop'], list) else [P['crop']] * len(segs)
    grade = GRADES.get(P.get('grade', 'sigma_warm'), P.get('grade'))
    # ---------- video: trim + crop + scale + grade, concat ----------
    fc = []
    for i, ((a, b), (x0, y0, x1, y1)) in enumerate(zip(segs, crops)):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1[v{i}]")
    fc.append(''.join(f'[v{i}]' for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0,{grade},format=yuv420p[vo]")
    if not reuse:
        run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', ';'.join(fc), '-map', '[vo]', '-c:v', 'libx264', '-preset', 'medium',
             '-crf', '12', '-g', '30', '-an', os.path.join(pub, 'base.mp4')])
    # ---------- audio: voice segs + music + sfx ----------
    afc = [f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b - a - 0.012:.3f}:d=0.012[a{i}]" for i, (a, b) in enumerate(segs)]
    afc.append(''.join(f'[a{i}]' for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1,apad=whole_dur={total}[voice]")
    inputs = ['-i', src]; mix = ['[voice]']; k = 1
    if P.get('music'):
        mp, ms, rel = P['music'][:3]
        rate = P['music'][3] if len(P['music']) > 3 else 1.0   # deagzzz plays 'slowed' songs: rate<1 lowers pitch+tempo
        sr = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=sample_rate', '-of', 'csv=p=0',
                                 os.path.join(ROOT, mp)], capture_output=True, text=True).stdout.strip() or 44100)
        inputs += ['-ss', str(ms), '-i', os.path.join(ROOT, mp)]
        rs = f"asetrate={int(sr * rate)},aresample=48000," if abs(rate - 1) > 1e-3 else ''
        afc.append(f"[{k}:a]{rs}atrim=0:{total},volume={rel}dB,afade=t=out:st={total - 0.25}:d=0.25[mus]"); mix.append('[mus]'); k += 1
    for j, (t, fpath, vol) in enumerate(P.get('sfx', [])):
        # t: source seconds; negative = seconds into the end card; ('out', s) = output seconds
        to = t[1] if isinstance(t, tuple) else (tm(t) if t >= 0 else body + (-t))
        inputs += ['-i', os.path.join(ROOT, fpath)]
        afc.append(f"[{k}:a]volume={vol},adelay={int(to * 1000)}|{int(to * 1000)}[s{j}]"); mix.append(f'[s{j}]'); k += 1
    afc.append(''.join(mix) + f"amix=inputs={len(mix)}:normalize=0:dropout_transition=0,atrim=0:{total},aresample=48000[ao]")
    run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(afc), '-map', '[ao]', '-ac', '2', os.path.join(pub, 'mix.wav')])
    # ---------- captions ----------
    words = [w for seg in json.load(open(os.path.join(ROOT, P['words']))) for w in seg['w']]
    caps_out = []
    caps = P.get('caps', [])
    # word timing: match each caption's words in order against the transcript inside kept segs
    wi = 0
    kept = [w for w in words if any(a - 0.05 <= w[0] < b for a, b in segs)]
    norm = lambda s: ''.join(ch for ch in s.upper() if ch.isalnum())
    starts = []
    for c in caps:
        cw = c['text'].replace('\n', ' \n ').split(' ')
        cw = [w for w in cw if w]
        ts = []
        for w in cw:
            if w == '\n':
                continue
            if 'times' in c:
                continue
            # search forward for the word
            j = wi; found = None
            while j < len(kept) and j < wi + 12:
                if norm(kept[j][2]) and (norm(kept[j][2]) == norm(w) or norm(w).startswith(norm(kept[j][2])) or norm(kept[j][2]).startswith(norm(w))):
                    found = j; break
                j += 1
            if found is not None:
                ts.append(kept[found][0]); wi = found + 1
            else:
                ts.append(ts[-1] + 0.15 if ts else (c.get('t') or kept[min(wi, len(kept) - 1)][0]))
        if 'times' in c:
            ts = list(c['times'])
        if c.get('t') is not None:
            d = c['t'] - ts[0]; ts = [x + d for x in ts] if 'times' not in c else ts
        starts.append(ts)
    for ci, (c, ts) in enumerate(zip(caps, starts)):
        lines = [l.split(' ') for l in c['text'].split('\n')] if '\n' in c['text'] else split_lines(c['text'].split(' '))
        flat = [w for l in lines for w in l]
        cols = c.get('colors') or [c.get('color', 'white')] * len(flat)
        strokes = c.get('strokes') or [c.get('stroke')] * len(flat)
        fonts = [c.get('font', 'b')] * len(flat)
        cache = {}
        styles = []
        for col, stc in zip(cols, strokes):
            k2 = (col, stc)
            if k2 not in cache:
                cache[k2] = look_for(col, stc)
            styles.append(cache[k2])
        # fitted on deagzzz npc (tools/sigma/styles): size 78.5-79.6 px, track ~0.13 em, wgap ~0.05 em
        geo = dict(size=c.get('size', 79.0), track=c.get('track', 0.13), wgap=c.get('wgap', 0.05), lh=1.25,
                   cx=c.get('cx') or 720.0, cy=c.get('cy') or 960.0)
        assets = render_text_block(pub, f'c{ci}', lines, fonts, geo, styles)
        fw = [int(round(tm(t) * FPS)) for t in ts]
        f0 = fw[0]
        if c.get('until') is not None:
            f1 = int(round(tm(c['until']) * FPS))
        else:
            nxt = int(round(tm(starts[ci + 1][0]) * FPS)) - 2 if ci + 1 < len(caps) else frames
            last_end = max(w[1] for w in kept if abs(w[0] - ts[-1]) < 1e-6) if any(abs(w[0] - ts[-1]) < 1e-6 for w in kept) else ts[-1] + 0.3
            f1 = min(nxt, int(round((tm(last_end) + 0.55) * FPS)))
        f1 = max(f1, f0 + 24)
        if P.get('ending') and f1 > int(round(body * FPS)):
            f1 = int(round(body * FPS))
        for a_, f_ in zip(assets, fw):
            a_['f'] = f_
        caps_out.append(dict(f0=f0, f1=f1, cx=geo['cx'], cy=geo['cy'], words=assets))
    # ---------- headers / labels (single-layer PNGs, typed) ----------
    layers = []
    for hi, h in enumerate(P.get('headers', [])):
        st = look_for(h.get('color', 'red'))
        # measured on 100m '*FIRST ATTEMPT*': big soft DARK halo in a deep shade of the text colour (not a bright glow)
        deep = '#4a0805' if h.get('color', 'red') == 'red' else S.rgb2hex(S.hex2rgb(st['fill_bot']) * 0.3)
        st['shadow'] = dict(dx=3.0, dy=7.0, blur=26.0, op=0.95, color=deep)
        st['glow'] = [dict(r=2.5, op=0.6, color=st['glow'][0]['color'])]
        txt = h['text']
        f0 = int(round(tm(h['t0']) * FPS)); f1 = int(round(tm(h['t1']) * FPS))
        n = len(txt); per = h.get('cps_frames', 3)
        hs = h.get('size', 76.0); hw = S.font(h.get('font', 'bi'), hs * 4).getlength(txt) / 4 + h.get('track', 0.05) * hs * (n - 1)
        if hw > 1240:
            h = dict(h, size=hs * 1240 / hw)
        for k3 in range(1, n + 1) if h.get('type', True) else [n]:
            sub = txt[:k3]
            if k3 < n and sub[-1] == ' ':
                continue
            geo = dict(size=h.get('size', 76.0), track=h.get('track', 0.05), cx=720.0, cy=h.get('y', 210.0))
            # typed: keep the full-text centre so letters do not jump
            masks, bands = S.layout([[txt]], [h.get('font', 'bi')], geo, W, H, 3)
            ms2, _ = S.layout([[sub]], [h.get('font', 'bi')], geo, W, H, 3)
            full_x0 = np.where(masks[0].max(0) > 0.5)[0][0]; sub_x0 = np.where(ms2[0].max(0) > 0.5)[0][0]
            m = S.shift(ms2[0], full_x0 - sub_x0, 0)
            sha, glow, trgb, ta = S.word_layers([m], [bands[0]], st, H, W)
            # flatten 3 layers into one RGBA (glow approximated as normal-blend with its luminance as alpha)
            ga = glow.max(2)
            a_out = np.clip(ta + ga * (1 - ta) + sha * (1 - ta) * (1 - ga), 0, 1)
            rgb = (trgb * ta[..., None] + glow * (1 - ta[..., None]) / np.maximum(ga, 1e-4)[..., None] * ga[..., None] * (1 - ta[..., None])) / np.maximum(a_out, 1e-4)[..., None]
            x0, y0, x1, y1 = crop_layers([a_out])
            fn = f'h{hi}_{k3}.png'
            Image.fromarray((np.dstack([np.clip(rgb[y0:y1, x0:x1], 0, 1), a_out[y0:y1, x0:x1]]) * 255).astype(np.uint8)).save(os.path.join(pub, fn))
            fs = f0 + (k3 - 1) * per if h.get('type', True) else f0
            fe = f0 + k3 * per - 1 if (h.get('type', True) and k3 < n) else f1
            layers.append(dict(f0=fs, f1=fe, src=fn, x=x0, y=y0, w=x1 - x0, h=y1 - y0, fin=0 if k3 > 1 else 3, fout=0 if k3 < n else 8))
    # ---------- ending ----------
    ending = None
    if P.get('ending'):
        E = P['ending']
        fe0 = int(round(body * FPS))
        cap = cv2.VideoCapture(os.path.join(pub, 'base.mp4')); cap.set(1, max(0, fe0 - 2)); ok, im = cap.read()
        cv2.imwrite(os.path.join(pub, 'still.png'), im)
        ending = dict(f0=fe0, f1=frames, still='still.png', s0=E.get('s0', 1.15), s1=E.get('s1', 1.45), ox=E.get('ox', 720), oy=E.get('oy', 700),
                      bloom=dict(x=E.get('ox', 720), y=E.get('oy', 700) + 120, r=E.get('bloom_r', 520), color=E.get('bloom', '#ffa53a'), op=1.0, fade=int(1.5 * FPS)),
                      dust=E.get('dust', 26), darkenFrom=(frames - int(0.6 * FPS)) if E.get('darken') else 0, flashN=4, streak=True)
        st = look_for(E.get('color', 'red'))
        # measured on npc end card: verdict cy 1366 (71%), size ~79, width <= ~1180 px -> shrink long verdicts to fit
        sz = E.get('size', 79.0); fnt = E.get('font', 'b')
        wpx = S.font(fnt, sz * 4).getlength(E['text']) / 4 + 0.13 * sz * (len(E['text']) - 1)
        if wpx > 1180:
            sz *= 1180 / wpx
        geo = dict(size=sz, track=0.13, cx=720.0, cy=E.get('y', 1366.0))
        lines = [E['text'].split(' ')]
        assets = render_text_block(pub, 'end', lines, [fnt] * len(lines[0]), geo, [st] * len(lines[0]))
        # verdict + emoji arrive ~10 f into the end transition (npc f2178), still under the vertical blur
        for a_ in assets:
            a_['f'] = fe0 + 10
        caps_out.append(dict(f0=fe0 + 10, f1=frames + 10, cx=720, cy=geo['cy'], words=assets, still=True))
        if E.get('emoji'):
            em = Image.open(os.path.join(ROOT, E['emoji'])).convert('RGBA')
            sz = E.get('emoji_size', 150)
            em = em.resize((sz, sz), Image.LANCZOS); em.save(os.path.join(pub, 'emoji.png'))
            layers.append(dict(end=True, f0=fe0 + 10, f1=frames + 10, src='emoji.png', x=720 - sz // 2, y=int(geo['cy'] - 142 - sz), w=sz, h=sz, pop=True, fin=2, fout=0))
    # ---------- zooms / flashes / shakes ----------
    zooms = []
    if P.get('opening_zoom', True):
        zooms.append(dict(f0=0, f1=18, s0=1.10, s1=1.0, ox=720, oy=960, ease='out', blur=6))
    for z in P.get('zooms', []):
        t0, t1, s0, s1, ox, oy = z[:6]
        zooms.append(dict(f0=int(round(tm(t0) * FPS)), f1=int(round(tm(t1) * FPS)), s0=s0, s1=s1, ox=ox, oy=oy, ease=z[6] if len(z) > 6 else 'out', blur=8))
    # reset zoom at every cut unless a zoom spans it
    cut_frames = [int(round(o * FPS)) for o in tm.off[1:]]
    for cf in cut_frames:
        if not any(z['f0'] <= cf <= z['f1'] for z in zooms):
            zooms.append(dict(f0=cf, f1=cf + 1, s0=1.0, s1=1.0, ox=720, oy=960, ease='linear'))
    zooms.sort(key=lambda z: z['f0'])
    flashes = [dict(f=int(round(tm(t) * FPS)), n=n, color=c, op=op, kind='white' if c == 'white' else 'tint') for t, c, n, op in P.get('flashes', [])]
    shakes = [dict(f=int(round(tm(t) * FPS)), n=n, amp=a) for t, n, a in P.get('shakes', [])]
    wm = None
    if P.get('watermark'):
        st = json.loads(json.dumps(LOOKS.get('white', S.DEFAULT)))
        st['glow'] = [dict(r=2.0, op=0.3, color='#ffffff')]; st['shadow'] = dict(dx=2, dy=3, blur=3, op=0.8, color='#000000')
        geo = dict(size=26.0, track=0.06, cx=720.0, cy=1622.0)
        masks, bands = S.layout([[P['watermark']]], ['b'], geo, W, H, 3)
        sha, glow, trgb, ta = S.word_layers(masks, [bands[0]], st, H, W)
        a_out = np.clip(ta + sha * (1 - ta), 0, 1)
        rgb = (trgb * ta[..., None]) / np.maximum(a_out, 1e-4)[..., None]
        x0, y0, x1, y1 = crop_layers([a_out])
        Image.fromarray((np.dstack([np.clip(rgb[y0:y1, x0:x1], 0, 1), a_out[y0:y1, x0:x1]]) * 255).astype(np.uint8)).save(os.path.join(pub, 'wm.png'))
        wm = dict(src='wm.png', x=x0, y=y0, w=x1 - x0, h=y1 - y0)
    data = dict(name=name, fps=FPS, frames=frames, width=W, height=H, base='base.mp4', audio='mix.wav', zooms=zooms, flashes=flashes,
                shakes=shakes, caps=caps_out, layers=layers, ending=ending, watermark=wm)
    json.dump(data, open(os.path.join(ROOT, 'src/sigma', name + '.json'), 'w'))
    # registry
    names = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, 'src/sigma')) if f.endswith('.json'))
    with open(os.path.join(ROOT, 'src/sigma/projects.ts'), 'w') as fo:
        fo.write("// generated by tools/sigma/build.py\nimport type {SData} from './SigmaOhio';\n")
        for n in names:
            fo.write(f"import {n} from './{n}.json';\n")
        fo.write("export const SIGMA: Record<string, SData> = {" + ', '.join(f"{n}: {n} as unknown as SData" for n in names) + "};\n")
    print('built', name, 'frames', frames, 'caps', len(caps_out), 'layers', len(layers))


if __name__ == '__main__':
    main(sys.argv[1])
