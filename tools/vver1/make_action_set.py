"""5 ACTION wide (full 16:9 frame, black bars) clips mixing REAL dialogue and narration (Kill The Robot To Survive).
Good dialogue = film audio; filler = narration over muted face shots. Writes tools/vver1/projects/x1..x5.py"""
HDR = open('tools/vver1/projects/walter.py').read(); HDR = HDR[HDR.index('TYPE = '):HDR.index('EVENTS = [')]
S = {
 # x1  REAL -> NARR (gun grab) -> REAL x3  : the cop takes the gun
 'x1': dict(doc='real > narration over the gun grab > real', vo=[('x1a', 1)],
   shots=[(88.40, 90.60, ''), (90.60, 94.40, 'm'), (94.40, 96.30, 'm'), (96.30, 98.00, 'mb'),
          (98.00, 101.00, ''), (103.20, 107.00, ''), (107.60, 113.40, 'p')],
   title=(2, [['*ONE OF THEM', 'white']], [['IS AN AI*', 'red']]), butthen=3, pop=4, label=(6, '*HIS RULES NOW*', 'red'),
   cap=(5, 'THE COP:', [['*GRABS', 'white'], ['THE GUN*', 'red']]),
   extra=["dict(kind='sfx', shot=4, at=0.15, src='res/808-boom.mp3', vol=0.35, dur=1.2)"]),
 # x2  NARR -> REAL (argument) : gun pointed at the girl
 'x2': dict(doc='narration > real argument', vo=[('x2a', 0)],
   shots=[(445.30, 447.60, 'm'), (450.40, 452.60, 'm'), (454.00, 455.00, 'mb'),
          (455.00, 458.50, ''), (459.00, 462.20, ''), (465.05, 468.30, ''), (468.40, 474.60, 'p')],
   title=(1, [["*HE'S SURE", 'white']], [["SHE'S THE AI*", 'red']]), butthen=2, pop=5, label=(4, '*NO WAY TO TELL*', 'yellow'),
   cap=(5, 'OLD MAN:', [['*STANDS UP', 'white'], ['FOR HER*', 'green']]),
   extra=["dict(kind='sfx', shot=1, at=0.0, src='res/heartbeat.mp3', vol=0.35, dur=2.2)"]),
 # x3  NARR -> REAL -> NARR -> REAL x3 : the fight for the gun
 'x3': dict(doc='narration > real > narration > real (fight for the gun)', vo=[('x3a', 0), ('x3b', 5)],
   shots=[(676.00, 678.20, 'm'), (678.50, 680.00, 'mb'), (683.60, 686.50, ''), (686.90, 688.30, ''), (688.40, 690.80, ''),
          (696.00, 699.00, 'm'), (705.50, 711.50, ''), (713.00, 715.90, ''), (717.60, 721.20, 'p'), (724.30, 726.40, 'f')],
   title=(5, [['*THE GUN', 'white']], [['HIT THE FLOOR*', 'red']]), butthen=1, pop=4, label=(7, '*HE GOT IT*', 'red'),
   cap=(2, 'THE SHOOTER:', [['*PANICS*', 'yellow']]),
   extra=["dict(kind='sfx', shot=4, at=0.1, src='res/808-boom.mp3', vol=0.35, dur=1.2)",
          "dict(kind='sfx', shot=6, at=0.0, src=WHOOSH, vol=0.5, dur=0.5)"]),
 # x4  REAL -> NARR -> REAL tension -> REAL payoff : he pulls the trigger
 'x4': dict(doc='real > narration > real tension (trigger) > real', vo=[('x4a', 1)],
   shots=[(1037.30, 1043.20, ''), (1045.50, 1048.00, 'm'), (1048.60, 1050.50, 'mb'),
          (1061.50, 1066.40, 'w'), (1066.40, 1069.00, ''), (1074.60, 1081.30, 'p')],
   title=(1, [['*HE PULLS', 'white']], [['THE TRIGGER*', 'red']]), butthen=2, pop=4, label=(5, '*STILL ALIVE*', 'yellow'),
   cap=(0, 'THE RULE:', [['*REFUSE =', 'white'], ['ROBOT*', 'red']]),
   extra=["dict(kind='sfx', shot=3, at=0.3, src='res/heartbeat.mp3', vol=0.4, dur=4.5)",
          "dict(kind='sfx', shot=3, at=0.3, src='res/clock-tick.mp3', vol=0.25, dur=4.5)"]),
 # x5  NARR -> silent REAL tension (no dialogue) -> cliffhanger : her turn
 'x5': dict(doc='narration > wordless real tension > cliffhanger', vo=[('x5a', 0)],
   shots=[(1196.00, 1197.20, 'm'), (1199.00, 1201.60, 'm'), (1203.20, 1205.00, 'mb'),
          (1205.00, 1209.00, 'w'), (1209.00, 1214.00, ''), (1220.00, 1222.60, ''), (1223.00, 1224.40, ''), (1224.50, 1226.20, ''),
          (1231.00, 1233.60, 'p'), (1236.00, 1237.30, 'f')],
   title=(1, [['*HER TURN', 'white']], [['TO PULL IT*', 'red']]), butthen=2, pop=5, label=(8, '*NO WAY OUT*', 'red'),
   cap=(4, 'JENNA:', [["*CAN'T STOP", 'white'], ['SHAKING*', 'yellow']]),
   extra=["dict(kind='sfx', shot=3, at=0.2, src='res/heartbeat.mp3', vol=0.4, dur=3.8)",
          "dict(kind='sfx', shot=4, at=0.5, src='res/clock-tick.mp3', vol=0.25, dur=4.3)"]),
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
    ev += [f'    {x},' for x in sp.get('extra', [])]
    pi = [i for i, s_ in enumerate(sp['shots']) if 'p' in s_[2]][0]; fi = ([i for i, s_ in enumerate(sp['shots']) if 'f' in s_[2]] or [None])[0]
    ev += [f"    dict(kind='sfx', shot={pi}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
           f"    dict(kind='overlay', shot={pi}, at=0.0, dur=0.85, emoji='1f628'),",
           f"    dict(kind='sfx', shot={pi}, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),",
           ] + ([f"    dict(kind='sfx', shot={fi}, at=0.0, src=SWOOSH, vol=0.5, dur=0.4),"] if fi is not None else [])
    open(f'tools/vver1/projects/{name}.py', 'w').write(f'''"""Action clip {name} ({sp['doc']}). Kill The Robot To Survive. Generated by tools/vver1/make_action_set.py."""
NAME = {name!r}
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = [{vo}]
MUSIC = dict(src='bg/whiterabbit.mp3', drop_src=21.0, vol=0.12, vol_after=0.08)
FIXES = {{'HER ON A': 'HER OWN', 'HELLO': 'BELLA', 'DOUBT': 'DOWN!', 'HEARD?': 'HURT?', 'HEARD': 'HURT?'}}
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
