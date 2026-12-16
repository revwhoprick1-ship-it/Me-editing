"""SigmaOhio test 1: Aspire ep, Speed x Emma 'when does the YouTube CEO call you' (src 2062-2082.5 s).
Hook = first sentence ('Do they like call you and say like here's a gold medal babe') + typed header *THE YOUTUBE CALL*
(short like his *FIRST ATTEMPT*; plants 'what call? who gets it?').
Payoff = 'You had the call then?' 'Yeah.' 'You need a little bit more subs.' -> freeze + verdict.
Host = Emma GREDE (mic: 'ASPIRE with EMMA GREDE'), not a 10M YouTuber: the verdict must not claim she has 10M subs.
Ending options: *10 MILLION IS BROKE NOW* (ironic callback to 'not at 10 million', picked) | *40M SUBS FOR ONE CALL* | *SPEED GOT THE CALL* (obvious).
Scores: FUNNY 22/30 (benign 3, tight 3, no-context 3, arousal 1) | VISUAL 22/30 (change rate 3, variety 3, readability 3).
"""
A = (430, 0, 1240, 1080)      # Emma CU
B = (485, 0, 1295, 1080)      # Speed CU
C = (510, 94, 1150, 947)      # Emma wide
D = (600, 136, 1260, 1016)    # Speed wide
E = (570, 44, 1210, 897)      # Emma wide 2
F = (530, 196, 1190, 1076)    # Speed wide 2
MI = 'public/xs/sfx/mi/'
P = dict(
    name='so1',
    src='footage/aspire/ep.mp4',
    words='footage/aspire/ep.words.json',
    # cut points checked on the waveform (podcast bed is -15..-20 dB, so cuts sit in the dips / on the source cuts):
    # 2068.00 dip after 'subscribers'; 2082.55 silence after 'subs'. Stutters kept whole (no clean gap to cut in).
    segs=[(2062.05, 2065.981), (2065.981, 2068.00), (2069.40, 2074.614), (2074.614, 2078.451), (2078.451, 2079.744),
          (2079.744, 2082.55)],
    crop=[A, B, C, D, E, F],
    grade='sigma_warm',
    caps=[
        dict(text='DO THEY LIKE\nCALL YOU', color='yellow', font='b'),
        dict(text='AND SAY LIKE', color='white', font='bi'),
        dict(text="HERE'S A GOLD MEDAL", colors=['white', 'white', 'yellow', 'yellow'], font='b'),
        dict(text='BABE', color='magenta', font='bi'),
        dict(text="LIKE YOU'RE REALLY", color='white', font='b'),
        dict(text='IMPORTANT TO US', color='cyan', font='bi'),
        dict(text='NAH', color='red', font='b'),
        dict(text='NOT AT 10 MILLION', colors=['white', 'white', 'red', 'red'], font='b'),
        dict(text='SUBSCRIBERS', color='white', font='bi'),
        dict(text='WHEN DO YOU\nGET THE CALL?', color='yellow', font='b'),
        dict(text='WHEN DOES THE CEO', colors=['white', 'white', 'white', 'yellow'], font='b'),
        dict(text='OF THE COMPANY SAY', color='white', font='bi'),
        dict(text='HEY COME AND\nHANG OUT?', color='green', font='b'),
        dict(text='I THINK YOU NEED', color='white', font='b'),
        dict(text='LIKE 40 MILLION', colors=['white', 'red', 'red'], strokes=[None, '#ffffff', '#ffffff'], font='b'),
        dict(text='YOU NEED A LITTLE', color='white', font='bi'),
        dict(text='YOU NEED LIKE', color='white', font='b'),
        dict(text='40, 50 MILLION', color='red', stroke='#ffffff', font='b'),
        dict(text='YOU HAD THE\nCALL THEN?', color='yellow', font='b'),
        dict(text='YEAH', color='green', font='bi'),
        dict(text='YOU NEED', color='white', font='b'),
        dict(text='YOU NEED A LITTLE', color='white', font='bi'),
        dict(text='BIT MORE SUBS', colors=['white', 'red', 'red'], font='b'),
    ],
    headers=[dict(t0=2062.05, t1=2065.40, text='*THE YOUTUBE CALL*', color='red', y=210.0, size=76.0)],
    zooms=[(2079.744, 2080.06, 1.0, 1.32, 720, 576, 'out')],
    flashes=[(2065.99, '#c80808', 30, 0.8), (2074.614, '#00fb00', 30, 1.0), (2079.744, '#ffffff', 14, 0.9)],
    shakes=[(2066.05, 10, 10), (2079.78, 12, 9)],
    ending=dict(text='*10 MILLION IS BROKE NOW*', color='red', font='b', size=79.0, y=1366.0, emoji='public/xs/emoji/1f923.png',
                emoji_size=220, ox=720, oy=700, s0=1.12, s1=1.42, tail=1.25),
    music=('public/resources/EDITING RESOURCES/BGSONGS/yung kai - blue (Lyrics).mp3', 35.0, -14, 0.84),
    sfx=[(2062.05, MI + 'whoosh_fast.mp3', 0.45), (2063.71, MI + 'ding.mp3', 0.30), (2064.25, MI + 'pop_bubble.mp3', 0.45),
         (2065.99, MI + 'vine_boom.mp3', 0.55), (2069.38, MI + 'swoosh.mp3', 0.45), (2071.31, MI + 'ding.mp3', 0.25),
         (2074.614, MI + 'camera_flash.mp3', 0.5), (2079.744, MI + 'sub_drop.mp3', 0.6), (-0.001, MI + 'camera_flash.mp3', 0.55), (-0.02, MI + 'end_phonk_drop.mp3', 0.5)],
    watermark=None,
    opening_zoom=True,
)
