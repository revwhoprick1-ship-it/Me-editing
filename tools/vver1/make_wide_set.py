"""5 wide (full 16:9 frame, black bars) clips mixing REAL dialogue and narration (Kill The Robot To Survive).
Good dialogue = film audio; filler = narration over muted face shots. Writes tools/vver1/projects/w1..w5.py"""
HDR = open('tools/vver1/projects/walter.py').read(); HDR = HDR[HDR.index('TYPE = '):HDR.index('EVENTS = [')]
S = {
 # pattern: REAL -> NARR -> REAL(payoff)
 'w1': dict(doc='real > narration > real', vo=[('w1a', 3)],
   shots=[(180.00, 182.60, ''), (183.20, 186.20, ''), (186.55, 189.10, ''),
          (1002.00, 1003.20, 'm'), (1000.00, 1001.55, 'm'), (966.60, 968.90, 'm'), (1020.00, 1021.20, 'm'), (734.50, 736.50, 'm'), (489.30, 490.27, 'mb'), (1017.00, 1017.80, 'm'),
          (212.95, 216.20, 'p'), (231.55, 237.42, 'f')],
   title=(5, [['*ONE OF THEM', 'white']], [['IS NOT', 'white'], ['HUMAN*', 'red']]), butthen=8, pop=6, label=(7, '*FIND IT. KILL IT.*', 'red'),
   cap=(0, 'STRANGER:', [["*DOESN'T", 'white'], ['BELIEVE IT*', 'yellow']])),
 # NARR -> REAL -> NARR -> REAL
 'w2': dict(doc='narration > real > narration > real', vo=[('w2a', 0), ('w2b', 6)],
   shots=[(207.45, 209.95, 'm'), (1020.00, 1021.20, 'm'), (734.50, 736.00, 'm'), (310.60, 312.40, 'm'),
          (309.20, 310.60, ''), (312.75, 315.95, ''), (323.80, 325.20, 'mb'), (1000.00, 1001.55, 'm'),
          (316.00, 318.60, ''), (332.90, 338.60, 'p'), (339.30, 344.20, 'f')],
   title=(0, [['*SHE HELPED', 'white']], [['BUILD IT*', 'red']]), butthen=6, pop=7, label=(8, '*IT BLEEDS*', 'red'),
   cap=(5, 'SURGEON:', [['*A REAL', 'white'], ['BODY*', 'red']])),
 # REAL -> NARR -> REAL -> NARR -> REAL
 'w3': dict(doc='real > narration > real > narration > real', vo=[('w3a', 1), ('w3b', 7)],
   shots=[(465.05, 468.25, ''),
          (526.05, 527.70, 'm'), (487.45, 489.30, 'm'), (496.51, 498.43, 'm'), (489.30, 490.27, 'mb'), (505.85, 507.93, 'm'),
          (515.10, 519.55, ''),
          (590.65, 592.15, 'm'), (603.50, 604.95, 'mw'),
          (582.42, 584.85, ''), (586.45, 587.95, ''), (614.60, 616.20, 'p'), (622.70, 625.25, 'f')],
   title=(3, [["*PROVE YOU'RE", 'white']], [['HUMAN*', 'red']]), butthen=4, pop=7, label=(10, "*CAN'T REMEMBER*", 'yellow'),
   cap=(0, 'OLD MAN:', [['*DEFENDING', 'white'], ['HER*', 'green']])),
 # NARR -> REAL -> NARR -> REAL
 'w4': dict(doc='narration > real > narration > real (countdown)', vo=[('w4a', 0), ('w4b', 4)],
   shots=[(1017.00, 1018.60, 'm'), (1023.00, 1025.00, 'm'), (1020.00, 1021.97, 'm'),
          (728.00, 729.60, ''), (730.70, 736.30, ''),
          (489.30, 490.27, 'mb'), (1026.35, 1028.33, 'm'),
          (739.90, 743.60, 'p'), (745.50, 751.20, 'f')],
   title=(1, [['*THEY SHOT', 'white']], [['THE WRONG ONE*', 'red']]), butthen=5, pop=6, label=(8, '*NO ONE IS SAFE*', 'red'),
   cap=(3, 'JENNA:', [['*BLAMES', 'white'], ['MAC*', 'red']])),
 # REAL -> NARR -> NARR -> REAL -> REAL(payoff)
 'w5': dict(doc='real > narration > real (russian roulette)', vo=[('w5a', 1), ('w5b', 5)],
   shots=[(935.80, 943.70, ''),
          (966.60, 969.00, 'm'), (1002.00, 1003.20, 'm'), (1000.00, 1001.55, 'm'), (1017.00, 1018.76, 'mb'),
          (1012.00, 1015.34, 'm'),
          (1016.40, 1022.65, ''), (1029.95, 1035.05, 'p')],
   title=(1, [['*1 BULLET.', 'red']], [['6 CHAMBERS*', 'yellow']]), butthen=4, pop=5, label=(6, '*1 IN 6*', 'red'),
   cap=(0, 'MAC:', [['*HAS A', 'white'], ['TEST*', 'cyan']])),
}
for name, sp in S.items():
    sh = []
    for a, b, fl in sp['shots']:
        f = []
        if 'm' in fl: f.append('mute=True, nosubs=True')
        if 'b' in fl: f.append("look='butthen'")
        if 'p' in fl: f.append("look='payoff'")
        if 'f' in fl: f.append("look='final'")
        sh.append(f"    dict(a={a:.2f}, b={b:.2f}{', ' if f else ''}{', '.join(f)}),")
    vo = ', '.join(f"dict(words='footage/robot/{c}.words.json', shot={i}, at=0.0)" for c, i in sp['vo'])
    t, r1, r2 = sp['title']; L = sp['label']; c = sp['cap']; bt = sp['butthen']; po = sp['pop']
    ev = [f"    dict(kind='sfx', shot={i}, at=0.0, src='vo/{c_}.mp3', vol=1.0, dur=12)," for c_, i in sp['vo']]
    ev += [f"    *cap({c[0]}, {c[1]!r}, {c[2]!r}),",
           f"    dict(kind='flash', shot={t}, at=0, dur=0.30, color='#F5B800'),",
           f"    dict(kind='type', shot={t}, at=0.0, to=({t}, None), y=0.58, size=92, rows=[{r1!r}, {r2!r}]),",
           f"    dict(kind='arrow', shot={t}, at=0.04, to=({t}, None)),",
           f"    dict(kind='sfx', shot={t}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
           f"    dict(kind='sfx', shot={t}, at=0.0, src=TYPE, vol=0.6, dur=0.55),",
           f"    dict(kind='sfx', shot={t}, at=0.06, src=RING, vol=0.45, dur=1.5),",
           f"    dict(kind='sfx', shot={t}, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),",
           f"    dict(kind='type', shot={bt}, at=0.03, to=({bt}, None), y=0.53, size=88, rows=[[['BUT THEN...', 'cyan']]]),",
           f"    dict(kind='sfx', shot={bt}, at=-0.8, src=RISER, vol=0.45, dur=0.85),",
           f"    dict(kind='sfx', shot={bt}, at=0.0, src=DING, vol=0.45, dur=1.3),",
           f"    dict(kind='sfx', shot={bt}, at=0.03, src=TYPE, vol=0.6, dur=0.5),",
           f"    dict(kind='pop', shot={po}, at=0.05, dur=0.9, text='?!', color=G),",
           f"    dict(kind='sfx', shot={po}, at=0.05, src=POP, vol=0.5, dur=0.3),",
           f"    dict(kind='sfx', shot={po}, at=0.05, src=RING, vol=0.4, dur=1.5),",
           f"    dict(kind='label', shot={L[0]}, at=0.0, to=({L[0]}, None), text={L[1]!r}, color={L[2]!r}),",
           f"    dict(kind='sfx', shot={L[0]}, at=0.0, src=KEYS, vol=0.35, dur=0.45),",
           f"    dict(kind='sfx', shot={L[0]}, at=0.02, src=BELL, vol=0.22, dur=1.0),"]
    for i, s_ in enumerate(sp['shots']):
        if 'w' in s_[2]:
            ev += [f"    dict(kind='type', shot={i}, at=0.05, to=({i}, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', 'pink']]]),",
                   f"    dict(kind='sfx', shot={i}, at=0.0, src=TYPE, vol=0.6, dur=0.6),"]
    pi = [i for i, s_ in enumerate(sp['shots']) if 'p' in s_[2]][0]; fi = ([i for i, s_ in enumerate(sp['shots']) if 'f' in s_[2]] or [None])[0]
    ev += [f"    dict(kind='sfx', shot={pi}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
           f"    dict(kind='overlay', shot={pi}, at=0.0, dur=0.85, emoji='1f628'),",
           f"    dict(kind='sfx', shot={pi}, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),",
           ] + ([f"    dict(kind='sfx', shot={fi}, at=0.0, src=SWOOSH, vol=0.5, dur=0.4),"] if fi is not None else [])
    open(f'tools/vver1/projects/{name}.py', 'w').write(f'''"""Wide clip {name} ({sp['doc']}). Kill The Robot To Survive. Generated by tools/vver1/make_wide_set.py."""
NAME = {name!r}
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = [{vo}]
MUSIC = dict(src='bg/whiterabbit.mp3', drop_src=21.0, vol=0.12, vol_after=0.08)
FIXES = {{'HER ON A': 'HER OWN', 'HELLO': 'BELLA'}}
DROP = {{}}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
SHOTS = [
{chr(10).join(sh)}
]
{HDR}
EVENTS = [
{chr(10).join(ev)}
]
''')
    print(name, 'total', round(sum(b - a for a, b, _ in sp['shots']), 2))
