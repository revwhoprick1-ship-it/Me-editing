"""Shared DeagzGaming builder for the Jynxzi Dec 11 Fortnite campaign clips (gm12..gm16).
Layout: 1920x1080 Twitch VOD, facecam bottom-left -> 40/60 split (cam top, game bottom), boxed seam hook
the whole video (off on the ending), r3 approved captions mid-footage, deagend ending on his face.
Speech ranges are auto jump-cut on pauses using the word timings.
"""
import json

E = 'xs/emoji/'
MI = 'public/xs/sfx/mi/'
VP = 'public/xs/sfx/vipfx/'


def make(g, name, clip, ranges, hook, end_text, end_emoji, end_t, sfx=(), flashes=(), gap=0.45,
         face=(250, 850), end_r3='S23', style='r3', colors=None, pad=(0.12, 0.18), bot=None, end_zoom=1.35, cam_zoom=2.0, end_aud=None, fx=(), full_zoom=0.5, music=True, end_tail=2.80, top=None):
    src = f'footage/jynx/{clip}.mp4'
    g.update(NAME=name, SRC=src, SRC_STATIC=f'xs/{name}_g/00.mp4', SRC_W=1920, SRC_H=1080, VH=1080, FPS=30,
             CROP_PAD=240, TRACK='shots', HEAD_FOLLOW=False, GRADE='null', GRADE_AUTO=False, ALLOW_EARLY_FX=True,
             STEMS=[(f'footage/jynx/{clip}_stem.wav', 0.0, 600.0)], WORDS=[(f'footage/jynx/{clip}.words.json', 0.0)],
             CENSOR={'FUCK': 'F*CK', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'}, FIX={}, COLORS={},
             LINE_CHARS=18, MAX_WORDS=4, BREAK_BEFORE=[],
             CAP_Y=1250, CAP_R3=['S01', 'S06', 'S20', 'S03', 'S08', 'S13', 'S17', 'S18'], CAP_R3_SCALE=1.10,
             CAP_STYLE=dict(preset='deagzzz_white_yellow_accent', size=66), CAP_TRACK=False,
             DUCK=False, SFX_NORM=True, ENTER=[None], AUTO_FX=False, AUTO_SFX=False)
    if style == 'vver':   # VVER2 'paldo' captions: XSF default text (white, keywords coloured via COLORS)
        g.pop('CAP_R3', None); g.pop('CAP_STYLE', None); g.pop('CAP_R3_SCALE', None)
        g.update(COLORS=colors or {}, LINE_CHARS=20)
    split = dict(top=top or dict(x0=20, y0=650, x1=620, y1=970, zoom=1.0, push=0.03),      # 1.875:1 facecam
                 bot=bot or dict(x0=520, y0=20, x1=1645, y1=920, zoom=1.0, push=0.02),     # 1.25:1 game, no cam
                 ratio=0.40, bar=10, barColor='#ffffff')
    words = [w for s in json.load(open(src.replace('.mp4', '.words.json'))) for w in s['w']]
    # ranges: (a, b) = jump-cut on pauses; (a, b, 'keep') = play straight (gameplay)
    chunks = []; kinds = []
    for r in ranges:
        a, b = r[0], r[1]
        if len(r) > 2:
            chunks.append((a, b)); kinds.append(r[2]); continue
        ws = [[w[0], min(w[1], w[0] + 0.6)] for w in words if w[0] >= a - 0.05 and w[0] <= b]
        cur = None
        for w in ws:
            if cur and w[0] - cur[1] <= gap: cur[1] = w[1]
            else:
                if cur: chunks.append((max(a, cur[0] - pad[0]), min(b, cur[1] + pad[1]))); kinds.append('cut')
                cur = [w[0], w[1]]
        if cur: chunks.append((max(a, cur[0] - pad[0]), min(b, cur[1] + pad[1]))); kinds.append('cut')
    segs = [dict(aud=[c], nosnap=True, v=[('sync', face[0], face[1], cam_zoom, None)], float=False, zoom=0.06, fx=[]) if k == 'cam'
            else dict(aud=[c], nosnap=True, v=[('sync', 960, 540, full_zoom, None)], float=False, zoom=0.0, fx=[]) if k == 'full'
            else dict(aud=[c], nosnap=True, v=[('sync', 960, 540, 0.75, None)], split=split, float=False, zoom=0.0, fx=[])
            for c, k in zip(chunks, kinds)]

    def at(t):   # source time -> (seg index, offset); ('S', seg, off) targets a segment directly (replays)
        if isinstance(t, tuple): return t[1], t[2]
        for i, (a, b) in enumerate(chunks):
            if a - 0.02 <= t <= b + 0.02: return i, max(0.0, t - a)
        i = min(range(len(chunks)), key=lambda k: min(abs(t - chunks[k][0]), abs(t - chunks[k][1])))
        return i, 0.0
    for t, color in flashes:
        i, o = at(t)
        segs[i]['fx'] += [dict(kind='wash', at=o, dur=0.45, color=color, intensity=0.55),
                          dict(kind='poori_zoom', at=o, dur=0.40, mode='elastic', fromScale=1.10, toScale=1.0, intensity=0.70)]
    sfx = list(sfx)
    for t, ev in fx:
        i, o = at(t)
        segs[i]['fx'].append(dict(ev, at=round(o, 3)))
        if ev.get('type'):   # typewriter asterisk -> keyboard clicks for exactly the typing time
            sfx.append((t, VP + 'keyboard_typing_sound_effect.mp3', 0.42, round(len(ev['text']) * ev.get('tcps', 0.045) + 0.06, 2), 0.25))
    end_seg = len(segs)
    fx, fy = face
    if end_text is not None: segs.append(dict(aud=[end_aud] if end_aud else [], nosnap=True, tail=end_tail, v=[(end_t, fx, fy, end_zoom, None, fx)], slowmo=60.0, nocaps=True, fx=[
        dict(kind='deagend', at=0.0, dur=2.80),
        dict(kind='overlay', at=0.0, dur=2.80, src='xs/overlays/snow.mp4', opacity=0.22, mode='deagend'),
        dict(kind='deagend_text', at=0.0, dur=2.80, src=E + end_emoji, text=end_text, r3=end_r3, r3scale=1.05,
             preset='deagzzz_ending_gold_sweep', size=68, y=960, echo=True)]))
    T0 = [0.0]
    for S in segs: T0.append(T0[-1] + sum(b - a for a, b in S.get('aud', [])) + S.get('tail', 0.0))
    end_T = T0[end_seg]
    music = dict(src='public/music/joyful-chess-slowed.mp3', start=round(91.95 - end_T, 3), rate=1.0, rel_db=-9.0,
                 fade_out=0.40, boost=dict(seg=end_seg, off=0.0, db=1.5, bass_db=1.0))
    if end_text is None: music.pop('boost'); music['fade_out'] = 0.0
    if end_tail < 2.8: music['fade_out'] = 0.0   # abrupt end card: cut mid-card, no fade
    sf = [dict(src=MI + 'awkward_moment.mp3', seg=0, off=0.0, len=1.49, vol=0.30)]
    for t, f, vol, ln, ss in sfx:
        i, o = at(t)
        d = dict(src=f, seg=i, off=round(o, 3), len=ln, vol=vol)
        if ss: d['ss'] = ss
        sf.append(d)
    if end_text is not None: sf.append(dict(src=MI + 'camera_flash.mp3', seg=end_seg, off=0.0, len=0.45, vol=0.24))
    music_on = music
    hook_T = end_T
    t = 0.0
    for c, k in zip(chunks, kinds):
        if k in ('cam', 'full'): hook_T = min(hook_T, t); break
        t += c[1] - c[0]
    g.update(SEGS=segs, END_SEG=end_seg, END_T=end_T, MUSIC=music if music_on else None, SFX=sf, HOOK=hook,
             GLOBAL_FX=[dict(kind='blackflash', f0=0, opacity=0.11, freq=4.37, mag=0.75),
                        dict(kind='seamhook', f0=0, f1=int(round(hook_T * 30)), text=hook, y=816, size=54)])
    return at
