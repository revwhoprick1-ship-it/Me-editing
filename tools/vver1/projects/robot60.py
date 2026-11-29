"""VVER1 project: Kill The Robot To Survive (Mack Hopkins), clip "60 seconds to prove she's human" (no spoilers, cut before the answer).
Source times are seconds in the film. Rules: never use 838-909 (ad) or 1790+ (ending/credits)."""
NAME = 'robot60'
SRC = 'footage/vver1/film.mp4'
WORDS = 'footage/vver1/film.words.json'
MUSIC = dict(src='vver1/impostor.mp3', start=40.0, vol=0.16, duck=0.45)
R, G, Y, C, M = 'red', 'green', 'yellow', 'cyan', 'magenta'
# beat kinds (all from the VVER1 reference):
#   title  : yellow flash + typewriter 2-line *title* + drawn red arrow to the face, dialogue ducked
#   react  : green "?!" pop on the head, then a yellow *REACTION* label above the head
#   butthen: frame darkens with a cold blue glow + cyan typewriter "BUT THEN..." + chime
#   wait   : magenta typewriter *WAIT FOR IT* above the face
#   payoff : vertical whip-blur transition + bass hit + big emoji overlay that fades
#   final  : crossfade into a slow warm soft push-in (last shot)
SEGMENTS = [
    dict(a=465.10, b=467.05, speaker='OLD MAN', colors={'ANIMAL': R, 'GIRL': Y}),
    dict(a=467.05, b=468.45, speaker='COP', colors={'NOT': R, 'GIRL': Y}),
    dict(a=487.30, b=489.26, speaker='COP', colors={'60': R, 'SECONDS': R, 'GUN': R}),
    dict(a=496.55, b=498.43, no_captions=True, duck=True,
         title=[['*ONE OF THEM', 'white']], title2=[['IS A', 'white'], ['ROBOT*', R]]),
    dict(a=505.85, b=509.40, speaker='STRANGER', colors={'NAME': C}),
    dict(a=512.28, b=513.75, speaker='STRANGER', colors={'BELLA': G}),
    dict(a=515.15, b=518.95, speaker='STRANGER', colors={'FROM': C, 'GREW': C}),
    dict(a=526.10, b=527.46, speaker='GIRL', colors={'GEORGIA': G, 'ATLANTA': G}),
    dict(a=549.70, b=551.70, speaker='STRANGER', colors={'PET': C}),
    dict(a=555.80, b=556.65, speaker='GIRL', colors={'BISCUIT': G}),
    dict(a=566.05, b=568.95, speaker='STRANGER', colors={'ROOM': C, 'DETAILS': C}),
    dict(a=577.05, b=579.45, speaker='COP', colors={'HARD': R, 'ROOM': R}, fix={'HER ON A ROOM': 'HER OWN ROOM'}),
    dict(a=579.47, b=580.70, speaker='GIRL', colors={'MOVED': Y}),
    dict(a=533.66, b=534.82, no_captions=True, butthen=True),
    dict(a=581.60, b=582.42, speaker='COP', colors={'30': R, 'SECONDS': R}),
    dict(a=582.42, b=584.85, speaker='STRANGER', colors={'EAT': Y}),
    dict(a=586.50, b=587.69, speaker='GIRL', react=dict(pop='?!', color=Y)),  # 587.19-587.69 is a cutaway: pop only lives on her first shot frames
    dict(a=587.69, b=589.00, speaker='GIRL', colors={'DINNER': Y}, fix={'WE HAD FOR DINNER': 'WE HAD FOR DINNER...'}, react=dict(label='*SHE CAN\'T REMEMBER*', color=Y)),
    dict(a=619.00, b=621.30, no_captions=True, duck=True, wait='*WAIT FOR IT*'),
    dict(a=595.57, b=596.66, no_captions=True, payoff='1f628', fixed_x=960),
    dict(a=596.70, b=597.72, no_captions=True, final=True),
]
