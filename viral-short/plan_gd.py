# Gurudev x Art of Living (ClipFarm) — VverPaldo look, calm version (brief: no hype edits, no fast cuts, no meme sounds).
# Kept from VverPaldo: black 1080x1920 frame, square box y 417-1494 with the box-open intro, Montserrat top line, white one-word
# captions with black stroke, 4K-filter grade. Dropped for this brief: skull, SFX, tints, flashes, punch-ins, payoff-first reorder
# (clips play in order: clean start, clean end). Soft instrumental far under his voice.
# usage: python3 plan_gd.py <src dir> <tx dir> [--only=id,id] [--no-excerpts]
import json, os, re, subprocess, sys
import numpy as np
SRC, TX = sys.argv[1], sys.argv[2]
BR = os.path.join(os.path.dirname(TX.rstrip('/')), 'gd', 'broll') if not os.path.isdir(os.path.join(TX, 'broll')) else os.path.join(TX, 'broll')
ONLY = [x for a in sys.argv if a.startswith('--only=') for x in a[7:].split(',')]
G67 = ("split[ga][gb];[gb]gblur=sigma=14[gg];[ga][gg]blend=all_mode=softlight:all_opacity=0.245,unsharp=5:5:1.74:5:5:0,"
       "eq=contrast=1.113:saturation=1.26:gamma=0.98,curves=all='0/0 0.25/0.21 0.75/0.81 1/1',unsharp=3:3:0.79,"
       "colortemperature=temperature=8000,eq=saturation=0.96,format=yuv420p")
FIX = {('g1', 696.64): '', ('g1', 696.84): 'physical,', ('g1', 1795.04): '', ('g2', 1597.19): ''}
# pieces = (start, end) in source seconds, played in order; cx = horizontal centre of the square crop (source px)
CL = {
 'gdsalt': dict(broll=[('nervous', 0, 'brain_3.jpg', 2.5), ('taken', 0, 'city_3.jpg', 2.5)], src='g3', host='#michaelgervais', cx=960, top='Stress should be like a pinch of salt', hl={'salt': '#58EE28'},
   pieces=[(1105.20, 1111.00), (1112.15, 1153.15), (1155.15, 1160.40)]),
 'gdfail': dict(broll=[('stretched', 0, 'climb_3.jpg', 2.5), ('beyond', 1, 'runner_1.jpg', 2.5)], src='g3', host='#michaelgervais', cx=960, top='Why you should be proud of your failures', hl={'proud': '#58EE28'},
   pieces=[(499.35, 534.45), (543.95, 556.30)]),
 'gdintuition': dict(broll=[('cluttered', 0, 'city_1.jpg', 2.5), ('calm', 0, 'water_2.jpg', 2.5)], src='g1', host='#mayimbialik', cx=960, top='Everyone has intuition. Most never train it', hl={'intuition.': '#58EE28'},
   pieces=[(1766.20, 1785.70), (1797.80, 1834.00)]),
 'gdreality': dict(broll=[('physical', 0, 'galaxy_1.jpg', 2.5), ('Vedas', 0, 'vedas_1.jpg', 2.5), ('subtlest', 0, 'water_3.jpg', 2.5)], src='g1', host='#mayimbialik', cx=960, top='Only 10% of reality is physical', hl={'10%': '#58EE28'},
   pieces=[(686.90, 723.05), (723.75, 732.40)]),
 'gdcurious': dict(broll=[('school', 0, 'school_2.jpg', 2.5), ('dark', 0, 'dark_3.jpg', 2.5)], src='g2', host='#daveasprey', cx=960, top='The antidote to fearing the unknown', hl={'antidote': '#58EE28'},
   pieces=[(1542.20, 1546.10), (1549.80, 1587.10), (1592.55, 1596.40)]),
}

def frame(src, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', src, '-frames:v', '1', '-vf', 'scale=480:270', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(270, 480, 3).astype(int)
def gx(src, a, b):
    """x centre (source px) of Gurudev in this shot = densest column band of his white robe (hosts wear dark); None = not in shot"""
    cols = np.zeros(480)
    for t in (a + (b - a) * 0.25, a + (b - a) * 0.5, a + (b - a) * 0.75):
        im = frame(src, t)[100:]
        wm = (im.min(axis=2) > 170) & ((im.max(axis=2) - im.min(axis=2)) < 40)
        cols += wm.mean(axis=0)
    cols /= 3; band = np.convolve(cols, np.ones(60) / 60, mode='same')
    return int(band.argmax() * 4) if band.max() > 0.22 else None
def cuts(src, a, b):
    err = subprocess.run(['ffmpeg', '-ss', f'{a:.2f}', '-t', f'{b - a:.2f}', '-i', src, '-vf', "scale=480:-1,select='gt(scene,0.3)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [round(a + float(m), 3) for m in re.findall(r'pts_time:([0-9.]+)', err)]
gen = json.load(open('src/edits.gen.json')); CFG = {}
for eid, d in CL.items():
    W = [w for s in json.load(open(os.path.join(TX, d['src'] + '.json'))) for w in s['w']]
    srcf = os.path.join(SRC, d['src'] + '.mp4'); shots = []
    for a, b in d['pieces']:
        e = [a] + [c for c in cuts(srcf, a, b) if a + 0.3 < c < b - 0.3] + [b]
        for x0, x1 in zip(e, e[1:]):
            cx = gx(srcf, x0, x1); shots.append((x0, x1, cx))
    tight = []
    for x0, x1, cx in shots:
        ws = [w for w in W if x0 - 0.02 <= w[0] < x1]; segs, cur = [], x0
        for w1, w2 in zip(ws, ws[1:]):
            if w2[0] - w1[1] > 0.5: segs.append([cur, min(x1, w1[1] + 0.12)]); cur = max(x0, w2[0] - 0.10)
        segs.append([cur, x1]); i = 0
        while i < len(segs) - 1:   # no sub-0.4 s slivers
            if segs[i][1] - segs[i][0] < 0.4 or segs[i + 1][1] - segs[i + 1][0] < 0.4: segs[i][1] = segs[i + 1][1]; del segs[i + 1]
            else: i += 1
        tight += [(a, b, cx) for a, b in segs]
    before = sum(x1 - x0 for x0, x1, _ in shots); shots = tight
    print(f'  {eid}: dead air cut {before:.1f}s -> {sum(x1 - x0 for x0, x1, _ in shots):.1f}s')
    gshare = sum(x1 - x0 for x0, x1, cx in shots if cx is not None) / sum(x1 - x0 for x0, x1, _ in shots)
    print(f'  {eid}: {len(shots)} shots, Gurudev on screen {gshare:.0%}', [(round(x0, 1), cx) for x0, x1, cx in shots])
    scenes, t = [], 0.0
    for i, (a, b, _) in enumerate(shots):
        n = round((b - a) * 30); words = []
        for ws, we, tx in W:
            tx = FIX.get((d['src'], round(ws, 2)), tx.strip())
            if a - 0.05 <= ws < b - 0.05 and tx.strip():
                f0 = max(0, round((ws - a) * 30)); words.append({'word': tx.strip().strip(','), 'startFrame': f0, 'endFrame': min(n, max(f0 + 4, round((we - a) * 30) + 3))})
        for k in range(len(words) - 1, 0, -1):   # '-freeness' style tokens join the previous word
            if words[k]['word'].startswith('-'): words[k - 1]['word'] += words[k]['word']; words[k - 1]['endFrame'] = words[k]['endFrame']; del words[k]
        for k in range(len(words) - 1): words[k]['endFrame'] = min(words[k]['endFrame'], words[k + 1]['startFrame'])
        scenes.append({'id': f's{i}', 'videoStartSec': round(t, 3), 'durationInFrames': n, 'cropX': 960, 'crops': [[0, 960]], 'words': words}); t += n / 30
    gen[eid] = scenes
    print(eid, round(t, 1), 's |', ' / '.join(' '.join(w['word'] for w in s['words']) for s in scenes)[:300])
    if '--no-excerpts' not in sys.argv and (not ONLY or eid in ONLY):
        cmd = ['ffmpeg', '-v', 'error', '-y']; fc = []
        for i, (a, b, cx) in enumerate(shots):
            dd = round((b - a) * 30) / 30; x = int(min(840, max(0, (cx or d['cx']) - 540)))
            cmd += ['-ss', f'{a:.3f}', '-t', f'{dd:.4f}', '-i', os.path.join(SRC, d['src'] + '.mp4')]
            fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,crop=1080:1080:{x}:0,{G67},pad=1920:1080:420:0:color=black,setsar=1,format=yuv420p,trim=duration={dd:.4f}[v{i}]')
            fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dd:.4f},afade=t=in:d=0.04,afade=t=out:st={max(0, dd - 0.06):.3f}:d=0.06[a{i}]')
        k = len(shots); fc.append(''.join(f'[v{i}][a{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]')
        last = 'cv'
        for j, (wd, occ, img, dur) in enumerate(d.get('broll', [])):
            hits = [sc['videoStartSec'] + w['startFrame'] / 30 for sc in scenes for w in sc['words'] if w['word'].lower().startswith(wd.lower())]
            t0 = hits[occ]; n = round(dur * 30)
            assert not j or t0 - prev >= 7, (eid, img, 'b-roll closer than 7 s'); prev = t0
            cmd += ['-loop', '1', '-t', f'{dur:.2f}', '-i', os.path.join(BR, img)]
            fc.append(f'[{k + j}:v]scale=1188:1188:force_original_aspect_ratio=increase,crop=1188:1188,zoompan=z=\'1+0.06*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d=1:s=1080x1080:fps=30,'
                      f'{G67},format=yuva420p,fade=t=in:st=0:d=0.2:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS-STARTPTS+{t0:.3f}/TB[b{j}]')
            fc.append(f'[{last}][b{j}]overlay=420:0:enable=\'between(t,{t0:.3f},{t0 + dur:.3f})\':eof_action=pass[o{j}]'); last = f'o{j}'
            print(f'  b-roll {img} at {t0:.1f}s for {dur}s')
        if last != 'cv': fc.append(f'[{last}]null[vout]')
        else: fc.append('[cv]null[vout]')
        subprocess.run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[ca]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-g', '15',
                              '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', f'public/gd_{eid}.mp4'], check=True)
    CFG[eid] = dict(top=d['top'], hl=d['hl'], src=f'gd_{eid}.mp4', cta='', ask=[], track='none', calls=[], trackData={}, music=['calm', 0], musicVol=0.16,
                    tints=[], rizz=[], punch=[], blowouts=[], blackFlash=[], streaks=[], extras=[dict(at=['s0'], kind='sfx', file='awkward.mp3', v=0.55, off=0)], intro=True, hardcut=False, capCycle=False, sat=1.0,
                    noFocus=True, noSkull=True, loop=True, progress=False, srcVol=1, origAudio=False, vo=None, steady=True, whip=False)
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(CFG, open('src/sb.cfg.json', 'w'), indent=1); print('cfg ok')
