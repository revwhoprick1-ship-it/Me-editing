"""5 LOOP / rewatch versions of the action clips (Kill The Robot To Survive), wide layout.
Retention design: challenge hook ("spot the AI before the end") -> tight action cut -> WATCH CLOSELY beat near the
middle -> suspect line-up at the end (#1..#5 faces, "WHO IS THE AI? / WATCH AGAIN", narrated question) that cuts
straight back into the opening so the Short loops. Never reveals who the AI is (no twist spoilers).
Writes tools/vver1/projects/l1..l5.py"""
import json
HDR = open('tools/vver1/projects/walter.py').read(); HDR = HDR[HDR.index('TYPE = '):HDR.index('EVENTS = [')]

# clean close-ups for the line-up: (start, max_end) in film seconds
SUSPECTS = [(97.45, 99.30), (89.10, 89.85), (101.00, 103.00), (1036.00, 1038.40), (454.60, 455.40)]

S = {
 'l1': dict(doc='gun grab', vo=[('x1a', 1)], end=('e1', 5),
   shots=[(88.40, 90.60, ''), (90.60, 94.40, 'm'), (94.40, 96.30, 'm'), (96.30, 98.00, 'mb'),
          (98.00, 101.00, ''), (103.20, 107.00, 'c'), (107.60, 113.40, 'p')],
   title=(2, [['*ONE OF THEM', 'white']], [['IS AN AI*', 'red']]), butthen=3, pop=4, label=(6, '*HIS RULES NOW*', 'red'),
   extra=["dict(kind='sfx', shot=4, at=0.15, src='res/808-boom.mp3', vol=0.35, dur=1.2)"]),
 'l2': dict(doc='gun on the girl', vo=[('x2a', 0)], end=('e2', 5),
   shots=[(445.30, 447.60, 'm'), (450.40, 452.60, 'm'), (454.00, 455.00, 'mb'),
          (455.00, 458.50, ''), (465.05, 468.30, 'c'), (468.40, 474.60, 'p')],
   title=(1, [["*HE'S SURE", 'white']], [["SHE'S THE AI*", 'red']]), butthen=2, pop=3, label=(5, '*BEFORE THE TRIGGER*', 'yellow'),
   extra=["dict(kind='sfx', shot=1, at=0.0, src='res/heartbeat.mp3', vol=0.35, dur=2.2)"]),
 'l3': dict(doc='fight for the gun', vo=[('x3a', 0), ('x3b', 4)], end=('e3', 4),
   shots=[(676.00, 678.20, 'm'), (678.50, 680.00, 'mb'), (683.60, 686.50, ''), (688.40, 690.80, ''),
          (696.00, 699.00, 'm'), (705.50, 711.50, 'c'), (717.60, 721.20, 'p')],
   title=(4, [['*THE GUN', 'white']], [['HIT THE FLOOR*', 'red']]), butthen=1, pop=3, label=(6, '*HE GOT IT*', 'red'),
   cap=(2, 'THE SHOOTER:', [['*PANICS*', 'yellow']]),
   extra=["dict(kind='sfx', shot=3, at=0.1, src='res/808-boom.mp3', vol=0.35, dur=1.2)",
          "dict(kind='sfx', shot=5, at=0.0, src=WHOOSH, vol=0.5, dur=0.5)"]),
 'l4': dict(doc='he pulls the trigger', vo=[('x4a', 1)], end=('e4', 4),
   shots=[(1037.30, 1043.20, ''), (1045.50, 1048.00, 'm'), (1048.60, 1050.50, 'mb'),
          (1062.50, 1066.40, 'c'), (1066.40, 1069.00, ''), (1074.60, 1080.00, 'p')],
   title=(1, [['*HE PULLS', 'white']], [['THE TRIGGER*', 'red']]), butthen=2, pop=4, label=(5, '*STILL ALIVE*', 'yellow'),
   cap=(0, 'THE RULE:', [['*REFUSE =', 'white'], ['ROBOT*', 'red']]),
   extra=["dict(kind='sfx', shot=3, at=0.3, src='res/heartbeat.mp3', vol=0.4, dur=3.5)",
          "dict(kind='sfx', shot=3, at=0.3, src='res/clock-tick.mp3', vol=0.25, dur=3.5)"]),
 'l5': dict(doc='her turn', vo=[('x5a', 0)], end=('e5', 4),
   shots=[(1196.00, 1197.20, 'm'), (1199.00, 1201.60, 'm'), (1203.20, 1205.00, 'mb'),
          (1206.50, 1209.00, 'c'), (1209.00, 1214.00, ''), (1220.40, 1222.40, ''), (1223.00, 1224.40, ''), (1224.50, 1226.20, ''),
          (1231.00, 1233.60, 'p'), (1236.00, 1237.30, 'f')],
   title=(1, [['*HER TURN', 'white']], [['TO PULL IT*', 'red']]), butthen=2, pop=5, label=(8, '*NO WAY OUT*', 'red'),
   cap=(4, 'JENNA:', [["*CAN'T STOP", 'white'], ['SHAKING*', 'yellow']]),
   extra=["dict(kind='sfx', shot=4, at=0.5, src='res/clock-tick.mp3', vol=0.25, dur=4.3)"]),
}

def vo_len(c):
    w = [x for s in json.load(open(f'footage/robot/{c}.words.json')) for x in s['w']]; return w[-1][1]

for name, sp in S.items():
    shots = list(sp['shots'])
    # suspect line-up sized to the end narration (+0.35 s tail); short windows keep their max, the rest share the time
    ec, n = sp['end']; sus = SUSPECTS[:n]; total = vo_len(ec) + 0.35
    lens = [None] * n; left = total; free = list(range(n))
    while True:
        L = left / len(free); short = [i for i in free if sus[i][1] - sus[i][0] < L]
        if not short: break
        for i in short: lens[i] = sus[i][1] - sus[i][0]; left -= lens[i]; free.remove(i)
    for i in free: lens[i] = left / len(free)
    m0 = len(shots); shots += [(a, a + l, 'm') for (a, _), l in zip(sus, lens)]
    sh = []
    for a, b, fl in shots:
        f = []
        if 'm' in fl: f.append('mute=True, nosubs=True')
        if 'b' in fl: f.append("look='butthen'")
        if 'p' in fl: f.append("look='payoff'")
        if 'f' in fl: f.append("look='final'")
        sh.append(f"    dict(a={a:.2f}, b={b:.2f}{', ' if f else ''}{', '.join(f)}),")
    vo = ', '.join(f"dict(words='footage/robot/{c}.words.json', shot={i}, at=0.0)" for c, i in sp['vo'])
    vo += f", dict(words='footage/robot/{ec}.words.json', shot={m0}, at=0.0, nosubs=True)"
    t, r1, r2 = sp['title']; L = sp['label']; bt = sp['butthen']; po = sp['pop']
    ev = [f"    dict(kind='sfx', shot={i}, at=0.0, src='vo/{c_}.mp3', vol=1.0, dur=12)," for c_, i in sp['vo'] + [(ec, m0)]]
    if 'cap' in sp: c = sp['cap']; ev += [f"    *cap({c[0]}, {c[1]!r}, {c[2]!r}),"]
    ev += [f"    dict(kind='flash', shot={t}, at=0, dur=0.30, color='#F5B800'),",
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
        if 'c' in s_[2]:  # mid-video retention beat
            ev += [f"    dict(kind='type', shot={i}, at=0.05, to=({i}, None), y=0.58, size=78, rows=[[['*WATCH CLOSELY*', 'pink']]]),",
                   f"    dict(kind='sfx', shot={i}, at=0.0, src=TYPE, vol=0.6, dur=0.6),",
                   f"    dict(kind='sfx', shot={i}, at=0.02, src=BELL, vol=0.22, dur=1.0),"]
    ev += [f'    {x},' for x in sp.get('extra', [])]
    pi = [i for i, s_ in enumerate(sp['shots']) if 'p' in s_[2]][0]
    ev += [f"    dict(kind='sfx', shot={pi}, at=-1.0, src=RISER, vol=0.5, dur=1.05),",
           f"    dict(kind='overlay', shot={pi}, at=0.0, dur=0.85, emoji='1f628'),",
           f"    dict(kind='sfx', shot={pi}, at=0.0, src=SWOOSH, vol=0.75, dur=0.5),"]
    # suspect line-up: riser into it, camera-flash cut + number on every face, the question over all of it
    ev += [f"    dict(kind='sfx', shot={m0}, at=-0.9, src=RISER, vol=0.5, dur=0.95),"]
    for k in range(n):
        last = k == n - 1
        rows = [[[f'*SUSPECT #{k + 1}*', 'red' if last else 'white']], [['WATCH AGAIN', 'yellow']] if last else [['WHO IS THE AI?', 'red']]]
        ev += [f"    dict(kind='flash', shot={m0 + k}, at=0, dur=0.12, color='#FFFFFF'),",
               f"    dict(kind='type', shot={m0 + k}, at=0.0, to=({m0 + k}, None), y=0.58, size=86, cps=140, rows={rows!r}),",
               f"    dict(kind='sfx', shot={m0 + k}, at=0.0, src='res/camera flash sfx.mp3', vol=0.4, dur=0.5),",
               f"    dict(kind='sfx', shot={m0 + k}, at=0.0, src=TYPE, vol=0.45, dur=0.4),"]
    ev += [f"    dict(kind='sfx', shot={m0 + n - 1}, at=0.0, src=RING, vol=0.4, dur=1.5),"]
    open(f'tools/vver1/projects/{name}.py', 'w').write(f'''"""Loop clip {name} ({sp['doc']}). Kill The Robot To Survive. Generated by tools/vver1/make_loop_set.py."""
NAME = {name!r}
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
VO = [{vo}]
MUSIC = dict(src='bg/whiterabbit.mp3', drop_src=21.0, vol=0.12, vol_after=0.08)
FIXES = {{'HER ON A': 'HER OWN', 'HELLO': 'BELLA', 'DOUBT': 'DOWN!', 'DOUBT!': 'DOWN!', 'HEARD?': 'HURT?', 'HEARD': 'HURT?'}}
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
    print(name, 'total', round(sum(b - a for a, b, _ in shots), 2), 'lineup', [round(l, 2) for l in lens])
