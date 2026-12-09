"""Generate the 5 narrated square-style projects (Kill The Robot To Survive) from compact specs.
Each spec: narration file, shots [(a, b, flags)], beats {title, butthen, pop, label, wait, cap}. Writes tools/vver1/projects/<name>.py"""
HDR = open('tools/vver1/projects/walter.py').read()
HDR = HDR[HDR.index('TYPE = '):HDR.index('EVENTS = [')]
SPECS = {
 'k1': dict(vo='n1', dur=17.2, doc='documentary: the rules',
   shots=[(180.00, 183.10, 'm'), (207.45, 209.95, 'm'), (966.60, 969.00, 'm'), (332.90, 336.35, 'm'), (734.50, 736.50, 'm'), (1012.00, 1014.00, 'm'),
          (489.30, 490.27, 'mb'), (1017.00, 1017.75, 'm'), (212.95, 216.20, 'p'), (231.55, 237.42, 'f')],
   title=(2, [['*ONE OF THEM', 'white']], [['IS NOT', 'white'], ['HUMAN*', 'red']]), butthen=6, pop=4, label=(5, '*FIND IT. KILL IT.*', 'red'),
   cap=(1, 'THE VOICE:', [['*READS THE', 'white'], ['RULES*', 'cyan']])),
 'k2': dict(vo='n2', dur=12.95, doc='conspiracy: the insider',
   shots=[(1002.00, 1003.20, 'm'), (1020.00, 1021.20, 'm'), (734.50, 736.90, 'm'), (207.45, 210.20, 'm'), (310.60, 312.90, 'm'), (323.80, 325.20, 'mb'), (309.20, 310.85, 'm'),
          (312.75, 315.95, 'p'), (316.00, 318.60, ''), (332.90, 338.60, 'f')],
   title=(3, [['*SHE HELPED', 'white']], [['BUILD IT*', 'red']]), butthen=5, pop=6, label=(8, '*IT BLEEDS*', 'red'),
   cap=(4, 'SURGEON:', [['*WORKED FOR', 'white'], ['ATLAS*', 'cyan']])),
 'k3': dict(vo='n3', dur=15.15, doc='second person: imagine it is you',
   shots=[(526.05, 527.70, 'm'), (505.85, 508.40, 'm'), (465.05, 467.05, 'm'), (487.45, 489.45, 'm'), (587.95, 588.80, 'm'), (496.51, 498.43, 'm'),
          (489.30, 490.27, 'mb'), (590.65, 592.40, 'm'), (581.55, 584.60, ''), (586.45, 587.95, ''), (603.50, 605.00, 'mw'), (611.55, 616.20, 'p'), (622.70, 625.25, 'f')],
   title=(5, [['*60 SECONDS', 'yellow']], [['TO PROVE IT*', 'white']]), butthen=6, pop=7, label=(9, "*CAN'T REMEMBER*", 'yellow'),
   cap=(8, 'COP:', [['*TIME IS', 'white'], ['RUNNING OUT*', 'red']])),
 'k4': dict(vo='n4', dur=14.8, doc='countdown: they turn on each other',
   shots=[(1017.00, 1019.45, 'm'), (1023.00, 1025.75, 'm'), (1026.35, 1027.70, 'm'), (734.50, 737.00, 'm'), (1020.00, 1021.90, 'm'), (489.30, 490.27, 'mb'), (747.00, 748.80, 'm'),
          (733.00, 734.10, 'm'), (739.90, 743.60, 'p'), (745.50, 751.20, 'f')],
   title=(1, [['*ONE OF THEM', 'white']], [['IS A MACHINE*', 'red']]), butthen=5, pop=4, label=(6, '*NO ONE IS SAFE*', 'red'),
   cap=(8, 'OLD MAN:', [['*ACCUSES', 'white'], ['THEM ALL*', 'red']])),
 'k5': dict(vo='n5', dur=16.55, doc='emotional: her story',
   shots=[(1179.00, 1181.30, 'm'), (1181.60, 1182.80, 'm'), (1183.50, 1187.20, 'm'), (1002.00, 1002.80, 'm'), (1199.50, 1202.10, 'm'), (1203.00, 1204.00, 'mb'),
          (1207.50, 1210.50, 'm'), (1213.50, 1215.90, 'mw'), (1216.00, 1219.40, 'p'), (1210.50, 1213.50, 'f')],
   title=(4, [['*SHE TOOK', 'white']], [['THE GUN*', 'red']]), butthen=5, pop=6, label=(6, '*EYES CLOSED*', 'yellow'),
   cap=(2, 'JENNA:', [['*VOLUNTEERS*', 'red']])),
}
for name, sp in SPECS.items():
    sh = []
    for a, b, fl in sp['shots']:
        f = []
        if 'm' in fl: f.append('mute=True, nosubs=True')
        if 'b' in fl: f.append("look='butthen', x=960")
        if 'p' in fl: f.append("look='payoff'")
        if 'f' in fl: f.append("look='final'")
        sh.append(f"    dict(a={a:.2f}, b={b:.2f}{', ' if f else ''}{', '.join(f)}),")
    total = sum(b - a for a, b, fl in sp['shots'] if 'm' in fl)
    t, r1, r2 = sp['title']; L = sp['label']; c = sp['cap']
    ev = [f"    dict(kind='sfx', shot=0, at=0.0, src='vo/{sp['vo']}.mp3', vol=1.0, dur={sp['dur']}),",
          f"    *cap({c[0]}, {c[1]!r}, {c[2]!r}),",
          f"    dict(kind='flash', shot={t}, at=0, dur=0.30, color='#F5B800'),",
          f"    dict(kind='type', shot={t}, at=0.0, to=({t}, None), y=0.58, size=92, rows=[{r1!r}, {r2!r}]),",
          f"    dict(kind='arrow', shot={t}, at=0.04, to=({t}, None)),",
          f"    dict(kind='sfx', shot={t}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
          f"    dict(kind='sfx', shot={t}, at=0.0, src=TYPE, vol=0.6, dur=0.55),",
          f"    dict(kind='sfx', shot={t}, at=0.06, src=RING, vol=0.45, dur=1.5),",
          f"    dict(kind='sfx', shot={t}, at=0.0, src='res/camera flash sfx.mp3', vol=0.35, dur=0.6),",
          f"    dict(kind='type', shot={sp['butthen']}, at=0.03, to=({sp['butthen']}, None), y=0.53, size=88, rows=[[['BUT THEN...', 'cyan']]]),",
          f"    dict(kind='sfx', shot={sp['butthen']}, at=-0.8, src=RISER, vol=0.45, dur=0.85),",
          f"    dict(kind='sfx', shot={sp['butthen']}, at=0.0, src=DING, vol=0.45, dur=1.3),",
          f"    dict(kind='sfx', shot={sp['butthen']}, at=0.03, src=TYPE, vol=0.6, dur=0.5),",
          f"    dict(kind='pop', shot={sp['pop']}, at=0.05, dur=0.9, text='?!', color=G),",
          f"    dict(kind='sfx', shot={sp['pop']}, at=0.05, src=POP, vol=0.5, dur=0.3),",
          f"    dict(kind='sfx', shot={sp['pop']}, at=0.05, src=RING, vol=0.4, dur=1.5),",
          f"    dict(kind='label', shot={L[0]}, at=0.0, to=({L[0]}, None), text={L[1]!r}, color={L[2]!r}),",
          f"    dict(kind='sfx', shot={L[0]}, at=0.0, src=KEYS, vol=0.35, dur=0.45),",
          f"    dict(kind='sfx', shot={L[0]}, at=0.02, src=BELL, vol=0.22, dur=1.0)," ]
    wi = [i for i, s in enumerate(sp['shots']) if 'w' in s[2]]
    if wi:
        ev += [f"    dict(kind='type', shot={wi[0]}, at=0.05, to=({wi[0]}, None), y=0.58, size=78, rows=[[['*WAIT FOR IT*', 'pink']]]),",
               f"    dict(kind='sfx', shot={wi[0]}, at=0.0, src=TYPE, vol=0.6, dur=0.6),",
               f"    dict(kind='sfx', shot={wi[0]}, at=0.6, src='res/heartbeat.mp3', vol=0.45, dur=1.2),"]
    pi = [i for i, s in enumerate(sp['shots']) if 'p' in s[2]][0]
    ev += [f"    dict(kind='sfx', shot={pi}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
           f"    dict(kind='overlay', shot={pi}, at=0.0, dur=0.85, emoji='1f628'),",
           f"    dict(kind='sfx', shot={pi}, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),"]
    fi = [i for i, s in enumerate(sp['shots']) if 'f' in s[2]][0]
    ev += [f"    dict(kind='sfx', shot={fi}, at=0.0, src=SWOOSH, vol=0.5, dur=0.4),"]
    src = f'''"""Square narrated clip {name} ({sp['doc']}). Kill The Robot To Survive. Generated by tools/vver1/make_square_set.py.
Narrated part (muted shots) = {total:.2f} s vs narration {sp['dur']} s."""
NAME = {name!r}
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = dict(words='footage/robot/{sp['vo']}.words.json', shot=0, at=0.0)
MUSIC = dict(src='bg/whiterabbit.mp3', drop_src=21.0, vol=0.12, vol_after=0.08)
FIXES = {{}}
DROP = {{}}
R, G, Y, C, P, W = 'red', 'green', 'yellow', 'cyan', 'pink', 'white'
SHOTS = [
{chr(10).join(sh)}
]
{HDR}
EVENTS = [
{chr(10).join(ev)}
]
'''
    open(f'tools/vver1/projects/{name}.py', 'w').write(src)
    print(name, 'narrated shots', round(total, 2), 'vs vo', sp['dur'])
