"""xstariix-style builder (split screen: reaction on top, the thing on the bottom, captions on the seam).
usage: python3 tools/xs/build_xs.py tools/xs/projects/<name>.py

The project lists SEGS. Each segment has:
  aud   source ranges (seconds) whose voice we hear, taken from demucs vocal stems so the vlog's own music is gone
  top   list of (src_start, cx, cy, zoom): the reaction pane, filled back to back over the segment length
  bot   same for the bottom pane
  plus optional per-segment effects (flash, circle, bw, action caption, emoji).
Writes public/xs/<name>.wav (voice + music + sfx, -14 LUFS) and src/xs/<name>.json (frames at the source fps)."""
import importlib.util, json, os, re, subprocess, sys
import numpy as np

spec = importlib.util.spec_from_file_location('p', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
FPS = 24000 / 1001
W, H = 1080, 1920
SEAM = P.SEAM if hasattr(P, 'SEAM') else 956
TMP = f'footage/xs_{P.NAME}'; os.makedirs(TMP, exist_ok=True)
def run(c): subprocess.run(c, check=True)
fr = lambda s: int(round(s * FPS))

def stem_for(t):
    for path, off, dur in P.STEMS:
        if off <= t < off + dur: return path, off
    raise SystemExit(f'no stem covers {t}')

def words_for(a, b):
    out = []
    for path, off in P.WORDS:
        for s in json.load(open(path)):
            for w in s['w']:
                t0, t1 = w[0] + off, w[1] + off
                if a - 0.03 <= t0 < b - 0.03 and t1 > a + 0.02: out.append([t0, min(t1, b), w[2].strip()])
    out.sort(key=lambda w: w[0]); merged = []
    for w in out:
        if merged and (w[2].startswith("'") or w[2].startswith('-')): merged[-1][2] += w[2]; merged[-1][1] = w[1]; continue
        if merged and w[2] == merged[-1][2] and abs(w[0] - merged[-1][0]) < 0.05: continue
        merged.append(w)
    return [tuple(w) for w in merged]

def pane_xform(cx, cy, z, ph):
    """css placement of the 1920x1080 source inside a 1080 x ph pane so (cx,cy) is centred at zoom z (z=1 -> full height)."""
    VH = 975  # never show source rows below this: the vlog burns speaker subtitles into its bottom strip
    s = max(ph / VH * z, W / 1920)
    left = W / 2 - cx * s; top = ph / 2 - cy * s
    left = min(0, max(W - 1920 * s, left)); top = min(0, max(ph - VH * s, top))
    return dict(left=round(left, 1), top=round(top, 1), s=round(s, 5))

def main():
    segs, t_out, pieces = [], 0.0, []
    for si, S in enumerate(P.SEGS):
        aud = S['aud']; dur = sum(b - a for a, b in aud)
        n = fr(t_out + dur) - fr(t_out); f0 = fr(t_out)
        # audio pieces (vocals), 8 ms fades at every join
        for a, b in aud:
            path, off = stem_for(a); p = f'{TMP}/a{len(pieces):02d}.wav'
            d = b - a
            run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{a - off:.4f}', '-t', f'{d:.4f}', '-i', path, '-ac', '2', '-ar', '48000',
                 '-af', f'afade=t=in:d=0.008,afade=t=out:st={max(0, d - 0.008):.4f}:d=0.008', p])
            pieces.append(p)
        # video clips for each pane, back to back over the segment
        def lay(spec_list, ph):
            out, used = [], 0.0
            for k, c in enumerate(spec_list):
                src, cx, cy, z = c[:4]; ln = c[4] if len(c) > 4 else (dur - used)
                if k == len(spec_list) - 1: ln = dur - used
                a0 = fr(t_out + used); a1 = fr(t_out + used + ln)
                if a1 > a0: out.append(dict(f0=a0, n=a1 - a0, src=round(src, 3), **pane_xform(cx, cy, z, ph)))
                used += ln
            return out
        top = lay(S['top'], SEAM); bot = lay(S['bot'], H - SEAM)
        # captions: word by word, max 2 lines, clear at phrase ends
        ws, tcur = [], t_out
        for a, b in aud:
            for (w0, w1, t) in words_for(a, b): ws.append((tcur + (w0 - a), tcur + (w1 - a), t))
            tcur += b - a
        segs.append(dict(i=si, f0=f0, n=n, top=top, bot=bot, words=ws, S=S, t0=t_out, dur=dur))
        t_out += dur
    total = fr(t_out)

    # ---- captions
    caps = []
    def clean(t):
        t = t.upper()
        for k, v in getattr(P, 'CENSOR', {}).items(): t = re.sub(rf'\b{k}\b', v, t)
        return re.sub(r"[^A-Z0-9'?!*,.\-]", '', t)
    for sg in segs:
        if sg['S'].get('nocaps'): continue
        ws = [(a, b, clean(t)) for a, b, t in sg['words']]
        for k, v in getattr(P, 'FIX', {}).items():  # phrase fixes on the cleaned words
            ks = k.split(); vs = v.split(); toks = [w[2].strip(',.?!').upper() for w in ws]
            for i in range(len(toks) - len(ks) + 1):
                if toks[i:i + len(ks)] == ks:
                    a0, b0 = ws[i][0], ws[i + len(ks) - 1][1]; step = (b0 - a0) / len(vs)
                    ws = ws[:i] + [(a0 + j * step, a0 + (j + 1) * step, x) for j, x in enumerate(vs)] + ws[i + len(ks):]; break
        cur = []
        brk = [x.split() for x in getattr(P, 'BREAK_BEFORE', [])]
        def flush(end):
            if not cur: return
            toks = [w[2].strip(',') for w in cur]; LC = getattr(P, 'LINE_CHARS', 22)
            if len(' '.join(toks)) <= LC or len(cur) < 3: lines = [cur]
            else:  # balanced two-line split
                best = min(range(1, len(cur)), key=lambda k: max(len(' '.join(toks[:k])), len(' '.join(toks[k:]))))
                lines = [cur[:best], cur[best:]]
            col = getattr(P, 'COLORS', {})
            caps.append(dict(f0=fr(cur[0][0]), f1=fr(end), lines=[[dict(t=w[2].strip(','), f=fr(w[0]), c=col.get(w[2].strip(',.?!'), 'white')) for w in l] for l in lines]))
        for i, w in enumerate(ws):
            nxt = ws[i + 1][0] if i + 1 < len(ws) else sg['t0'] + sg['dur']
            up = [x[2].strip(',.?!') for x in ws[i + 1:i + 4]]
            cur.append(w)
            if (re.search(r'[.?!]$', w[2]) or len(cur) >= 8 or nxt - w[1] > 0.3 or i + 1 == len(ws)
                    or any(up[:len(k)] == k for k in brk)):
                flush(min(nxt, sg['t0'] + sg['dur'])); cur = []
    for i in range(len(caps) - 1): caps[i]['f1'] = min(caps[i]['f1'], caps[i + 1]['f0'])
    caps = [c for c in caps if c['f1'] > c['f0']]

    # ---- effects (segment-relative seconds -> frames)
    ev = []
    for sg in segs:
        for e in sg['S'].get('fx', []):
            e = dict(e); a = e.pop('at', 0.0); d = e.pop('dur', None)
            f0 = fr(sg['t0'] + a); f1 = sg['f0'] + sg['n'] if d is None else fr(sg['t0'] + a + d)
            if e['kind'] == 'circle':  # source px keyframes -> output px through that pane's placement
                pane = sg['top'] if e['pane'] == 'top' else sg['bot']; base = 0 if e['pane'] == 'top' else SEAM
                c = [x for x in pane if x['f0'] <= f0 < x['f0'] + x['n']][0]
                e['keys'] = [[k0, round(c['left'] + kx * c['s'], 1), round(base + c['top'] + ky * c['s'], 1)] for k0, kx, ky in e['keys']]
                e['rx'] = round(e['rx'] * c['s'], 1); e['ry'] = round(e['ry'] * c['s'], 1)
            ev.append(dict(e, f0=f0, f1=max(f0 + 1, f1)))
    ev += [dict(e) for e in getattr(P, 'GLOBAL_FX', [])]
    for e in ev:
        if e.get('fromEnd') is not None: e['f0'] = total - e['fromEnd']; e['f1'] = total

    # ---- audio mix: voice + music + sfx
    open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c', 'pcm_s16le', f'{TMP}/voice.wav'])
    M = P.MUSIC; dur = total / FPS
    inputs = ['-i', f'{TMP}/voice.wav', '-ss', f"{M['start']:.3f}", '-i', M['src']]
    fl = [f"[0]volume={getattr(P, 'VOICE_GAIN', 1.0)},apad,atrim=0:{dur:.3f}[v]",
          f"[1]asetrate={int(44100 * M.get('rate', 1.0))},aresample=48000,atrim=0:{dur:.3f},afade=t=out:st={dur - 0.3:.3f}:d=0.3,volume={M['vol']}[m]"]
    mix = ['[v]', '[m]']
    for k, s in enumerate(getattr(P, 'SFX', [])):
        inputs += ['-i', s['src']]
        t = s['at'] if s.get('at') is not None else segs[s['seg']]['t0'] + s.get('off', 0.0)
        fl.append(f"[{k + 2}]aresample=48000,volume={s.get('vol', 0.5)},adelay={int(t * 1000)}|{int(t * 1000)}[s{k}]"); mix.append(f'[s{k}]')
    for k, a in enumerate(getattr(P, 'AMBI', [])):  # low-passed stem bed (helicopter rumble) under chosen segments
        sg = segs[a['seg']]; src, off = a['stem'], a['off']; i = len(inputs) // 2 if False else None
        inputs += ['-ss', f"{a['src'] - off:.3f}", '-t', f"{sg['dur']:.3f}", '-i', src]
        idx = sum(1 for x in inputs if x == '-i') - 1
        fl.append(f"[{idx}]aresample=48000,lowpass=f={a.get('lp', 160)},volume={a.get('vol', 0.5)},afade=t=in:d=0.1,afade=t=out:st={sg['dur'] - 0.1:.3f}:d=0.1,adelay={int(sg['t0'] * 1000)}|{int(sg['t0'] * 1000)}[b{k}]"); mix.append(f'[b{k}]')
    fl.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[o]")
    os.makedirs('public/xs', exist_ok=True)
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', f'public/xs/{P.NAME}.wav'])

    data = dict(name=P.NAME, fps=FPS, frames=total, seam=SEAM, src=P.SRC_STATIC, audio=f'xs/{P.NAME}.wav',
                top=[c for s in segs for c in s['top']], bot=[c for s in segs for c in s['bot']], caps=caps, ev=ev,
                bw=[[fr(segs[b['seg']]['t0'] + b.get('at', 0)), fr(segs[b['seg']]['t0'] + b.get('at', 0) + b['dur'])] for b in getattr(P, 'BW', [])])
    os.makedirs('src/xs', exist_ok=True); json.dump(data, open(f'src/xs/{P.NAME}.json', 'w'))
    print(P.NAME, 'frames', total, f'({dur:.2f}s)', 'caps', len(caps), 'events', len(ev))
    for s in segs: print(f"  seg {s['i']}: {s['t0']:6.2f}s +{s['dur']:.2f}  " + ' '.join(w[2] for w in s['words']))

if __name__ == '__main__': main()
