# Editing style notes (read before every new edit)

## Default style = full deagzzz kit
- Simple edits (no SFX, no FX) were ONLY for the Aspire / Speed podcast campaign, because that campaign's rules asked for it.
  It is NOT the user's style. Every other campaign (e.g. TJR) gets the full deagzzz kit:
  vipfx text presets, `vipfx_text_realization` on the moment of realization, `*ASTERISK*` action callouts,
  flashes / shakes / pack transitions / cc, SFX from `public/xs/sfx/vipfx/`, overlays, deagzzz ending
  (freeze + fade outro + snow + pop-up + `*ACTION*` text).
- White-bar hook: TOP bar only (`barhook` with `mode='top'`, slimmer `size=200`), held ~5 s.
- Head tracking: `TRACK = 'shots'` (shot-aware; no pans across camera cuts; locked frame when head is still).
- Image pop-ups: real photos from free-licence sources (Openverse / Wikimedia Commons, CC BY / BY-SA / PD),
  background removed with rembg -> `public/xs/pop/ph_*.png` (gitignored). Use `kind='emoji', mode='photo'`.
  Place them beside the subject (left/right, chest height). NOT emoji, NOT top-middle / top-right.
- BGM `rel_db=-14`.
- LENGTH: 15-30 s, target ~20 s. Never ~1 min.
- Captions in the MIDDLE of the frame (`CAP_Y = 960`).
- Pop-ups: rise from the bottom and ease into the middle (x=540); no tilt, no white outline, no wobble (those look AI-made).
- Grade: light natural eq (the clearfast LUT turns skin red on TJR footage).

## Structure: hook -> build-up -> payoff
- Hook = text hook + first sentence (first 5 s). Direct, no dead air. Both open a loop the viewer needs closed.
- Build-up is where viewers skip: keep stakes rising every 3-5 s (new number, new risk, near-miss, tension beat).
- Payoff answers the hook, then the ending.
