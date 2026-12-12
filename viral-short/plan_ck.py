# Chief Keef x GEMZ (Buster Scher), VverPaldo style + user feedback (2026-12-12):
#   awkward-moment SFX at the start, B-roll (official campaign photos) on the matching words, risers into reveals, whoosh on every cut,
#   ding on the good lines, hook = the line that pulls you in (payoff first, hard cut with flash into the story), text hook = context + question.
# Vertical source (Buster cut-out over the auction site) -> VverPaldo TALL box (y 250-1900), hook in the black band above.
# VverPaldo base kept: box-open intro, Montserrat top line + skull, white one-word captions with black stroke, G67 grade, punch-ins,
# green/red tints, black flash, Say Goodbye ~10 dB under the voice.
# usage: python3 plan_ck.py <video dir> <tx dir> <photo dir> [--only=id,id] [--no-excerpts]
import glob, json, os, subprocess, sys
VD, TX, PH = sys.argv[1], sys.argv[2], sys.argv[3]
ONLY = [x for a in sys.argv if a.startswith('--only=') for x in a[7:].split(',')]
BOXT, BOXB = 250, 1900
AR = 1080 / ((BOXB - BOXT) / 1080) / 1080           # visible src aspect inside the tall box (w/h) = 0.6545
BW = round(1080 * AR)                               # excerpt content width inside the 1920x1080 canvas
G67 = ("split[ga][gb];[gb]gblur=sigma=14[gg];[ga][gg]blend=all_mode=softlight:all_opacity=0.245,unsharp=5:5:1.74:5:5:0,"
       "eq=contrast=1.113:saturation=1.26:gamma=0.98,curves=all='0/0 0.25/0.21 0.75/0.81 1/1',unsharp=3:3:0.79,"
       "colortemperature=temperature=8000,eq=saturation=0.96,format=yuv420p")
FIX = {('01', 142.68): 'Lamb', ('05', 56.66): 'gemzvault.co', ('05', 57.0): ''}
G, R = 'G', 'R'

def sfx(at, f, v=0.5, off=0): return dict(at=list(at), kind='sfx', file=f, v=v, off=off)
def ov(at, f, dur=34, op=0.6, off=0): return dict(at=list(at), kind='ov', file=f, dur=dur, op=op, off=off)

# scenes: (id, src clip, start, end); broll: (scene, word, photo, seconds); fx: (scene, word, kind[, off])
# v2 (user: "keep it short, fix speech cut-offs, cut dead air, fast pace"): ~20 s each, only the strongest lines; every scene snaps to word
# edges (no clipped words) and gaps > 0.25 s inside a scene are cut (pieces joined with 0.06 s lead-in / 0.10 s tail).
CL = {
 'ckchain': dict(top="Why Chief Keef's chain cost more than a Lambo", hl={'Lambo': '#58EE28'}, y0=200,
   scenes=[('hook', '01', 39.55, 48.30), ('s3', '01', 52.90, 57.10), ('s4', '01', 68.88, 72.28), ('s5', '01', 90.85, 95.00)],
   broll=[('hook', 'eyes', '35 - ALMIGHTY blue and purple eyes.jpg', 2.2), ('s3', 'Alex', '04 - ALMIGHTY lettering.jpg', 2.0),
          ('s4', 'Pharrell', '28 - Pharrell N.E.R.D pendant chain.jpg', 2.2), ('s5', 'Bidding', '39 - Chief Keef at the ALMIGHTY fitting.jpg', 2.0)],
   fx=[(('hook', 'spin'), 'wow'), (('hook', 'incredible'), 'ding'), (('s3', 'Lamborghini'), 'riser', -40), (('s3', 'Lamborghini'), 'good'),
       (('s4', 'million'), 'cash'), (('s5', '$400'), 'green'), (('s5', 'result'), 'ding')],
   punch=[('hook', 'spin'), ('s3', 'Lamborghini'), ('s4', 'million'), ('s5', '$400')], blackFlash=[('s4',)]),
 'ckjuice': dict(top="Estimated at $1,000. Sold for $102,000. Why?", hl={'$102,000.': '#58EE28', '$1,000.': '#FF2A2A'}, y0=200,
   scenes=[('hook', '01', 123.38, 133.50), ('s1', '01', 135.10, 141.90), ('s4', '01', 114.30, 118.50)],
   broll=[('hook', 'Juice', '29 - Juice WRLD 999 skull pendant.jpg', 2.2), ('hook', 'sold', '32 - Juice WRLD estimate and sale.jpg', 2.2),
          ('s4', 'lamb', '43 - Lamb over the steering wheel.jpg', 2.0)],
   fx=[(('hook', '$1'), 'red'), (('hook', 'sold'), 'riser', -40), (('hook', '$102'), 'good'), (('hook', '$102'), 'cash'), (('s1', 'attention'), 'ding'),
       (('s4', 'lamb'), 'wow'), (('s4', 'Lambo'), 'green'), (('s4', 'Lambo'), 'ding')],
   punch=[('hook', '$102'), ('s1', 'pay'), ('s4', 'Lambo')], blackFlash=[('s1',)]),
 'ckurus': dict(top="Anyone can buy a Lambo. Can you buy THIS one?", hl={'THIS': '#FF2A2A'}, y0=200,
   scenes=[('hook', '05', 19.70, 27.45), ('s2', '05', 14.05, 19.75), ('s3', '05', 32.70, 37.90), ('s5', '05', 49.90, 55.50)],
   broll=[('hook', 'Urus', '49 - Urus on camera.jpg', 2.0), ('s2', 'shark', '50 - Urus paint detail.jpg', 2.0)],
   fx=[(('hook', "can't"), 'red'), (('s2', 'only'), 'ding'), (('s3', '$700'), 'riser', -10), (('s3', '$2'), 'good'), (('s3', '$2'), 'cash'),
       (('s5', '$150'), 'green'), (('s5', 'December'), 'ding')],
   punch=[('hook', "can't"), ('s3', '$2'), ('s5', '$150')], blackFlash=[('s2',)]),
}

gen = json.load(open('src/edits.gen.json')); CFG = json.load(open('src/sb.cfg.json'))
for eid, d in CL.items():
    d['broll'] = [b for b in d['broll'] if b[3] > 0]
    scenes, t = [], 0.0
    PIECES = {}
    for sid, n_, a, b in d['scenes']:
        W = [w for s in json.load(open(os.path.join(TX, n_ + '.json'))) for w in s['w']]
        ws_ = [(ws, we, FIX.get((n_, round(ws, 2)), tx.strip())) for ws, we, tx in W if a - 0.05 <= ws < b - 0.05]
        # pieces: runs of words with gaps <= 0.25 s; edges snapped to the words (no clipped speech)
        runs = [[ws_[0]]]
        for w in ws_[1:]:
            (runs[-1].append(w) if w[0] - runs[-1][-1][1] <= 0.25 else runs.append([w]))
        pcs = []
        for r in runs:
            p0 = max(r[0][0] - 0.06, pcs[-1][1] if pcs else 0); p1 = r[-1][1] + 0.10
            pcs.append([p0, p1])
        PIECES[sid] = pcs
        def out_t(x):   # source time -> scene time
            acc = 0.0
            for p0, p1 in pcs:
                if x < p1: return acc + max(0, x - p0)
                acc += p1 - p0
            return acc
        n = round(sum(p1 - p0 for p0, p1 in pcs) * 30); words = []
        for ws, we, tx in ws_:
            if tx.strip():
                f0 = max(0, round(out_t(ws) * 30)); words.append({'word': tx.strip(), 'startFrame': f0, 'endFrame': min(n, max(f0 + 4, round(out_t(we) * 30) + 3))})
        for k in range(len(words) - 1, 0, -1):   # join split tokens: "$400" ",000" / "one" "-of" "-one"
            if words[k]['word'][:1] in ',-' or words[k]['word'].startswith('.'): words[k - 1]['word'] += words[k]['word']; words[k - 1]['endFrame'] = words[k]['endFrame']; del words[k]
        for w in words: w['word'] = w['word'].rstrip(',')
        for k in range(len(words) - 1): words[k]['endFrame'] = min(words[k]['endFrame'], words[k + 1]['startFrame'])
        scenes.append({'id': sid, 'videoStartSec': round(t, 3), 'durationInFrames': n, 'cropX': 960, 'crops': [[0, 960]], 'words': words}); t += n / 30
    gen[eid] = scenes
    print(eid, round(t, 1), 's |', ' / '.join(s['id'] + ': ' + ' '.join(w['word'] for w in s['words']) for s in scenes)[:420])
    sc = {s['id']: s for s in scenes}
    def wt(sid, wd, occ=0):
        hits = [sc[sid]['videoStartSec'] + w['startFrame'] / 30 for w in sc[sid]['words'] if w['word'].lower().startswith(wd.lower())]
        assert hits, (eid, sid, wd, [w['word'] for w in sc[sid]['words']]); return hits[occ]
    if '--no-excerpts' not in sys.argv and (not ONLY or eid in ONLY):
        cmd = ['ffmpeg', '-v', 'error', '-y']; fc = []
        jobs = [(n_, p0, p1) for sid, n_, a, b in d['scenes'] for p0, p1 in PIECES[sid]]
        for i, (n_, a, b) in enumerate(jobs):
            f = glob.glob(os.path.join(VD, n_ + ' - *'))[0]
            sw, sh = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(','))
            ch = min(sh, round(sw / AR)); y0 = min(sh - ch, d['y0']); dd = b - a
            cmd += ['-ss', f'{a:.3f}', '-t', f'{dd:.4f}', '-i', f]
            fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,crop={sw}:{ch}:0:{y0},scale={BW}:1080:flags=lanczos,{G67},pad=1920:1080:{(1920 - BW) // 2}:0:color=black,setsar=1,format=yuv420p,trim=duration={dd:.4f}[v{i}]')
            fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dd:.4f},afade=t=in:d=0.015,afade=t=out:st={max(0, dd - 0.025):.3f}:d=0.025[a{i}]')
        k = len(jobs); fc.append(''.join(f'[v{i}][a{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]'); last = 'cv'
        for j, (sid, wd, img, dur) in enumerate(d['broll']):
            t0 = max(0, wt(sid, wd) - 0.15); nf = round(dur * 30)
            cmd += ['-loop', '1', '-t', f'{dur:.2f}', '-i', os.path.join(PH, img)]
            fit = any(x in img for x in ('estimate', 'results', 'sale'))   # screenshots with numbers: show whole, on black
            pre = (f"scale={BW * 1.1:.0f}:1188:force_original_aspect_ratio=decrease,pad={BW * 1.1:.0f}:1188:(ow-iw)/2:(oh-ih)/2:color=black" if fit else
                   f"scale={BW * 1.1:.0f}:1188:force_original_aspect_ratio=increase,crop={BW * 1.1:.0f}:1188")
            fc.append(f"[{k + j}:v]{pre},zoompan=z='1+0.07*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={BW}x1080:fps=30,"
                      f"{G67},format=yuva420p,fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.15:.2f}:d=0.15:alpha=1,setpts=PTS-STARTPTS+{t0:.3f}/TB[b{j}]")
            fc.append(f"[{last}][b{j}]overlay={(1920 - BW) // 2}:0:enable='between(t,{t0:.3f},{t0 + dur:.3f})':eof_action=pass[o{j}]"); last = f'o{j}'
            print(f'  b-roll {img[:40]} at {t0:.1f}s')
        fc.append(f'[{last}]null[vout]')
        subprocess.run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[ca]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-g', '15',
                              '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', f'public/ck_{eid}.mp4'], check=True)
    def ref(r):
        r = list(r); wt(*r) if len(r) > 1 else None; return r
    ex = [sfx(['hook'], 'awkward.mp3', 0.6, 0)] + [sfx([s['id']], 'r_swoosh.mp3', 0.45) for s in scenes[2:]]   # awkward moment at the start; whoosh on every cut (hook cut = flash)
    tints = []
    for r, kind, *o in d['fx']:
        r = ref(r); off = o[0] if o else 0
        if kind == 'good': ex += [ov(r, 'r_gflash.mp4', 34, 0.55, off), sfx(r, 'r_money.mp3', 0.5, off), sfx(r, 'r_ding.mp3', 0.45, off)]
        elif kind == 'cash': ex += [ov(r, 'r_cash.mp4', 54, 0.85, off), sfx(r, 'r_money.mp3', 0.45, off)]
        elif kind == 'green': tints.append([r, G])
        elif kind == 'red': tints.append([r, R])
        elif kind == 'riser': ex.append(sfx(r, 'r_riser.mp3', 0.45, off))
        else: ex.append(sfx(r, {'wow': 'r_wow.mp3', 'ding': 'r_ding.mp3', 'awk': 'r_awk.mp3'}[kind], 0.5, off))
    CFG[eid] = dict(top=d['top'], hl=d['hl'], src=f'ck_{eid}.mp4', cta='', ask=[], track='none', calls=[], trackData={}, music=['goodbye', 0], musicVol=0.22,
                    tints=tints, rizz=[], punch=[ref(r) for r in d['punch']], blowouts=[], blackFlash=[ref(r) for r in d['blackFlash']], streaks=[],
                    intro=True, hardcut=True, cutSfx='r_flash.mp3', capCycle=False, sat=1.0, noFocus=True, noSkull=False, loop=True, progress=False, srcVol=1,
                    origAudio=False, extras=ex, vo=None, boxTop=BOXT, boxBottom=BOXB, capY=1020, whip=False,
                    sfxSwap={'rizz.mp3': 'r_rizz.mp3', 'riser.mp3': '', 'shock.mp3': 'r_shock.mp3', 'flash.mp3': 'r_flash.mp3', 'pop.mp3': 'r_pop.mp3'})
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(CFG, open('src/sb.cfg.json', 'w'), indent=1); print('cfg ok')
