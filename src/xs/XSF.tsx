// deagzzzshorts-aligned VVER2 renderer: full vertical 9:16 frame with deagzzz typography (vertical S_Gradient,
// 2-tier black shadow + Deep Glow, red+4px white stroke emphasis, Bold Italic actions), pop-bounce / S_Shake / Hue-Shift,
// exponential white & color flashes with blur, smooth B&W+blur entrances, circular spotlight dim, curved sticker arrows,
// tracked person labels, glitch bursts, red circles, emoji, B&W rewind, and fire loop.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, XSStyle, lineFit, measureLineWidth, parseToken, resolveFont, resolvePooriStyle, TextPresetId, POORI_TEXT_PRESETS} from './textStyle';
import {DeagzzzText, DEAGZZZ_STYLES, DeagzzzStyleName} from '../textstyles/DeagzzzText';

type AnyTextPresetId = TextPresetId | DeagzzzStyleName;
const isDeagzzzPreset = (p?: string): p is DeagzzzStyleName => Boolean(p && p in DEAGZZZ_STYLES);
import {
  clamp01,
  cyclicEase,
  EASE_DISPLACE,
  EASE_SNAP_OUT,
  EASE_TEXT_ZOOM_16,
  EASE_TEXT_ZOOM_51,
  EASE_TEXT_ZOOM_74,
  EASE_VIPFX_CIRCLE,
  EASE_VIPFX_COLOR_SCALE,
  EASE_VIPFX_FADE_TT,
  EASE_VIPFX_SCALE_DOWN,
  EASE_VIPFX_SCALE_UP,
  elasticEase,
  evalPooriShake,
  evalPooriSlideBlur,
  evalSeFlicker,
  evalSeShake1,
  evalSeShake2,
  evalSeShake3,
  evalVipfxShake1,
  evalVipfxShake2,
  lerp,
} from './pooriMath';
import m1 from './m1.json';
import m2 from './m2.json';
import m3 from './m3.json';
import m4 from './m4.json';
import r1 from './r1.json';
import b1 from './b1.json';
import b2 from './b2.json';
import e1 from './e1.json';
import c1 from './c1.json';
import c2 from './c2.json';
import b3 from './b3.json';
import b4 from './b4.json';
import b5 from './b5.json';
import m5 from './m5.json';
import m2b from './m2b.json';
import m6 from './m6.json';
import a1 from './a1.json';
import a2 from './a2.json';
import a3 from './a3.json';
import a4 from './a4.json';
import a5 from './a5.json';
import a6 from './a6.json';
import a7 from './a7.json';
import a8 from './a8.json';
import a9 from './a9.json';
import a10 from './a10.json';
import a11 from './a11.json';
import a12 from './a12.json';
import a13 from './a13.json';
import a14 from './a14.json';
import a20 from './a20.json';
import a21 from './a21.json';
import a22 from './a22.json';
import a23 from './a23.json';
import a24 from './a24.json';
import a25 from './a25.json';
import a26 from './a26.json';
import tjr1 from './tjr1.json';
import tjr2 from './tjr2.json';
import tjr3 from './tjr3.json';
import tjr4 from './tjr4.json';
import tjr5 from './tjr5.json';
import tjr6 from './tjr6.json';
import tjr7 from './tjr7.json';
import tjr8 from './tjr8.json';
import tjr9 from './tjr9.json';
import tjr10 from './tjr10.json';
import tjr11 from './tjr11.json';
import tjr13 from './tjr13.json';
import gm1 from './gm1.json';
import gm2 from './gm2.json';
import gm3 from './gm3.json';
import gm4 from './gm4.json';
import gm5 from './gm5.json';
import gm6 from './gm6.json';
import gm7 from './gm7.json';
import gm8 from './gm8.json';
import gm9 from './gm9.json';
import gm10 from './gm10.json';
import gm11 from './gm11.json';
import gm12 from './gm12.json';
import gm13 from './gm13.json';
import gm14 from './gm14.json';
import gm15 from './gm15.json';
import gm16 from './gm16.json';
import gm17 from './gm17.json';
import gm18 from './gm18.json';
import gm19 from './gm19.json';
import gm20 from './gm20.json';
import gm21 from './gm21.json';
import gm22 from './gm22.json';
import gm23 from './gm23.json';
import gm24 from './gm24.json';
import gm25 from './gm25.json';
import gm26 from './gm26.json';
import gm27 from './gm27.json';
import gm28 from './gm28.json';
import gm29 from './gm29.json';
import gm30 from './gm30.json';
import gm31 from './gm31.json';
import gm32 from './gm32.json';
import gm33 from './gm33.json';
import gm34 from './gm34.json';
import gm35 from './gm35.json';
import gm36 from './gm36.json';
import gm37 from './gm37.json';
import gm38 from './gm38.json';
import gm39 from './gm39.json';
import gm40 from './gm40.json';
import gm41 from './gm41.json';
import gm42 from './gm42.json';
import gm43 from './gm43.json';
import gm44 from './gm44.json';
import gm45 from './gm45.json';
import gm46 from './gm46.json';
import gm47 from './gm47.json';
import a19 from './a19.json';
import a18 from './a18.json';
import a17 from './a17.json';
import a16 from './a16.json';
import a15 from './a15.json';
import mb1 from './mb1.json';
import prowler from './prowler.json';

export const W = 1080, H = 1920;
const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type SplitPanel = {s: number; left: number; top: number; push?: number; bw?: boolean; clip?: number[]; bg?: {s: number; left: number; top: number}};
type SplitSpec = {pad: number; topH: number; botH: number; bar: number; barColor: string; top: SplitPanel; bot: SplitPanel};
type Clip = {
  f0: number; n: number; src: number; file: string | null; s: number; top: number; cx: number[]; tops?: number[];
  bw: boolean; sw?: number; sh?: number; enter: string | null; float?: boolean; zoom?: number;
  split?: SplitSpec;
};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]; png?: string; ph?: number; yk?: number[][]; xk?: number[][]; sk?: number[][]; font?: string; preset?: AnyTextPresetId};
type Ev = {
  kind: string; f0: number; f1: number; color?: string; text?: string; pts?: number[][]; rx?: number; ry?: number;
  src?: string; size?: number; from_?: number; mode?: string; y?: number; x?: number;
  rot?: number; flip?: boolean; anim?: 'type' | 'pop' | 'fade' | 'poori' | 'vipfx' | 'se'; shake?: boolean | number;
  hueShift?: number; italic?: boolean; outline?: boolean; dim?: number; feather?: number;
  glowColor?: string; noCamFx?: boolean; minY?: number;
  font?: string; shine?: number; width?: number; opacity?: number; count?: number; drain?: boolean; boost?: boolean;
  echo?: boolean; intensity?: number;
  preset?: AnyTextPresetId; dir?: 'down' | 'up' | 'left' | 'right';
  fromScale?: number; toScale?: number; angle?: number;
  pack?: 'bluegreen' | 'purplegold'; n?: number;
  freq?: number; mag?: number; flicker?: number; objPos?: string;
  hits?: (number | string)[][]; hold?: number; items?: (number | string)[][]; rings?: (number | string)[][]; presets?: string[];
  before?: string; after?: string; afterTail?: string; swapAt?: number;
  beforePreset?: AnyTextPresetId; afterPreset?: AnyTextPresetId; emojiSize?: number;
  png?: string; ph?: number; tw?: number[]; tcps?: number; pad?: number; bg?: string; fg?: string;
};
export type FData = {
  name: string; fps: number; frames: number; src: string; audio: string;
  clips: Clip[]; caps: Cap[]; ev: Ev[]; capY: number;
  capStyle?: {italic?: boolean; size?: number; font?: string; shine?: number; preset?: AnyTextPresetId};
};
export const FPROJECTS: Record<string, FData> = {
  m1: m1 as unknown as FData, m2: m2 as unknown as FData, m3: m3 as unknown as FData, m4: m4 as unknown as FData,
  r1: r1 as unknown as FData, b1: b1 as unknown as FData, b2: b2 as unknown as FData, e1: e1 as unknown as FData,
  c1: c1 as unknown as FData, c2: c2 as unknown as FData, b3: b3 as unknown as FData, b4: b4 as unknown as FData, b5: b5 as unknown as FData,
  m5: m5 as unknown as FData, m2b: m2b as unknown as FData, m6: m6 as unknown as FData, a1: a1 as unknown as FData, a2: a2 as unknown as FData, a3: a3 as unknown as FData, a4: a4 as unknown as FData, a5: a5 as unknown as FData, a6: a6 as unknown as FData, mb1: mb1 as unknown as FData, a7: a7 as unknown as FData, a8: a8 as unknown as FData, a9: a9 as unknown as FData, a10: a10 as unknown as FData, a11: a11 as unknown as FData, a12: a12 as unknown as FData, a13: a13 as unknown as FData, a14: a14 as unknown as FData, a20: a20 as unknown as FData, a21: a21 as unknown as FData, a22: a22 as unknown as FData, a23: a23 as unknown as FData, a24: a24 as unknown as FData, a25: a25 as unknown as FData, a26: a26 as unknown as FData, tjr1: tjr1 as unknown as FData, tjr2: tjr2 as unknown as FData, tjr3: tjr3 as unknown as FData, tjr4: tjr4 as unknown as FData, tjr5: tjr5 as unknown as FData, tjr6: tjr6 as unknown as FData, tjr7: tjr7 as unknown as FData, tjr8: tjr8 as unknown as FData, tjr9: tjr9 as unknown as FData, tjr10: tjr10 as unknown as FData, tjr11: tjr11 as unknown as FData, tjr13: tjr13 as unknown as FData, gm1: gm1 as unknown as FData, gm2: gm2 as unknown as FData, gm3: gm3 as unknown as FData, gm4: gm4 as unknown as FData, gm5: gm5 as unknown as FData, gm6: gm6 as unknown as FData, gm7: gm7 as unknown as FData, gm8: gm8 as unknown as FData, gm9: gm9 as unknown as FData, gm10: gm10 as unknown as FData, gm11: gm11 as unknown as FData, gm12: gm12 as unknown as FData, gm13: gm13 as unknown as FData, gm14: gm14 as unknown as FData, gm15: gm15 as unknown as FData, gm16: gm16 as unknown as FData, gm17: gm17 as unknown as FData, gm18: gm18 as unknown as FData, gm19: gm19 as unknown as FData, gm20: gm20 as unknown as FData, gm21: gm21 as unknown as FData, gm22: gm22 as unknown as FData, gm23: gm23 as unknown as FData, gm24: gm24 as unknown as FData, gm25: gm25 as unknown as FData, gm26: gm26 as unknown as FData, gm27: gm27 as unknown as FData, gm28: gm28 as unknown as FData, gm29: gm29 as unknown as FData, gm30: gm30 as unknown as FData, gm31: gm31 as unknown as FData, gm32: gm32 as unknown as FData, gm33: gm33 as unknown as FData, gm34: gm34 as unknown as FData, gm35: gm35 as unknown as FData, gm36: gm36 as unknown as FData, gm37: gm37 as unknown as FData, gm38: gm38 as unknown as FData, gm39: gm39 as unknown as FData, gm40: gm40 as unknown as FData, gm41: gm41 as unknown as FData, gm42: gm42 as unknown as FData, gm43: gm43 as unknown as FData, gm44: gm44 as unknown as FData, gm45: gm45 as unknown as FData, gm46: gm46 as unknown as FData, gm47: gm47 as unknown as FData, a19: a19 as unknown as FData, a18: a18 as unknown as FData, a17: a17 as unknown as FData, a16: a16 as unknown as FData, a15: a15 as unknown as FData, prowler: prowler as unknown as FData,
};

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const smoothstep = (x: number) => { const c = Math.max(0, Math.min(1, x)); return c * c * (3 - 2 * c); };

// Subtle organic handheld/text float (matches tutorial BCC+Camera Shake: Translation 2.0, Rotation 2.0, Speed 70)
const floatXYR = (t: number, seed = 0, ampPx = 2.0, ampDeg = 0.28) => ({
  x: ampPx * (0.65 * Math.sin(t * 2.3 + seed * 1.7) + 0.35 * Math.cos(t * 4.1 + seed)),
  y: ampPx * (0.65 * Math.cos(t * 1.9 + seed * 2.3) + 0.35 * Math.sin(t * 3.7 + seed)),
  r: ampDeg * Math.sin(t * 1.7 + seed * 3.1),
});

// Exact tutorial 4-keyframe elastic Pop-Bounce (08:42-09:05, Easy Ease stretched to 0.25 s):
// 0 ms: 40% -> 83 ms: 150% -> 183 ms: 90% -> 250 ms: 100% (peak clamped when maxPeak < 1.5 so wide lines stay inside frame)
const popScale = (t: number, maxPeak = 1.5) => {
  const peak = Math.min(1.5, maxPeak);
  if (t <= 0) return 0.40;
  if (t < 0.083) return 0.40 + (peak - 0.40) * smoothstep(t / 0.083);
  if (t < 0.183) return peak + (0.90 - peak) * smoothstep((t - 0.083) / 0.100);
  if (t < 0.250) return 0.90 + (1.00 - 0.90) * smoothstep((t - 0.183) / 0.067);
  return 1.00;
};

// Alight Motion `tile` (mirror=true): renders 3x3 mirrored edge tiles when frame is displaced so no black edges appear
const TileMirror: React.FC<{active: boolean; children: React.ReactNode}> = ({active, children}) => {
  if (!active) return <>{children}</>;
  const neighbors: ReadonlyArray<[number, number, number, number]> = [
    [0, -H, 1, -1],
    [0, H, 1, -1],
    [-W, 0, -1, 1],
    [W, 0, -1, 1],
    [-W, -H, -1, -1],
    [W, -H, -1, -1],
    [-W, H, -1, -1],
    [W, H, -1, -1],
  ];
  return (
    <AbsoluteFill style={{overflow: 'visible'}}>
      {neighbors.map(([ox, oy, sx, sy], idx) => (
        <AbsoluteFill
          key={idx}
          style={{
            transform: `translate(${ox}px, ${oy}px) scale(${sx}, ${sy})`,
            pointerEvents: 'none',
          }}>
          {children}
        </AbsoluteFill>
      ))}
      <AbsoluteFill>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};

// Camera FX on hits (including exact poori Alight Motion presets: poori_slide_blur, poori_shake, poori_zoom, poori_wave, poori_displace)
const hitsOf = (d: FData) =>
  d.ev
    .filter((e) => !e.noCamFx && (
      e.kind === 'flash' || e.kind === 'whiteflash' || e.kind === 'filmburn' || e.kind === 'punch'
      || e.kind === 'emoji' || e.kind === 'whipblur' || e.kind === 'dipblur' || e.kind === 'brightcut' || e.kind === 'blockglitch'
      || e.kind === 'poori_slide_blur' || e.kind === 'poori_shake' || e.kind === 'poori_zoom'
      || e.kind === 'poori_wave' || e.kind === 'poori_displace'
      || e.kind === 'vipfx_shake1' || e.kind === 'vipfx_shake2'
      || e.kind === 'se_shake' || e.kind === 'deagend'
      || e.kind === 'crashzoom' || e.kind === 'meme_shake'
    ))
    .map((e) => ({
      f: e.f0,
      dur: Math.max(1, e.f1 - e.f0),
      kind: e.kind,
      n: e.n ?? 1,
      dir: e.dir ?? 'down',
      mode: e.mode ?? 'smooth74',
      fromScale: e.fromScale ?? 0.88,
      toScale: e.toScale ?? 1.06,
      isFlash: e.kind === 'flash' || e.kind === 'whiteflash' || e.kind === 'filmburn',
      isWhip: e.kind === 'whipblur',
      isDip: e.kind === 'dipblur',
      isBright: e.kind === 'brightcut',
      isBlockGlitch: e.kind === 'blockglitch',
      intensity: e.intensity ?? 1.0,
      red: (e.color ?? '').toLowerCase().startsWith('#ff1') || (e.color ?? '').toLowerCase().startsWith('#ff2') || (e.color ?? '').toLowerCase() === 'red',
    }));

type CamSample = {z: number; dx: number; dy: number; rot: number; bright: number; blur: number; vBlur: number; rgb: number; glitchStrength: number; glitchSeed: number; mirror: boolean; shutterTune: number; waveAmt: number};

// Shared deagzzz ending camera motion (measured across ref_mrbeast, ref_first_thought, ref_bird, twice_weight):
// 6.7Hz + 7.5Hz crisp handheld shake + 3.9Hz wobble + 0.85Hz drift + +4.8%/s zoom-in + vertical directional blur entry
const evalDeagEndMotion = (t: number) => {
  const dx = 14 * Math.sin(2 * Math.PI * 6.7 * t + 0.4)
    + 11 * Math.sin(2 * Math.PI * 4.1 * t + 1.7)
    + 9 * Math.sin(2 * Math.PI * 0.85 * t + 0.9);
  const dy = 11 * Math.sin(2 * Math.PI * 7.5 * t + 1.9)
    + 9 * Math.sin(2 * Math.PI * 3.7 * t + 0.5)
    + 7 * Math.sin(2 * Math.PI * 0.95 * t + 2.3);
  const rot = 0.55 * Math.sin(2 * Math.PI * 6.7 * t + 1.1)
    + 0.45 * Math.sin(2 * Math.PI * 3.9 * t + 2.5);
  const z = 1.05 + 0.048 * t;
  const vBlur = t < 0.28 ? 44 * Math.exp(-t / 0.068) : 0;
  return {dx, dy, rot, z, vBlur};
};

const evalCamAt = (fExact: number, d: FData, hits: ReturnType<typeof hitsOf>): CamSample => {
  let z = 1, dx = 0, dy = 0, rot = 0, rgb = 0, blur = 0, vBlur = 0, bright = 1, glitchStrength = 0, glitchSeed = 0;
  let mirror = false, shutterTune = 0, waveAmt = 0;
  for (const h of hits) {
    const k = fExact - h.f;
    if (k < 0) continue;
    const t = k / d.fps;
    const durS = h.dur / d.fps;
    if (h.kind === 'se_shake') {
      if (k >= h.dur) continue;
      const sh = h.n === 2
        ? evalSeShake2(t, durS, h.intensity, h.f)
        : h.n === 3
          ? evalSeShake3(t, durS, h.intensity, h.f)
          : evalSeShake1(t, durS, h.intensity, h.f);
      dx += sh.x;
      dy += sh.y;
      rot += sh.rot;
      z *= sh.scale;
      bright *= Math.pow(2, sh.exposureEv * 0.45) * (1 - sh.flicker * 0.35);
      blur = Math.max(blur, sh.blurPx);
      shutterTune = Math.max(shutterTune, sh.shutterTune);
      mirror = true;
      continue;
    }
    if (h.kind === 'deagend') {
      // deagzzz ending preset (neon10 SPEC 1.2 + ref FFT): 6.7/7.5Hz S_Shake + linear zoom-in + S_Flicker + vertical blur entry
      if (k >= h.dur) continue;
      const m = evalDeagEndMotion(t);
      dx += m.dx; dy += m.dy;
      rot += m.rot;
      z *= m.z;
      const fl = 1 + 0.055 * Math.sin(2 * Math.PI * 1.0 * t) + 0.045 * Math.sin(2 * Math.PI * 8.0 * t + 1.1) + 0.035 * Math.sin(2 * Math.PI * 17.0 * t + 2.4);
      bright *= Math.min(1.18, Math.max(0.82, fl));
      if (h.mode !== 'meme') vBlur = Math.max(vBlur, m.vBlur);
      mirror = true;
      continue;
    }
    if (h.kind === 'crashzoom') {
      // Meme crash zoom: ultra-snappy cubic-out punch into face + slow creep, ZERO blur
      if (k >= h.dur) continue;
      const snapDur = Math.min(0.18, durS * 0.35);
      const pSnap = clamp01(t / Math.max(0.04, snapDur));
      const easeOut = 1 - Math.pow(1 - pSnap, 3);
      const creep = clamp01((t - snapDur) / Math.max(0.1, durS - snapDur)) * 0.07 * h.intensity;
      z *= lerp(h.fromScale, h.toScale, easeOut) + creep;
      mirror = true;
      continue;
    }
    if (h.kind === 'meme_shake') {
      // Meme boom shake: crisp damped impact tremor, ZERO blur
      if (k >= h.dur) continue;
      const p = clamp01(t / Math.max(0.05, durS));
      const env = Math.pow(1 - p, 1.8) * h.intensity;
      dx += 28 * env * Math.sin(t * 2 * Math.PI * 19 + h.f);
      dy += 22 * env * Math.cos(t * 2 * Math.PI * 23 + h.f * 1.3);
      rot += 2.2 * env * Math.sin(t * 2 * Math.PI * 15 + h.f * 0.7);
      z *= 1 + 0.08 * env;
      mirror = true;
      continue;
    }
    if (h.kind === 'vipfx_shake1') {
      if (k >= h.dur) continue;
      const sh = evalVipfxShake1(t, durS, h.intensity, h.f);
      dx += sh.x;
      dy += sh.y;
      rot += sh.rot;
      z *= sh.scale;
      bright *= Math.pow(2, sh.exposureEv * 0.52);
      blur = Math.max(blur, sh.blurPx);
      shutterTune = Math.max(shutterTune, sh.shutterTune);
      mirror = true;
      continue;
    }
    if (h.kind === 'vipfx_shake2') {
      if (k >= h.dur) continue;
      const sh = evalVipfxShake2(t, durS, h.intensity, h.f);
      dx += sh.x;
      dy += sh.y;
      rot += sh.rot;
      z *= sh.scale;
      bright *= Math.pow(2, sh.exposureEv * 0.48);
      blur = Math.max(blur, sh.blurPx);
      shutterTune = Math.max(shutterTune, sh.shutterTune);
      mirror = true;
      continue;
    }
    if (h.kind === 'poori_slide_blur') {
      if (k >= h.dur) continue;
      const sb = evalPooriSlideBlur(t, durS, h.dir, h.intensity);
      dx += sb.dx;
      dy += sb.dy;
      bright *= Math.pow(2, sb.exposureEv * 0.65);
      shutterTune = Math.max(shutterTune, sb.shutterTune);
      mirror = true;
      continue;
    }
    if (h.kind === 'poori_shake') {
      if (k >= h.dur) continue;
      const sh = evalPooriShake(t, durS, h.intensity, h.f);
      dx += sh.x;
      dy += sh.y;
      rot += sh.rot;
      z *= sh.scale;
      shutterTune = Math.max(shutterTune, sh.blurTune);
      mirror = true;
      continue;
    }
    if (h.kind === 'poori_zoom') {
      if (k >= h.dur) continue;
      const p = clamp01(k / Math.max(1, h.dur - 1));
      const easeK = h.mode === 'elastic'
        ? elasticEase(p, 0.31705728, 0.12849265)
        : h.mode === 'snap'
          ? EASE_SNAP_OUT(p)
          : h.mode === 'smooth51'
            ? EASE_TEXT_ZOOM_51(p)
            : EASE_TEXT_ZOOM_74(p);
      z *= lerp(h.fromScale, h.toScale, easeK);
      shutterTune = Math.max(shutterTune, (1 - p) * 1.4 * h.intensity);
      mirror = true;
      continue;
    }
    if (h.kind === 'poori_wave') {
      if (k >= h.dur) continue;
      const p = clamp01(k / Math.max(1, h.dur - 1));
      waveAmt = Math.max(waveAmt, Math.sin(p * Math.PI) * h.intensity);
      continue;
    }
    if (h.kind === 'poori_displace') {
      if (k >= h.dur) continue;
      const p = clamp01(k / Math.max(1, h.dur - 1));
      const mag = 50 * (1 - EASE_DISPLACE(p)) * h.intensity;
      const evo = 22.41 * (1 - EASE_DISPLACE(p));
      dx += mag * Math.sin(evo * 2.1 + h.f);
      dy += mag * Math.cos(evo * 1.7 + h.f * 1.3);
      shutterTune = Math.max(shutterTune, 1.9 * (1 - p) * h.intensity);
      mirror = true;
      continue;
    }
    if (h.isWhip) {
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const bell = Math.sin(p * Math.PI);
      z = Math.max(z, 1 + 0.28 * bell * h.intensity);
      blur = Math.max(blur, 28 * bell * h.intensity);
      bright = Math.max(bright, 1 + 0.72 * bell * h.intensity);
      continue;
    }
    if (h.isDip) {
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const bell = Math.sin(p * Math.PI);
      z = Math.max(z, 1 + 0.12 * bell * h.intensity);
      blur = Math.max(blur, 16 * bell * h.intensity);
      bright = Math.min(bright, 1 - 0.45 * bell * h.intensity);
      continue;
    }
    if (h.isBright) {
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const bell = Math.sin(p * Math.PI);
      z = Math.max(z, 1 + 0.14 * bell * h.intensity);
      blur = Math.max(blur, 12 * bell * h.intensity);
      bright = Math.max(bright, 1 + 0.65 * bell * h.intensity);
      continue;
    }
    if (h.isBlockGlitch) {
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const env = Math.sin(p * Math.PI);
      glitchStrength = Math.max(glitchStrength, env * h.intensity);
      glitchSeed = h.f + Math.round(k) * 19;
      rgb = Math.max(rgb, 18 * env * h.intensity);
      z = Math.max(z, 1 + 0.08 * env * h.intensity);
      dx += 14 * env * Math.sin(k * 7.3 + h.f);
      continue;
    }
    if (t > 0.65) continue;
    z = Math.max(z, 1 + 0.16 * h.intensity * Math.exp(-t / 0.11));
    if (t < 0.30) {
      const a = 24 * h.intensity * (1 - t / 0.30);
      dx += a * Math.sin(t * 28.0 + h.f);
      dy += a * Math.cos(t * 34.0 + h.f * 1.3);
      const peakBlur = (h.isFlash ? 16.0 : 5.0) * h.intensity;
      blur = Math.max(blur, peakBlur * Math.exp(-t / 0.10));
    }
    if (h.red && t < 0.22) rgb = Math.max(rgb, 14 * h.intensity * (1 - t / 0.22));
  }
  return {z, dx, dy, rot, bright, blur, vBlur, rgb, glitchStrength, glitchSeed, mirror, shutterTune, waveAmt};
};

const CamFX: React.FC<{d: FData; children: React.ReactNode}> = ({d, children}) => {
  const f = useCurrentFrame();
  const hits = hitsOf(d);
  const s = evalCamAt(f, d, hits);

  // Multi-sample Motion Blur shutter (com.alightcreative.effects.motionblur4):
  // Samples transform at 5 temporal offsets across [f - shutterSpan/2, f + shutterSpan/2]
  const shutterSamples: CamSample[] = [];
  if (s.shutterTune > 0.12) {
    const span = Math.min(1.6, 0.36 * s.shutterTune);
    const prevS = evalCamAt(Math.max(0, f - span), d, hits);
    const nextS = evalCamAt(f + span, d, hits);
    const vel = Math.hypot(nextS.dx - prevS.dx, nextS.dy - prevS.dy) + Math.abs(nextS.z - prevS.z) * 600 + Math.abs(nextS.rot - prevS.rot) * 16;
    if (vel > 5) {
      const nSub = 5;
      for (let i = 0; i < nSub; i++) {
        const u = (i / (nSub - 1)) - 0.5;
        shutterSamples.push(evalCamAt(Math.max(0, f + u * span * 2), d, hits));
      }
    }
  }
  // Directional softness proportional to shutter velocity so ultra-fast 750px slides look seamless
  let motionSoftBlur = 0;
  if (shutterSamples.length >= 2) {
    const first = shutterSamples[0];
    const last = shutterSamples[shutterSamples.length - 1];
    const travel = Math.hypot(last.dx - first.dx, last.dy - first.dy);
    motionSoftBlur = Math.min(18, travel * 0.032 * Math.min(2.5, s.shutterTune));
  }

  const totalBlur = Math.max(s.blur, motionSoftBlur);
  const tr = `translate(${s.dx.toFixed(1)}px, ${s.dy.toFixed(1)}px) rotate(${s.rot.toFixed(2)}deg) scale(${s.z.toFixed(4)})`;
  const waveId = s.waveAmt > 0.02 ? `camwave-${f}` : undefined;
  const vBlurId = s.vBlur > 0.5 ? `camvblur-${f}` : undefined;
  const fltParts = [
    totalBlur > 0.25 ? `blur(${totalBlur.toFixed(1)}px)` : '',
    vBlurId ? `url(#${vBlurId})` : '',
    Math.abs(s.bright - 1) > 0.02 ? `brightness(${s.bright.toFixed(3)})` : '',
    waveId ? `url(#${waveId})` : '',
  ].filter(Boolean);
  const slices = s.glitchStrength > 0.08
    ? Array.from({length: 6}, (_, i) => {
        const y0 = ((s.glitchSeed * (i + 3) * 17) % 82);
        const hPct = 5 + ((s.glitchSeed + i * 11) % 12);
        const dir = ((s.glitchSeed + i) % 2 === 0 ? 1 : -1);
        const shift = dir * (22 + ((s.glitchSeed * (i + 1) * 13) % 58)) * s.glitchStrength;
        return {y0, y1: Math.max(0, 100 - y0 - hPct), shift};
      })
    : [];

  const needMirror = s.mirror && (Math.abs(s.dx) > 4 || Math.abs(s.dy) > 4 || s.z < 0.99 || Math.abs(s.rot) > 0.2);

  return (
    <AbsoluteFill style={{filter: fltParts.join(' ') || undefined}}>
      {waveId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={waveId} x="-10%" y="-10%" width="120%" height="120%">
              <feTurbulence type="fractalNoise" baseFrequency="0.008 0.022" numOctaves={2} seed={f % 97} result="t" />
              <feDisplacementMap in="SourceGraphic" in2="t" scale={18 * s.waveAmt} xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>
        </svg>
      )}
      {vBlurId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={vBlurId} x="-5%" y="-25%" width="110%" height="150%">
              <feGaussianBlur stdDeviation={`0 ${s.vBlur.toFixed(1)}`} />
            </filter>
          </defs>
        </svg>
      )}
      {shutterSamples.length >= 2 ? (
        shutterSamples.map((sm, idx) => (
          <AbsoluteFill
            key={'mb' + idx}
            style={{
              opacity: idx === 0 ? 1 : 1 / (idx + 1),
              transform: `translate(${sm.dx.toFixed(1)}px, ${sm.dy.toFixed(1)}px) rotate(${sm.rot.toFixed(2)}deg) scale(${sm.z.toFixed(4)})`,
            }}>
            <TileMirror active={needMirror}>{children}</TileMirror>
          </AbsoluteFill>
        ))
      ) : (
        <AbsoluteFill style={{transform: tr}}>
          <TileMirror active={needMirror}>{children}</TileMirror>
        </AbsoluteFill>
      )}
      {slices.map((sl, i) => (
        <AbsoluteFill
          key={'gl' + i}
          style={{
            clipPath: `inset(${sl.y0}% 0% ${sl.y1}% 0%)`,
            transform: `translateX(${sl.shift.toFixed(1)}px)`,
          }}>
          {children}
        </AbsoluteFill>
      ))}
      {s.rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.52, transform: `translateX(${s.rgb.toFixed(1)}px)`, filter: 'sepia(1) saturate(9) hue-rotate(-50deg)'}}>{children}</AbsoluteFill>}
      {s.rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.52, transform: `translateX(${(-s.rgb).toFixed(1)}px)`, filter: 'sepia(1) saturate(9) hue-rotate(150deg)'}}>{children}</AbsoluteFill>}
    </AbsoluteFill>
  );
};

// Subtle dark vignette around frame edges (softened when se_cc + SE_CC grade already apply vignette)
const Vignette: React.FC<{soft?: boolean}> = ({soft}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, transparent 58%, rgba(0,0,0,${soft ? 0.14 : 0.36}) 100%)`}} />
);

// Shot entrance: smooth ~0.46 s B&W+blur / white-flash / crisp punch-zoom settle + front-loaded exponential zoom-in (tutorial 06:26) + optional subtle float
const ClipView: React.FC<{c: Clip; d: FData}> = ({c, d}) => {
  const f = useCurrentFrame();
  const absF = c.f0 + f;
  const cx = c.cx[Math.min(c.cx.length - 1, f)];
  const isPunch = c.enter === 'punch';
  const enterN = Math.max(4, Math.round((isPunch ? 0.24 : 0.46) * d.fps));
  const k = c.enter ? 1 - Math.pow(1 - Math.min(1, f / enterN), 3) : 1; // 0 -> 1 cubic ease-out
  const zEnter = c.enter ? 1 + (isPunch ? 0.11 : 0.22) * (1 - k) : 1;
  const blur = c.enter && !isPunch ? 14 * (1 - k) : 0;
  // Front-loaded exponential ease-out push-in (matches AE Speed Graph 102% -> 110%): starts at 1.000 at f=0
  const zoomAmt = c.zoom ?? 0.085;
  const progress = Math.min(1, f / Math.max(1, c.n));
  const zPush = 1 + zoomAmt * (1 - Math.exp(-4.0 * progress));
  // Optional subtle BCC+Camera Shake handheld drift (disabled in first 1.0 s per standing preference)
  const useFloat = Boolean(c.float) && absF >= d.fps;
  const fl = useFloat ? floatXYR(f / d.fps, c.f0, 4.0, 0.40) : {x: 0, y: 0, r: 0};
  const floatScale = useFloat ? 1.024 : 1;

  const base = c.bw ? 'grayscale(1) contrast(1.28) brightness(1.04)' : '';
  const fx = k < 1 && !isPunch
    ? (c.enter === 'bw' ? ` grayscale(${(1 - k).toFixed(3)})` : c.enter === 'white' ? ` brightness(${(1 + 1.35 * (1 - k)).toFixed(3)})` : '')
      + ` blur(${blur.toFixed(1)}px)`
    : '';
  // Tutorial white-solid exponential flash on white entrance
  const tSec = f / d.fps;
  const whiteSolidA = c.enter === 'white' && tSec < 0.30 ? Math.pow(1 - tSec / 0.30, 2.4) * 0.96 : 0;

  const sw = c.sw ?? 1920;
  const sh = c.sh ?? 1080;
  const isWide = sh * c.s < 1435;
  const bgScale = 1480 / sh;
  const bgCx = Math.min(sw - W / (2 * bgScale), Math.max(W / (2 * bgScale), cx));
  const vidTop = c.tops ? c.tops[Math.min(c.tops.length - 1, Math.max(0, f))] : c.top;

  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <AbsoluteFill
        style={{
          filter: (base + fx).trim() || undefined,
          transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(zEnter * zPush * floatScale).toFixed(4)})`,
        }}>
        {isWide && (
          <OffthreadVideo
            src={staticFile(c.file ?? d.src)}
            startFrom={c.file ? 0 : Math.round(c.src * d.fps)}
            muted
            style={{
              position: 'absolute',
              left: W / 2 - bgCx * bgScale,
              top: (H - sh * bgScale) / 2,
              width: sw * bgScale,
              height: sh * bgScale,
              maxWidth: 'none',
              filter: 'blur(26px) brightness(0.76) saturate(1.06)',
            }}
          />
        )}
        <OffthreadVideo
          src={staticFile(c.file ?? d.src)}
          startFrom={c.file ? 0 : Math.round(c.src * d.fps)}
          muted
          style={{
            position: 'absolute',
            left: W / 2 - cx * c.s,
            top: vidTop,
            width: sw * c.s,
            height: sh * c.s,
            maxWidth: 'none',
            WebkitMaskImage: isWide ? 'linear-gradient(180deg, transparent 0%, black 3.5%, black 96.5%, transparent 100%)' : undefined,
            maskImage: isWide ? 'linear-gradient(180deg, transparent 0%, black 3.5%, black 96.5%, transparent 100%)' : undefined,
          }}
        />
      </AbsoluteFill>
      {whiteSolidA > 0.01 && <AbsoluteFill style={{background: '#ffffff', opacity: whiteSolidA}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#f9e504', mixBlendMode: 'color', opacity: 0.85 * (1 - k)}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#fff3a0', mixBlendMode: 'screen', opacity: 0.35 * (1 - k)}} />}
    </AbsoluteFill>
  );
};

// DeagzGaming 50/50 split-screen view (short4 / short6 / not_expecting): facecam crop on top, gameplay crop below,
// crisp white horizontal divider bar with subtle drop shadow along the seam, independent panel push-in & optional per-panel B&W.
const SplitClipView: React.FC<{c: Clip; d: FData}> = ({c, d}) => {
  const f = useCurrentFrame();
  const absF = c.f0 + f;
  const sp = c.split!;
  const isPunch = c.enter === 'punch';
  const enterN = Math.max(4, Math.round((isPunch ? 0.24 : 0.46) * d.fps));
  const k = c.enter ? 1 - Math.pow(1 - Math.min(1, f / enterN), 3) : 1;
  const zEnter = c.enter ? 1 + (isPunch ? 0.11 : 0.22) * (1 - k) : 1;
  const blur = c.enter && !isPunch ? 14 * (1 - k) : 0;
  const zoomAmt = c.zoom ?? 0.0;
  const progress = Math.min(1, f / Math.max(1, c.n));
  const zPush = 1 + zoomAmt * (1 - Math.exp(-4.0 * progress));
  const useFloat = Boolean(c.float) && absF >= d.fps;
  const fl = useFloat ? floatXYR(f / d.fps, c.f0, 4.0, 0.40) : {x: 0, y: 0, r: 0};
  const floatScale = useFloat ? 1.024 : 1;

  const base = c.bw ? 'grayscale(1) contrast(1.28) brightness(1.04)' : '';
  const fx = k < 1 && !isPunch
    ? (c.enter === 'bw' ? ` grayscale(${(1 - k).toFixed(3)})` : c.enter === 'white' ? ` brightness(${(1 + 1.35 * (1 - k)).toFixed(3)})` : '')
      + ` blur(${blur.toFixed(1)}px)`
    : '';
  const tSec = f / d.fps;
  const whiteSolidA = c.enter === 'white' && tSec < 0.30 ? Math.pow(1 - tSec / 0.30, 2.4) * 0.96 : 0;

  const sw = c.sw ?? 1920;
  const sh = c.sh ?? 1080;
  const vidSrc = staticFile(c.file ?? d.src);
  const startFrom = c.file ? 0 : Math.round(c.src * d.fps);

  const renderPanel = (panel: SplitPanel, y: number, h: number) => {
    const pPush = 1 + (panel.push ?? 0) * (1 - Math.exp(-4.0 * progress));
    const pFilter = panel.bw ? 'grayscale(1) contrast(1.25) brightness(1.02)' : undefined;
    return (
      <div style={{position: 'absolute', left: 0, top: y, width: W, height: h, overflow: 'hidden', background: '#000'}}>
        <div
          style={{
            position: 'absolute',
            left: 0,
            top: 0,
            width: W,
            height: h,
            filter: pFilter,
            transform: pPush !== 1 ? `scale(${pPush.toFixed(4)})` : undefined,
            transformOrigin: '50% 50%',
          }}>
          {panel.clip && panel.bg ? (
            <>
              <OffthreadVideo
                src={vidSrc}
                startFrom={startFrom}
                muted
                style={{
                  position: 'absolute', left: panel.bg.left, top: panel.bg.top,
                  width: sw * panel.bg.s, height: sh * panel.bg.s, maxWidth: 'none',
                  filter: 'blur(26px) brightness(0.6)',
                }}
              />
              <div style={{position: 'absolute', left: panel.clip[0], top: panel.clip[1], width: panel.clip[2], height: panel.clip[3], overflow: 'hidden'}}>
                <OffthreadVideo
                  src={vidSrc}
                  startFrom={startFrom}
                  muted
                  style={{position: 'absolute', left: panel.left, top: panel.top, width: sw * panel.s, height: sh * panel.s, maxWidth: 'none'}}
                />
              </div>
            </>
          ) : (
            <OffthreadVideo
              src={vidSrc}
              startFrom={startFrom}
              muted
              style={{
                position: 'absolute',
                left: panel.left,
                top: panel.top,
                width: sw * panel.s,
                height: sh * panel.s,
                maxWidth: 'none',
              }}
            />
          )}
        </div>
      </div>
    );
  };

  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <AbsoluteFill
        style={{
          filter: (base + fx).trim() || undefined,
          transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(zEnter * zPush * floatScale).toFixed(4)})`,
        }}>
        {renderPanel(sp.top, sp.pad, sp.topH)}
        {renderPanel(sp.bot, sp.pad + sp.topH, sp.botH)}
        {sp.bar > 0 && (
          <div
            style={{
              position: 'absolute',
              left: 0,
              top: sp.pad + sp.topH - sp.bar / 2,
              width: W,
              height: sp.bar,
              background: sp.barColor || '#ffffff',
              boxShadow: '0 3px 12px rgba(0,0,0,0.55), 0 -2px 8px rgba(0,0,0,0.35)',
            }}
          />
        )}
      </AbsoluteFill>
      {whiteSolidA > 0.01 && <AbsoluteFill style={{background: '#ffffff', opacity: whiteSolidA}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#f9e504', mixBlendMode: 'color', opacity: 0.85 * (1 - k)}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#fff3a0', mixBlendMode: 'screen', opacity: 0.35 * (1 - k)}} />}
    </AbsoluteFill>
  );
};

// deagzzz head tracking: caption top/x follows the speaker's face (builder writes yk / xk = [[frame, val], ...])
const capTop = (c: Cap, f: number, dflt: number): number => {
  if (!c.yk || !c.yk.length) return dflt;
  if (c.yk.length === 1) return c.yk[0][1];
  return interpolate(f, c.yk.map((k) => k[0]), c.yk.map((k) => k[1]), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};
const capOffX = (c: Cap, f: number): number => {
  if (!c.xk || !c.xk.length) return 0;
  if (c.xk.length === 1) return c.xk[0][1];
  return interpolate(f, c.xk.map((k) => k[0]), c.xk.map((k) => k[1]), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};
const capScale = (c: Cap, f: number): number => {
  if (!c.sk || !c.sk.length) return 1;
  if (c.sk.length === 1) return c.sk[0][1];
  return interpolate(f, c.sk.map((k) => k[0]), c.sk.map((k) => k[1]), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};

// vipfx / poori preset entrance (scale + opacity) from the pack XML keyframes; shared by Action and Captions
const presetEnter = (preset: TextPresetId, t: number, dur: number, maxPopPeak: number): {sc: number; op: number} => {
  let sc = 1; let op = 1;
  // Exact vipfx XML & preset_poori.xml scale & opacity curves per text layer!
  if (preset === 'vipfx_text_popup') {
    // Texts L0: scale 1.055->1.391 (0.76->1.0) over 0.325s via elastic(0.3580729, 1.0, 0.0, 0.56369483)
    const p = clamp01(t / Math.min(0.325, Math.max(0.18, dur * 0.30)));
    sc = lerp(0.76, 1.0, elasticEase(p, 0.3580729, 0.135));
    op = clamp01(t / 0.11);
  } else if (preset === 'vipfx_text_scale' || preset === 'vipfx_text') {
    // Texts L1: scale 0.65->1.00 over 37% (EASE_VIPFX_SCALE_UP), hold to 75%, then 1.00->0.68 (EASE_VIPFX_SCALE_DOWN)
    const pUp = clamp01(t / Math.max(0.20, dur * 0.3708));
    const pDn = clamp01((t - dur * 0.7546) / Math.max(0.14, dur * 0.2454));
    sc = t < dur * 0.7546 ? lerp(0.65, 1.0, EASE_VIPFX_SCALE_UP(pUp)) : lerp(1.0, 0.68, EASE_VIPFX_SCALE_DOWN(pDn));
    op = clamp01(t / Math.max(0.08, dur * 0.11));
  } else if (preset === 'vipfx_text_money') {
    // Texts L4: giant slam-down elastic 2.224->1.404 (1.55->1.00) over 0.458s via elastic(0.35416666, 1.0, 0.0, 1.0)
    const p = clamp01(t / Math.min(0.458, Math.max(0.22, dur * 0.28)));
    const peakStart = Math.min(1.52, maxPopPeak);
    sc = lerp(peakStart, 1.0, elasticEase(p, 0.35416666, 0.14));
    op = Math.min(1, t / 0.04 + 0.6);
  } else if (preset === 'vipfx_text_colorchange') {
    // Texts L3: scale 0.87->1.00 over 58% via cubicBezier(0, 0, 0.44641986, 1)
    sc = lerp(0.87, 1.0, EASE_VIPFX_COLOR_SCALE(clamp01(t / Math.max(0.22, dur * 0.5828))));
    op = 1;
  } else if (preset === 'vipfx_text_texture') {
    // Texts L6: scale 0.87->1.00 over 75% via cubicBezier(0, 0, 0.7448, 1)
    sc = lerp(0.87, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / Math.max(0.22, dur * 0.7475))));
    op = 1;
  } else if (preset === 'vipfx_text_fade' || preset === 'vipfx_text_realization' || preset === 'vipfx_text_stroke') {
    sc = 1.0;
    op = 1;
  } else if (preset === 'poori_text_blue_pop') {
    // L45: scale 0.379->0.923 (0.41->1.0) over 0.492s via elastic(0.31705728, 1.0, 0.12849265, 1.0)
    const p = clamp01(t / Math.min(0.492, Math.max(0.24, dur * 0.35)));
    sc = lerp(0.41, 1.0, elasticEase(p, 0.31705728, 0.12849265));
    op = Math.min(1, t / 0.05 + 0.5);
  } else if (preset === 'poori_text_orange') {
    // L39: scale 0.643->0.999 over 0.492*dur via cubicBezier(0,0,0.15583333,1)
    const p = clamp01(t / Math.max(0.22, dur * 0.4923));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(p));
    op = 1;
  } else if (preset === 'poori_text_red_stroke') {
    // L46: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.51,1), fade-in 0.12*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  } else if (preset === 'poori_text_pink') {
    // L43: scale 0.529->1.000 over 0.417*dur via cubicBezier(0,0,0.74,1), fade-in 0.10*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4174));
    sc = lerp(0.529, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.09, dur * 0.10));
  } else if (preset === 'poori_text_gold_aura' || preset === 'poori_text_green_stroke') {
    // Group 1/2 callout titles: snappy pop-settle
    sc = popScale(t, Math.min(1.22, maxPopPeak));
    op = Math.min(1, t / 0.06 + 0.45);
  } else {
    // L40, L41, L42, L44: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.74,1)
    const p = clamp01(t / Math.max(0.24, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  }
  return {sc, op};
};

// Speech captions: soft per-word fade-in (~0.10 s), smooth Easy Ease scale-in (93% -> 100%), subtle organic float, clean exit fade-out
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => (e.kind === 'action' || e.kind === 'textswap' || e.kind === 'r3text') && (e.y === undefined || Math.abs(e.y - d.capY) < 110) && f >= e.f0 && f < e.f1)) return null;
  if (c.png) {   // exact r3 style (render_text.py) pre-rendered PNG, centred on capY, quick pop-in
    const t = (f - c.f0) / d.fps;
    const sc = t < 0.12 ? 0.86 + 0.14 * smoothstep(t / 0.12) * 1.04 : 1.0;
    const op = Math.min(1, t / 0.05);
    const ph = c.ph ?? 400;
    return <Img src={staticFile(c.png)} style={{position: 'absolute', left: 0, width: W, height: ph, top: capTop(c, f, d.capY) - ph / 2,
      transform: `translateX(${capOffX(c, f).toFixed(1)}px) scale(${sc.toFixed(4)})`, transformOrigin: '50% 50%', opacity: op}} />;
  }
  const rawPreset = c.preset ?? d.capStyle?.preset;
  if (isDeagzzzPreset(rawPreset)) {
    const dur = Math.max(0.05, (c.f1 - c.f0) / d.fps);
    const fullText = c.lines.map((l) => l.map((w) => w.t).join(' ')).join('\n');
    const wordStarts = c.lines.flatMap((l) => l.map((w) => Math.max(0, (w.f - c.f0) / d.fps)));
    const spec = DEAGZZZ_STYLES[rawPreset];
    const baseSc = d.capStyle?.size ? d.capStyle.size / (spec.font.size || 80) : W / (spec.reference_width || 1440);
    const offX = capOffX(c, f);
    const maxW = Math.max(540, 940 - Math.abs(offX) * 1.6);
    return (
      <Sequence from={c.f0} durationInFrames={Math.max(1, c.f1 - c.f0)} layout="none">
        <div
          style={{
            position: 'absolute', left: 0, width: W, top: capTop(c, f, d.capY),
            transform: `translate(${offX.toFixed(1)}px, 0px) scale(${capScale(c, f).toFixed(4)})`,
            transformOrigin: '50% 45%',
          }}>
          <DeagzzzText
            style={rawPreset}
            text={fullText}
            durationInSeconds={dur}
            width={W}
            scale={baseSc}
            wordStartTimes={wordStarts}
            maxWidthPx={maxW}
            accentMask={c.lines.flatMap((l) => l.map((w) => Boolean(w.c && w.c !== 'white')))}
          />
        </div>
      </Sequence>
    );
  }
  const preset = rawPreset as TextPresetId | undefined;
  const baseSt = resolveFont(c.font ?? d.capStyle?.font, XS_DEFAULT);
  const st0: XSStyle = {
    ...baseSt,
    size: d.capStyle?.size ?? baseSt.size,
    shine: d.capStyle?.shine ?? baseSt.shine,
  };
  const t = (f - c.f0) / d.fps;
  const rem = (c.f1 - f) / d.fps;
  const dur = (c.f1 - c.f0) / d.fps;
  const st = preset ? resolvePooriStyle(preset, st0, t, dur) : st0;
  const lineItalic = Boolean(d.capStyle?.italic);
  const isSePreset = Boolean(preset && preset.startsWith('se_text'));
  // Scale-in: Speed Edits text_anim.xml uses clean steady scale (1.0) with soft 0.175s per-word opacity fade-in;
  // legacy poori/vipfx presets keep subtle 0.91->1.00 push.
  // vipfx / poori presets: each caption plays its preset's own pack-XML entrance (pop-up elastic, scale up/down, money slam, ...)
  const pe = preset && !isSePreset && c.f0 >= d.fps ? presetEnter(preset, t, dur, 1.4) : {sc: 1, op: 1};
  const scIn = (c.f0 < d.fps || isSePreset)
    ? 1.0
    : preset
      ? pe.sc
      : 0.93 + 0.07 * smoothstep(t / 0.26);
  const scDrift = isSePreset ? 1.0 : 1 + Math.min(0.03, 0.02 * t);
  // Exit fade-out: text_anim.xml fades out cleanly over final ~0.17s (no blur smear for se_text)
  const exitDur = isSePreset ? 0.15 : 0.12;
  const exitO = dur > 0.36 ? Math.min(1, rem / exitDur) : 1;
  const exitBlur = !isSePreset && exitO < 0.99 ? (1 - exitO) * 3.5 : 0;
  // Subtle organic float (Limes captions track head cleanly with minimal jitter)
  const fl = f >= d.fps ? floatXYR(t, c.f0, isSePreset ? 0.9 : 1.8, isSePreset ? 0.10 : 0.22) : {x: 0, y: 0, r: 0};
  const wordFadeFrames = Math.max(2, Math.round((isSePreset ? 0.14 : 0.10) * d.fps));
  const fit = Math.min(...c.lines.map((x) => lineFit(x.map((w) => w.t), st)));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: capTop(c, f, d.capY), opacity: exitO * pe.op,
        filter: exitBlur > 0.15 ? `blur(${exitBlur.toFixed(1)}px)` : undefined,
        transform: `translate(${(capOffX(c, f) + fl.x).toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(scIn * scDrift * capScale(c, f)).toFixed(4)})`,
        transformOrigin: '50% 45%',
      }}>
      {c.lines.map((l, i) => (
        <XSLine
          key={i} t={t} dur={dur} st={st0} seed={c.f0 + i} fitOverride={fit} italic={lineItalic} preset={preset}
          gs={l.map((w) => {
            const wp = f < w.f ? 0 : Math.min(1, (f - w.f + 1) / wordFadeFrames);
            return {t: w.t, c: w.c, o: wp, b: wp > 0 && wp < 1 ? 2.2 * (1 - wp) : 0};
          })}
        />
      ))}
    </div>
  );
};

// Action / emphasis caption: supports anim: 'type' | 'pop' | 'fade' | 'poori' and exact poori text presets (`e.preset`)
const Action: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const rem = (n - f) / d.fps;
  const rawPreset = e.preset;
  if (isDeagzzzPreset(rawPreset)) {
    const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : null;
    const posX = pt ? pt[0] - W / 2 : (e.x !== undefined ? e.x - W / 2 : 0);
    const posY = pt ? pt[1] : (e.y ?? d.capY);
    const trackSc = pt && pt.length >= 3 ? pt[2] : 1;
    const spec = DEAGZZZ_STYLES[rawPreset];
    const baseSc = e.size ? e.size / (spec.font.size || 80) : W / (spec.reference_width || 1440);
    return (
      <div
        style={{
          position: 'absolute', left: 0, width: W, top: posY,
          transform: `translate(${posX.toFixed(1)}px, 0px) scale(${trackSc.toFixed(4)})`,
          transformOrigin: '50% 45%',
        }}>
        <DeagzzzText
          style={rawPreset}
          text={e.text ?? ''}
          durationInSeconds={dur}
          width={W}
          scale={baseSc}
          maxWidthPx={940}
        />
      </div>
    );
  }
  const preset = rawPreset as TextPresetId | undefined;
  const sp = preset ? POORI_TEXT_PRESETS[preset] : undefined;
  const anim = e.anim ?? (preset ? (preset.startsWith('se_text') ? 'se' : preset.startsWith('vipfx_') ? 'vipfx' : 'poori') : 'type');
  const italic = e.italic ?? (sp ? sp.italic : true);
  const outline = Boolean(e.outline) || Boolean(sp?.strokePx);
  const baseSt = resolveFont(e.font, XS_DEFAULT);
  const st0: XSStyle = {...baseSt, size: e.size ?? Math.round(baseSt.size * 1.10), shine: e.shine ?? baseSt.shine};
  const st = preset ? resolvePooriStyle(preset, st0, t, dur) : st0;
  const text = e.text ?? '';
  const color = e.color ?? (sp ? sp.defaultColor : 'yellow');

  const toks = anim === 'type' ? text.split('') : text.split(' ');
  const gapEm = anim === 'type' ? 0 : st.gap;
  const baseFit = lineFit(toks, st, gapEm, 1.07);
  const renderedW = measureLineWidth(toks, st, gapEm) * baseFit;
  const maxPopPeak = Math.min(1.5, Math.max(1.16, (1080 - 72) / Math.max(1, renderedW)));

  let sc = 1;
  let op = 1;
  if (anim === 'se' && preset) {
    // Speed Edits text_anim.xml: crisp steady scale (subtle slide/blur on se_text4/outro), clean opacity fade-out over final 0.17s
    sc = preset === 'se_text4' ? lerp(0.88, 1.0, EASE_SNAP_OUT(clamp01(t / 0.20))) : 1.0;
    op = preset === 'se_text5' ? 1.0 : clamp01(t / 0.12);
  } else if ((anim === 'vipfx' || anim === 'poori') && preset) {
    ({sc, op} = presetEnter(preset, t, dur, maxPopPeak));
  } else if (anim === 'pop') {
    sc = popScale(t, maxPopPeak);
    op = Math.min(1, t / 0.05 + 0.40);
  } else if (anim === 'fade') {
    sc = 0.90 + 0.10 * smoothstep(t / 0.28);
    op = smoothstep(t / 0.18);
  } else {
    sc = 1 + Math.min(0.04, 0.03 * t);
  }
  if (dur > 0.45) op *= Math.min(1, rem / (anim === 'se' ? 0.167 : 0.14));

  // Tutorial S_Shake on exclamation text (Amplitude 0.30 -> 0.00, Frequency 20 Hz, Motion Blur)
  let sx = 0, sy = 0, sBlur = 0;
  if (e.shake) {
    const amp = (typeof e.shake === 'number' ? e.shake : 1.0) * 18 * Math.max(0, 1 - t / Math.max(0.25, dur));
    sx = amp * Math.sin(t * 20 * Math.PI * 2 * 0.37 + e.f0);
    sy = amp * Math.cos(t * 20 * Math.PI * 2 * 0.53 + e.f0 * 1.7);
    sBlur = Math.min(4.5, amp * 0.22);
  }

  // Subtle organic float
  const fl = (e.f0 + f) >= d.fps ? floatXYR(t, e.f0 + 19, 2.0, 0.30) : {x: 0, y: 0, r: 0};
  const hueDeg = e.hueShift ? e.hueShift * Math.min(1, t / Math.max(0.2, dur)) : 0;

  // Position & optional face-size scale: tracked pts ([x, y] or [x, y, scale]) or static (x, y)
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : null;
  const posX = pt ? pt[0] - W / 2 : (e.x !== undefined ? e.x - W / 2 : 0);
  const posY = pt ? pt[1] : (e.y ?? d.capY);
  const trackSc = pt && pt.length >= 3 ? pt[2] : 1;
  sc *= trackSc;

  // Build glyphs (Fade Up Characters for 'type', full words for 'pop'/'fade'/'poori')
  // For L40/L42/L44 texttransform presets, reveal words progressively via XML end curve
  const rate = 30 / d.fps;
  const useTextTransform = (anim === 'poori' || anim === 'vipfx') && (
    preset === 'poori_text_wave_pink' || preset === 'poori_text_rainbow' || preset === 'poori_text_fire'
    || preset === 'vipfx_text_fade' || preset === 'vipfx_text_colorchange' || preset === 'vipfx_text_realization'
    || preset === 'vipfx_text_texture' || preset === 'vipfx_text_stroke'
  );
  const wordsArr = text.split(' ');
  const isSeWordFade = anim === 'se' && preset && preset !== 'se_text5';
  const gs = anim === 'type'
    ? text.split('').map((ch, i) => ({
        t: ch,
        c: color,
        o: Math.max(0, Math.min(1, (f * rate - i + 1) / 2.2)),
        outline,
      }))
    : isSeWordFade
      ? wordsArr.map((w, i) => {
          const wStart = i * 0.16;
          const wo = clamp01((t - wStart) / 0.175);
          return {t: w, c: color, o: wo, outline};
        })
      : useTextTransform
      ? wordsArr.map((w, i) => {
          const pRev = clamp01(t / Math.max(0.22, dur * 0.45));
          const revEnd = clamp01(lerp(0.18, 1.0, preset === 'vipfx_text_fade' ? EASE_VIPFX_FADE_TT(pRev) : pRev));
          const wPos = (i + 0.5) / Math.max(1, wordsArr.length);
          const wo = clamp01((revEnd - wPos + 0.24) / 0.24);
          return {t: w, c: color, o: wo, outline};
        })
      : wordsArr.map((w) => ({t: w, c: color, o: 1, outline}));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: posY, opacity: op,
        transform: `translate(${(posX + sx + fl.x).toFixed(1)}px, ${(sy + fl.y).toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${sc.toFixed(4)})`,
        transformOrigin: '50% 45%',
        filter: sBlur > 0.25 ? `blur(${sBlur.toFixed(1)}px)` : undefined,
      }}>
      <XSLine t={t} dur={dur} st={st0} gs={gs} gap={anim === 'type' ? 0 : st.gap} seed={e.f0} fitOverride={baseFit} italic={italic} hueDeg={hueDeg} preset={preset} glowColor={e.glowColor} />
    </div>
  );
};

// Colour flash (Pass 3 calibrated against short1 1.48s R=255/G=23 & short3 8.68s G=242: explosive solid + color + screen impact!)
const Flash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const col = parseToken(e.color ?? '#ff1f14').col;
  const isRed = col.toLowerCase().startsWith('#ff1') || col.toLowerCase().startsWith('#ff2');
  const k = isRed ? 4.8 : 5.4;
  const inten = e.intensity ?? 1.0;
  const aSolid = 0.36 * inten * Math.exp(-k * 1.6 * t);
  const aCol = 0.72 * inten * Math.exp(-k * t);
  const aScr = 0.42 * inten * Math.exp(-k * 1.25 * t);
  return (
    <>
      <AbsoluteFill style={{background: col, opacity: aSolid}} />
      <AbsoluteFill style={{background: col, mixBlendMode: 'color', opacity: aCol}} />
      <AbsoluteFill style={{background: col, mixBlendMode: 'screen', opacity: aScr}} />
    </>
  );
};

// Tutorial White Solid flash transition (06:42-07:08 + short5 8.65s): full-white peak hold (~40ms) then steep exponential ease-out
const WhiteFlash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const dur = Math.max(0.16, (e.f1 - e.f0) / d.fps);
  const t = f / d.fps;
  const hold = 0.038;
  const a = t <= hold ? 1.0 : Math.pow(Math.max(0, 1 - (t - hold) / Math.max(0.10, dur - hold)), 2.3);
  const tint = e.color ?? '#ffffff';
  return <AbsoluteFill style={{background: tint, opacity: a}} />;
};

// Hard-cut punch (one posterised B&W frame, then one white frame)
const Punch: React.FC = () => {
  const f = useCurrentFrame();
  return f === 0 ? <AbsoluteFill style={{backdropFilter: 'grayscale(1) contrast(9) brightness(1.1)'}} /> : <AbsoluteFill style={{background: '#fff'}} />;
};

// Tutorial Circular Spotlight Dim (04:27-04:53): dims everything outside an ellipse around the subject to ~50% brightness
const Spotlight: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const fadeF = Math.min(4, Math.floor(n / 3));
  const o = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) : 1;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? H * 0.42];
  const rx = e.rx ?? 290;
  const ry = e.ry ?? rx;
  const dim = e.dim ?? 0.52;
  const feather = e.feather ?? 12;
  const maskId = `spot-${e.f0}-${Math.round(rx)}`;
  const blurId = `spotb-${e.f0}-${Math.round(rx)}`;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o, pointerEvents: 'none'}}>
      <defs>
        <filter id={blurId} x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation={feather} />
        </filter>
        <mask id={maskId}>
          <rect x={0} y={0} width={W} height={H} fill="#ffffff" />
          <ellipse cx={pt[0]} cy={pt[1]} rx={rx} ry={ry} fill="#000000" filter={feather > 0 ? `url(#${blurId})` : undefined} />
        </mask>
      </defs>
      <rect x={0} y={0} width={W} height={H} fill={`rgba(0,0,0,${dim})`} mask={`url(#${maskId})`} />
    </svg>
  );
};

// Tutorial Curved Red Sticker Arrow (04:53-05:04, red-sticker-arrow-6.png + short1 10.5s): bold curved arrow with crisp white outline + glow
const Arrow: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W * 0.5, e.y ?? H * 0.45];
  const s = e.size ?? 230;
  const rot = e.rot ?? 0;
  const flipX = e.flip ? -1 : 1;
  const col = parseToken(e.color ?? '#ee1b24').col;
  const sc = interpolate(t, [0, 0.10, 0.20], [0.25, 1.14, 1.0], clamp);
  const op = interpolate(t, [0, 0.07, Math.max(0.10, dur - 0.10), dur], [0, 1, 1, 0], clamp);
  const wob = Math.sin(t * 5.0 + e.f0) * 2.5;
  return (
    <svg
      width={s} height={s} viewBox="0 0 200 200"
      style={{
        position: 'absolute', left: pt[0] - s / 2, top: pt[1] - s / 2, opacity: op, overflow: 'visible',
        transform: `rotate(${(rot + wob).toFixed(2)}deg) scale(${(sc * flipX).toFixed(4)}, ${sc.toFixed(4)})`,
        filter: `drop-shadow(0 0 12px ${col}aa) drop-shadow(0 6px 10px rgba(0,0,0,0.65))`,
      }}>
      {/* Bold curved sticker arrow pointing right-up by default; rotate with e.rot to aim anywhere */}
      <path
        d="M 24 168 C 28 100, 68 62, 126 62 L 122 30 L 184 78 L 122 128 L 126 96 C 84 96, 52 122, 34 174 Z"
        fill={col} stroke="#ffffff" strokeWidth={11} strokeLinejoin="round" paintOrder="stroke fill"
      />
    </svg>
  );
};

// Person / Subject Label with matching glowing down-triangle (short1 29s LA KNIGHT, 30s ISHOWSPEED; short2 0.5s ISHOWSPEED)
const Label: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const raw = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? 300];
  const col = parseToken(e.color ?? 'cyan').col;
  const st: XSStyle = {...resolveFont(e.font, XS_DEFAULT), size: e.size ?? 44};
  // keep the whole label (text + triangle) inside the frame and below the top title hook
  const halfW = Math.min(W / 2 - 60, ((e.text ?? '').length * st.size * 0.72) / 2 + 24);
  const pt = [
    Math.max(60 + halfW, Math.min(W - 60 - halfW, raw[0])),
    Math.max(e.minY ?? 420, Math.min(H - 560, raw[1])),
  ];
  const sc = interpolate(t, [0, 0.10, 0.20], [0.5, 1.10, 1.0], clamp);
  const dur = n / d.fps;
  const op = interpolate(t, [0, 0.07, Math.max(0.10, dur - 0.10), dur], [0, 1, 1, 0], clamp);
  const fl = (e.f0 + f) >= d.fps ? floatXYR(t, e.f0 + 7, 1.5, 0.20) : {x: 0, y: 0, r: 0};
  const words = (e.text ?? '').split(' ').map((w) => ({t: w, c: e.color ?? 'cyan', o: 1}));
  return (
    <div
      style={{
        position: 'absolute', left: pt[0] - W / 2, top: pt[1] - 68, width: W, opacity: op,
        display: 'flex', flexDirection: 'column', alignItems: 'center',
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) scale(${sc.toFixed(4)})`,
        transformOrigin: '50% 80%',
      }}>
      <div style={{width: '100%'}}>
        <XSLine t={t} st={st} gs={words} seed={e.f0} italic={e.italic ?? true} />
      </div>
      <svg width={44} height={26} viewBox="0 0 44 26" style={{marginTop: 4, overflow: 'visible', filter: `drop-shadow(0 0 10px ${col}) drop-shadow(0 3px 5px rgba(0,0,0,0.85))`}}>
        <polygon points="4,2 40,2 22,23" fill={col} stroke="#ffffff" strokeWidth={1.8} strokeLinejoin="round" />
      </svg>
    </div>
  );
};

// Brief VHS / horizontal scanline glitch burst (short3 10.0 s)
const Glitch: React.FC<{e: Ev}> = ({e}) => {
  const f = useCurrentFrame();
  const seed = (e.f0 + f * 37) % 97;
  const bars = [
    {y: (seed * 19) % 1600, h: 10 + (seed % 18), c: 'rgba(255,255,255,0.75)'},
    {y: ((seed * 31 + 420) % 1650), h: 6 + (seed % 12), c: 'rgba(44,242,255,0.55)'},
    {y: ((seed * 43 + 880) % 1700), h: 14 + (seed % 20), c: 'rgba(255,46,22,0.45)'},
    {y: ((seed * 23 + 1220) % 1750), h: 5 + (seed % 10), c: 'rgba(255,255,255,0.65)'},
  ];
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{backdropFilter: 'saturate(0.35) contrast(1.25)'}} />
      {bars.map((b, i) => (
        <div key={i} style={{position: 'absolute', left: 0, width: W, top: b.y, height: b.h, background: b.c, mixBlendMode: 'screen'}} />
      ))}
    </AbsoluteFill>
  );
};

// Thin glowing callout ellipse (default red, or custom e.color e.g. green), pops in, follows the tracked object
const Circle: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const [x, y] = e.pts![Math.min(e.pts!.length - 1, f)];
  const p = interpolate(t, [0, 0.14], [1.3, 1], clamp); const o = interpolate(t, [0, 0.07], [0, 1], clamp);
  const col = parseToken(e.color ?? '#ff1f1f').col;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o, filter: `drop-shadow(0 0 8px ${col}) drop-shadow(0 0 3px rgba(0,0,0,0.75))`}}>
      <ellipse cx={x} cy={y} rx={e.rx! * p} ry={e.ry! * p} fill="none" stroke={col} strokeWidth={7} transform={`rotate(-6 ${x} ${y})`} />
    </svg>
  );
};

const Emoji: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const n = Math.max(1, e.f1 - e.f0); const dur = n / d.fps;
  const s = e.size ?? 190;
  // deagzzz ending emoji: big overshoot pop -> settles slightly see-through (~0.85) -> slow float bob (short3/5/7/Limes closers)
  const endStyle = e.mode === 'end';
  const p = endStyle ? interpolate(t, [0, 0.12, 0.26, 0.40], [0.15, 1.42, 0.94, 1], clamp) : interpolate(t, [0, 0.10, 0.20], [0.2, 1.18, 1], clamp);
  const op = interpolate(t, [0, 0.06, Math.max(0.10, dur - 0.12), dur], [0, 1, 1, 0], clamp)
    * (endStyle ? interpolate(t, [0.26, 0.55], [1, e.opacity ?? 0.85], clamp) : 1);
  const wob = endStyle ? 0 : Math.sin(t * 8.0) * 3;
  const bob = endStyle ? Math.sin(t * 2.4) * 7 : 0;
  const glow = e.glowColor ?? 'rgba(255,230,140,0.92)';
  const commonStyle: React.CSSProperties = {
    position: 'absolute', left: (e.x ?? W / 2) - s / 2, top: (e.y ?? d.capY) - s - 8, width: s, height: s, opacity: op,
    transform: `translateY(${bob.toFixed(1)}px) scale(${p.toFixed(4)}) rotate(${wob.toFixed(2)}deg)`,
    filter: `drop-shadow(0 0 22px ${glow}) drop-shadow(0 0 46px ${glow}) drop-shadow(0 8px 12px rgba(0,0,0,0.68))`,
  };
  // Shockwave ghost echo pulse (ref_fx f=745-760: expanding translucent emoji 1.0x -> 3.4x fading out over 0.48s)
  const echoDur = 0.48;
  const echoP = Math.min(1, t / echoDur);
  const showEcho = Boolean(e.echo) && t < echoDur;
  const echoScale = 1.0 + 2.4 * (1 - Math.pow(1 - echoP, 2.2));
  const echoOp = 0.58 * Math.pow(1 - echoP, 1.6);
  const echoStyle: React.CSSProperties = {
    position: 'absolute', left: (e.x ?? W / 2) - s / 2, top: (e.y ?? d.capY) - s - 8, width: s, height: s,
    opacity: echoOp, pointerEvents: 'none',
    transform: `scale(${echoScale.toFixed(4)})`,
    filter: `blur(${(echoP * 5).toFixed(1)}px) drop-shadow(0 0 28px ${glow})`,
  };
  if (e.mode === 'photo') {
    // real-photo cut-out: rises from below the frame and eases into place (no tilt, no outline), drops back out at the end
    const ww = e.size ?? 460;
    const inP = interpolate(t, [0, 0.28], [0, 1], clamp);
    const outP = interpolate(t, [dur - 0.2, dur], [0, 1], clamp);
    const ease = (v: number) => 1 - Math.pow(1 - v, 3);
    const easeIn = (v: number) => v * v * v;
    const dy = (1 - ease(inP)) * 900 + easeIn(outP) * 900;
    return (
      <Img src={staticFile(e.src!)} style={{position: 'absolute', left: (e.x ?? W / 2) - ww / 2, top: e.y ?? 1180, width: ww,
        transform: `translateY(calc(-50% + ${dy.toFixed(1)}px))`, filter: 'drop-shadow(0 16px 22px rgba(0,0,0,0.55))'}} />
    );
  }
  const renderGlyph = (st: React.CSSProperties) => e.src
    ? <Img src={staticFile(e.src)} style={st} />
    : <div style={{...st, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: Math.round(s * 0.82), lineHeight: 1}}>{e.text ?? '🔥'}</div>;
  return (
    <>
      {showEcho && renderGlyph(echoStyle)}
      {renderGlyph(commonStyle)}
    </>
  );
};

// Small white context tag above the caption
const Tag: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? d.capY - 50}}>
      <XSLine t={f / d.fps} st={{...XS_DEFAULT, size: Math.round(XS_DEFAULT.size * 0.58)}} gs={e.text!.split(' ').map((w) => ({t: w, c: e.color ?? 'white', o: 1}))} />
    </div>
  );
};

// Big white rewind glyph for B&W time skip
const Rewind: React.FC = () => {
  const f = useCurrentFrame(); const o = 0.8 + 0.2 * Math.sin(f / 2);
  const tri = (x: number) => `M ${x} 0 L ${x} 150 L ${x - 125} 75 Z`;
  return (
    <svg width={290} height={150} style={{position: 'absolute', left: W - 360, top: 330, opacity: o, filter: 'drop-shadow(0 4px 10px rgba(0,0,0,0.6))'}}>
      <path d={tri(140)} fill="#fff" /><path d={tri(275)} fill="#fff" />
    </svg>
  );
};

// Meme / snow / optical video overlay (keyed .webm or black-bg screen-blended; supports e.opacity and mode='deagend' 0.75s black fade sync)
const Overlay: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const fadeOutN = e.mode === 'deagend' ? Math.max(4, Math.round(0.38 * d.fps)) : 4;
  const endF = e.mode === 'deagend' ? Math.max(5, n - 2) : Math.max(5, n);
  const o = interpolate(f, [0, 3, Math.max(4, endF - fadeOutN), endF], [0, 1, 1, 0], clamp) * (e.opacity ?? 1.0);
  const alpha = e.src!.endsWith('.webm');
  return (
    <AbsoluteFill style={{mixBlendMode: alpha ? 'normal' : 'screen', opacity: o, pointerEvents: 'none'}}>
      <OffthreadVideo src={staticFile(e.src!)} transparent={alpha} startFrom={Math.round((e.from_ ?? 0) * d.fps)} muted style={{width: W, height: H, objectFit: 'cover'}} />
    </AbsoluteFill>
  );
};

// Fixed title hook at the top (clean & motionless in first 1.0s; ~word=accent, ^word=red_outline, _word=hollow white_outline)
const Title: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const t = f / d.fps;
  const rawPreset = e.preset;
  if (isDeagzzzPreset(rawPreset)) {
    const dur = Math.max(0.1, (e.f1 - e.f0) / d.fps);
    const spec = DEAGZZZ_STYLES[rawPreset];
    const baseSc = e.size ? e.size / (spec.font.size || 80) : W / (spec.reference_width || 1440);
    const cleanText = (e.text ?? '').replace(/\|/g, '\n').replace(/[~^_]/g, '');
    if (e.src) {
      const iconSz = Math.round((e.size ?? 54) * 1.22);
      return (
        <div
          style={{
            position: 'absolute', left: 0, width: W, top: e.y ?? 200,
            display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12,
          }}>
          <div style={{display: 'inline-block'}}>
            <DeagzzzText style={rawPreset} text={cleanText} durationInSeconds={dur} width={W - iconSz - 60} scale={baseSc} maxWidthPx={W - iconSz - 120} noEntry={t < 1.0} />
          </div>
          <Img
            src={staticFile(e.src)}
            style={{
              width: iconSz, height: iconSz, flexShrink: 0,
              filter: 'drop-shadow(0 4px 10px rgba(0,0,0,0.85)) drop-shadow(0 0 10px rgba(255,255,255,0.35))',
            }}
          />
        </div>
      );
    }
    return (
      <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? 200}}>
        <DeagzzzText style={rawPreset} text={cleanText} durationInSeconds={dur} width={W} scale={baseSc} maxWidthPx={940} noEntry={t < 1.0} />
      </div>
    );
  }
  const preset = rawPreset as TextPresetId | undefined;
  const baseSt = resolveFont(e.font, XS_DEFAULT);
  const st0: XSStyle = {...baseSt, size: e.size ?? 64, shine: e.shine ?? baseSt.shine};
  const st = preset ? resolvePooriStyle(preset, st0, 0, 2.0) : st0;
  const accent = e.color ?? 'yellow';
  const lines = (e.text ?? '').split('|').map((l) =>
    l.trim().split(' ').map((w) => {
      if (w.startsWith('^')) return {t: w.slice(1), c: 'red_outline', o: 1};
      if (w.startsWith('_')) return {t: w.slice(1), c: 'hollow', o: 1};
      if (w.startsWith('~')) return {t: w.slice(1), c: accent, o: 1};
      return {t: w, c: 'white', o: 1};
    }),
  );
  const fit = Math.min(...lines.map((l) => lineFit(l.map((w) => w.t), st)));
  // Subtle living hover starting cleanly after 1.0 s (zero motion during first 1.0 s per standing preference)
  const flRamp = smoothstep((t - 1.0) / 0.4);
  const rawFl = floatXYR(t, 13, 1.8, 0.18);
  const fl = {x: rawFl.x * flRamp, y: rawFl.y * flRamp, r: rawFl.r * flRamp};
  // Static shine phase in first 1.0 s so frame 0..24 stays clean & motionless
  const tShine = t < 1.0 ? 0.5 : t;
  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: e.y ?? 200,
        display: 'flex', flexDirection: 'column', gap: 6,
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg)`,
        transformOrigin: '50% 50%',
      }}>
      {lines.map((l, i) => <XSLine key={i} t={tShine} st={st0} seed={i + 7} fitOverride={fit} italic={Boolean(e.italic)} gs={l} preset={preset} />)}
    </div>
  );
};

// Blazing warm gold film burn (short2 5.1s, short5 28.95s peak_lum=243.6, short6 8.67s/40.5s) or pink/cyan light leak
const LightLeak: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const p = f / Math.max(1, n - 1);
  // Fast front-loaded flash peak (~20% into duration), smooth warm exponential tail
  const env = p < 0.22 ? smoothstep(p / 0.22) : Math.pow(Math.max(0, 1 - (p - 0.22) / 0.78), 1.9);
  const mode = (e.color ?? 'gold').toLowerCase();
  const cHot = mode === 'pink' ? 'rgba(255,220,250,0.98)' : mode === 'cyan' ? 'rgba(220,252,255,0.98)' : 'rgba(255,252,210,0.98)';
  const c1 = mode === 'pink' ? 'rgba(255,60,210,0.95)' : mode === 'cyan' ? 'rgba(60,235,255,0.92)' : 'rgba(255,205,55,0.98)';
  const c2 = mode === 'pink' ? 'rgba(255,115,240,0.78)' : mode === 'cyan' ? 'rgba(150,245,255,0.75)' : 'rgba(255,110,20,0.82)';
  const cx1 = 22 + p * 42;
  const cx2 = 80 - p * 38;
  const peakWash = env * env * 0.62 * (e.opacity ?? 0.96);
  return (
    <>
      {/* Peak film-burn exposure wash so dark studio shots genuinely blaze golden-white like short5 28.95s */}
      <AbsoluteFill
        style={{
          opacity: peakWash, pointerEvents: 'none',
          background: `radial-gradient(ellipse 95% 85% at ${cx1.toFixed(1)}% 35%, ${cHot} 0%, ${c1} 45%, ${c2} 85%, transparent 100%)`,
        }}
      />
      <AbsoluteFill style={{mixBlendMode: 'screen', opacity: env * (e.opacity ?? 0.96), pointerEvents: 'none'}}>
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse 85% 75% at ${cx1.toFixed(1)}% 28%, ${cHot} 0%, ${c1} 36%, ${c2} 66%, transparent 92%), radial-gradient(ellipse 80% 70% at ${cx2.toFixed(1)}% 72%, ${cHot} 0%, ${c1} 38%, transparent 82%)`,
          }}
        />
      </AbsoluteFill>
    </>
  );
};

// Anamorphic optical flare + drifting white dust/sparkle particles (short1 28.95s)
const Flare: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const p = f / Math.max(1, n - 1);
  const env = interpolate(p, [0, 0.14, 0.72, 1], [0, 1, 0.88, 0], clamp);
  const tint = e.color ?? '#9ceeff';
  const y = e.y ?? 340;
  const dots = Array.from({length: 24}, (_, i) => {
    const sx = ((i * 197 + e.f0 * 31) % 980) + 50;
    const sy = ((i * 313 + e.f0 * 53) % 1520) + 180;
    const sz = 4 + (i % 5) * 3;
    const dx = Math.sin(t * 2.1 + i * 1.3) * 20;
    const dy = -t * (38 + (i % 5) * 16);
    return {x: sx + dx, y: sy + dy, sz, o: 0.48 + 0.50 * Math.abs(Math.sin(t * 5 + i))};
  });
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: env * (e.opacity ?? 0.95), pointerEvents: 'none'}}>
      {/* Horizontal anamorphic streak + bright center core */}
      <div
        style={{
          position: 'absolute', left: -120, width: W + 240, top: y - 75, height: 150,
          background: `radial-gradient(ellipse 58% 48% at 50% 50%, rgba(255,255,255,0.98) 0%, ${tint}cc 30%, transparent 74%)`,
          filter: 'blur(9px)',
        }}
      />
      <div
        style={{
          position: 'absolute', left: -120, width: W + 240, top: y - 10, height: 20,
          background: `linear-gradient(90deg, transparent 0%, ${tint}aa 25%, rgba(255,255,255,0.98) 50%, ${tint}aa 75%, transparent 100%)`,
          filter: 'blur(3px)',
        }}
      />
      {/* Drifting bokeh dust particles */}
      {dots.map((pt, i) => (
        <div
          key={i}
          style={{
            position: 'absolute', left: pt.x, top: pt.y, width: pt.sz, height: pt.sz, borderRadius: '50%',
            background: '#ffffff', opacity: pt.o, boxShadow: `0 0 ${pt.sz * 2.5}px ${tint}`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};

// 35mm Orange-to-White Full-Bleed Film Burn Transition (ref_fx f=593-601 & f=660-667: orange edge burn -> pure whiteout -> crisp settle)
const FilmBurn: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const p = f / Math.max(1, n - 1);
  // Warm orange-amber swells 0..0.52, blazing pure whiteout peak at 0.50..0.64, cool clean fade 0.64..1.0
  const warmEnv = p < 0.52 ? smoothstep(p / 0.52) : Math.pow(Math.max(0, 1 - (p - 0.52) / 0.48), 1.8);
  const whitePeak = p < 0.40 ? 0 : p < 0.56 ? smoothstep((p - 0.40) / 0.16) : Math.pow(Math.max(0, 1 - (p - 0.56) / 0.44), 2.2);
  const cx = 15 + p * 70;
  return (
    <>
      <AbsoluteFill
        style={{
          mixBlendMode: 'screen', opacity: warmEnv * (e.opacity ?? 0.98), pointerEvents: 'none',
          background: `radial-gradient(ellipse 95% 90% at ${cx.toFixed(1)}% 48%, rgba(255,235,140,0.98) 0%, rgba(255,145,25,0.92) 48%, rgba(255,65,10,0.65) 85%, transparent 100%)`,
        }}
      />
      {whitePeak > 0.01 && (
        <AbsoluteFill style={{background: '#fffdf5', opacity: whitePeak * 0.96, pointerEvents: 'none'}} />
      )}
    </>
  );
};

// Standalone drifting white sparkle/dust bokeh particles (ref_fx f=745-790)
const Particles: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const p = f / Math.max(1, n - 1);
  const env = interpolate(p, [0, 0.12, 0.85, 1], [0, 1, 1, 0], clamp);
  const count = e.count ?? 28;
  const tint = e.color ?? '#ffffff';
  const dots = Array.from({length: count}, (_, i) => {
    const sx = ((i * 197 + e.f0 * 41) % 1020) + 30;
    const sy = ((i * 337 + e.f0 * 67) % 1720) + 100;
    const sz = 3 + (i % 4) * 2.5;
    const dx = Math.sin(t * 1.8 + i * 1.7) * 24;
    const dy = -t * (32 + (i % 5) * 14);
    const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * 4.2 + i * 2.1));
    return {x: sx + dx, y: ((sy + dy) % H + H) % H, sz, o: tw};
  });
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: env * (e.opacity ?? 0.85), pointerEvents: 'none'}}>
      {dots.map((pt, i) => (
        <div
          key={i}
          style={{
            position: 'absolute', left: pt.x, top: pt.y, width: pt.sz, height: pt.sz, borderRadius: '50%',
            background: '#ffffff', opacity: pt.o, boxShadow: `0 0 ${pt.sz * 2.5}px ${tint}`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};

// Iconic red "!" alert badge OR custom floating reaction text ("???", "?!", etc. — ref_fx f=406-428) above subject's head
const Alert: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W * 0.56, e.y ?? 420];
  const trackSc = pt.length >= 3 ? pt[2] : 1;
  const s = e.size ?? 170;
  const sc = popScale(t, 1.35) * trackSc;
  const op = interpolate(t, [0, 0.06, Math.max(0.10, dur - 0.10), dur], [0, 1, 1, 0], clamp);
  const wob = Math.sin(t * 7.5 + e.f0) * 3.5;
  if (e.text) {
    const baseSt = resolveFont(e.font, XS_DEFAULT);
    const st: XSStyle = {...baseSt, size: e.size ?? 68};
    const col = e.color ?? 'yellow';
    return (
      <div
        style={{
          position: 'absolute', left: pt[0] - W / 2, top: pt[1] - st.size / 2, width: W, opacity: op, pointerEvents: 'none',
          transform: `rotate(${((e.rot ?? 0) + wob).toFixed(1)}deg) scale(${sc.toFixed(4)})`,
          transformOrigin: '50% 50%',
        }}>
        <XSLine t={t} dur={dur} st={st} gs={[{t: e.text, c: col, o: 1}]} seed={e.f0 + 3} italic={e.italic ?? true} preset={e.preset} />
      </div>
    );
  }
  const col = parseToken(e.color ?? '#ff1e1e').col;
  return (
    <svg
      width={s} height={s} viewBox="0 0 120 140"
      style={{
        position: 'absolute', left: pt[0] - s / 2, top: pt[1] - s / 2, opacity: op, overflow: 'visible',
        transform: `rotate(${((e.rot ?? 12) + wob * 0.5).toFixed(1)}deg) scale(${sc.toFixed(4)})`,
        filter: `drop-shadow(0 0 18px rgba(0,0,0,0.85)) drop-shadow(0 0 14px ${col}aa)`,
      }}>
      <path d="M 46 14 L 78 14 L 70 84 L 52 84 Z" fill={col} stroke="#140000" strokeWidth={5} strokeLinejoin="round" />
      <circle cx={61} cy={112} r={14} fill={col} stroke="#140000" strokeWidth={5} />
    </svg>
  );
};

// Pixelated Minecraft hearts row (short2 0.5s, short6 25.0-27.5s), optional drain animation
const Hearts: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const p = f / Math.max(1, n - 1);
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? 340];
  const count = e.count ?? 4;
  const s = e.size ?? 68;
  const op = interpolate(t, [0, 0.10, Math.max(0.14, dur - 0.14), dur], [0, 1, 1, 0], clamp);
  const sc = interpolate(t, [0, 0.10, 0.20], [0.4, 1.12, 1.0], clamp);
  const filled = e.drain ? Math.max(0, Math.round(count * (1 - p))) : count;
  const totalW = count * (s + 8) - 8;
  return (
    <div
      style={{
        position: 'absolute', left: pt[0] - totalW / 2, top: pt[1] - s / 2, display: 'flex', gap: 8, opacity: op,
        transform: `scale(${sc.toFixed(4)})`, filter: 'drop-shadow(0 6px 12px rgba(0,0,0,0.75))',
      }}>
      {Array.from({length: count}, (_, i) => {
        const alive = i < filled;
        return (
          <svg key={i} width={s} height={s} viewBox="0 0 16 16" shapeRendering="crispEdges">
            <path d="M2,3 h4 v1 h1 v1 h2 v-1 h1 v-1 h4 v1 h1 v4 h-1 v2 h-1 v1 h-1 v1 h-1 v1 h-1 v1 h-1 v1 h-2 v-1 h-1 v-1 h-1 v-1 h-1 v-1 h-1 v-2 h-1 v-4 h1 z" fill="#180000" />
            <path d="M3,4 h3 v1 h1 v1 h2 v-1 h1 v-1 h3 v4 h-1 v2 h-1 v1 h-1 v1 h-1 v1 h-2 v-1 h-1 v-1 h-1 v-1 h-1 v-2 h-1 z" fill={alive ? '#ff1820' : '#404040'} />
            {alive && <rect x="4" y="5" width="2" height="2" fill="#ff9e9e" />}
          </svg>
        );
      })}
    </div>
  );
};

// Brand / campaign logo watermark (e.g., Aspire with Emma Grede logo — guaranteed clearly visible over all backgrounds)
const Watermark: React.FC<{e: Ev}> = ({e}) => {
  const w = e.width ?? 260;
  const x = e.x ?? W - w - 44;
  const y = e.y ?? 58;
  const op = e.opacity ?? 0.92;
  const boost = e.boost ?? true;
  const imgStyle: React.CSSProperties = {
    position: 'absolute', left: 0, top: 0, width: w, height: 'auto',
    filter: 'drop-shadow(0 2px 8px rgba(0,0,0,0.85)) drop-shadow(0 0 2px rgba(0,0,0,0.95))',
  };
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, opacity: op, pointerEvents: 'none'}}>
      {/* Source aspire1.png has 40% pre-baked alpha; dual-pass boost makes it crisp & clearly legible on every frame */}
      <Img src={staticFile(e.src!)} style={imgStyle} />
      {boost && <Img src={staticFile(e.src!)} style={{...imgStyle, filter: 'drop-shadow(0 0 6px rgba(0,0,0,0.65))'}} />}
    </div>
  );
};

// Fire burst loop overlay
const Fire: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const o = e.mode === 'out' ? interpolate(f, [0, n], [1, 0], clamp) : interpolate(f, [0, n - 1], [0.35, 1], clamp);
  const s = 1920 / 720 * 1.15;
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: o}}>
      <OffthreadVideo
        src={staticFile('xs/fire.mp4')}
        startFrom={Math.round((e.from_ ?? 0) * d.fps)}
        muted
        style={{position: 'absolute', width: 1280 * s, height: 720 * s, left: W / 2 - 640 * s, top: H / 2 - 360 * s, maxWidth: 'none'}}
      />
    </AbsoluteFill>
  );
};

// Poori Alight Motion Color Correction / Lift Stack (preset_poori.xml):
//   cc1: L3-L9 (gradientoverlay2 #fff->#000 a=0.25 + center circle +0.50 EV spotlight + dual linear-dodge edge streaks + soft-light satvib +0.155)
//   cc2: L31-L38 (cc1 + multiply cyan-teal colorize -177.5° @ 0.35 + soft-light cool teal colorize -123.2°)
//   red: Group 1 L1-L5 (channelmap R=R, G=0, B=0 crimson aura freeze-frame grade)
//   gold: Group 2 L1-L8 (warm color-dodge #ffa900 @ 0.496 + screen golden halation bloom #884f00 @ 0.498)
const PooriCC: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  // Smooth fade-in/out for short CC bursts (red/gold aura shots), full hold for continuous cc1/cc2
  const isBurst = mode === 'red' || mode === 'gold';
  const fadeF = isBurst ? Math.min(4, Math.floor(n / 4)) : 0;
  const env = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) * strength : strength;

  if (mode === 'red') {
    // Group 1 L5 channelmap(red=0, green=4, blue=4, alpha=3) + L3 center exposure(+0.17, gamma=0.81)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{backdropFilter: 'contrast(1.16) brightness(1.06)', background: 'rgba(255,0,0,0.92)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 58% at 50% 48%, rgba(255,65,45,0.28) 0%, transparent 72%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.12) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }

  if (mode === 'gold') {
    // Group 2 L7 warm amber glaze (#ffa900) + L8 screen golden threshold halation (#884f00) + soft-light warm olive tint
    // Uses smooth soft-light + screen (avoids CSS 8-bit color-dodge banding on dark studio hair/shadows)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,198,64,0.42) 0%, rgba(255,148,18,0.28) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill
          style={{
            background: 'radial-gradient(ellipse 78% 68% at 50% 44%, rgba(255,232,140,0.42) 0%, rgba(230,145,24,0.26) 48%, rgba(136,79,0,0.16) 78%, transparent 100%)',
            mixBlendMode: 'screen',
          }}
        />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,245,200,0.14) 0%, rgba(40,20,0,0.24) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }

  const isCC2 = mode === 'cc2';
  return (
    <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
      {/* L3/L37 gradientoverlay2 (#fff -> #000, alpha=0.25, blendMode=1) */}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.14) 0%, rgba(0,0,0,0.22) 100%)', mixBlendMode: 'overlay'}} />
      {/* L4/L35 center .circle gaussianblur(2.0) + exposure(+0.50 EV) luminous subject spotlight */}
      <AbsoluteFill
        style={{
          background: 'radial-gradient(ellipse 56% 48% at 50% 47%, rgba(255,255,255,0.20) 0%, rgba(255,255,255,0.06) 56%, transparent 100%)',
          mixBlendMode: 'soft-light',
        }}
      />
      {/* L5-L7 / L31-L34 dual linear-dodge feathered edge bloom (stretchsegment 900 + wipe2 feather 100) */}
      <AbsoluteFill
        style={{
          background: 'linear-gradient(90deg, rgba(58,248,252,0.08) 0%, transparent 24%, transparent 74%, rgba(120,143,228,0.11) 100%)',
          mixBlendMode: 'screen',
        }}
      />
      {/* L33 multiply cyan-teal (-177.5°, sat=0.70, op=0.35) + L36 soft-light cool teal (-123.2°) */}
      {isCC2 && (
        <>
          <AbsoluteFill style={{background: 'rgba(18,168,185,0.16)', mixBlendMode: 'multiply'}} />
          <AbsoluteFill style={{background: 'rgba(65,155,215,0.18)', mixBlendMode: 'soft-light'}} />
        </>
      )}
    </AbsoluteFill>
  );
};

// Poori Stretch-Segment + Wipe2 + GaussianBlur directional light-streak / transition (L5-L7, L31-L34)
// mode='transition': sweeps a luminous stretched feathered wipe across the cut; mode='bloom': feathered edge glow
const PooriWipe: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const p = f / Math.max(1, n - 1);
  const mode = e.mode ?? 'transition';
  const col = parseToken(e.color ?? '#3af8fc').col;
  const ang = e.angle ?? 0;
  const intensity = e.intensity ?? 1.0;

  if (mode === 'bloom') {
    const env = interpolate(p, [0, 0.15, 0.85, 1], [0, 1, 1, 0], clamp) * (e.opacity ?? 0.55) * intensity;
    return (
      <AbsoluteFill
        style={{
          opacity: env, mixBlendMode: 'screen', pointerEvents: 'none',
          background: `linear-gradient(${90 + ang}deg, transparent 52%, ${col}66 84%, ${col}cc 100%)`,
          filter: 'blur(18px)',
        }}
      />
    );
  }

  // Animated stretchsegment(900) + wipe2(start: 0->1, end: 0->1, feather=100) + gaussianblur(0.19) in linear-dodge
  const sweep = EASE_SNAP_OUT(p);
  const env = Math.sin(p * Math.PI) * intensity;
  const bandX = lerp(-20, 120, sweep);
  return (
    <AbsoluteFill style={{pointerEvents: 'none', mixBlendMode: 'screen', opacity: env * (e.opacity ?? 0.92)}}>
      <AbsoluteFill
        style={{
          background: `linear-gradient(${90 + ang}deg, transparent ${Math.max(0, bandX - 38)}%, ${col}88 ${Math.max(0, bandX - 14)}%, rgba(255,255,255,0.96) ${bandX}%, ${col}88 ${Math.min(100, bandX + 14)}%, transparent ${Math.min(100, bandX + 38)}%)`,
          filter: 'blur(22px)',
        }}
      />
    </AbsoluteFill>
  );
};

// Poori Cyclic Exposure Flicker (L9/L38: -0.13 <-> +0.14 EV, period 0.06696; L12/L24: +0.14 <-> -0.18 EV, period 0.05004)
const PooriFlicker: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const tn = f / Math.max(1, n);
  const heavy = e.mode === 'beat';
  const k = cyclicEase(tn, heavy ? 0.050037216 : 0.06696429, heavy ? 0.0 : 1.0);
  const evVal = lerp(heavy ? 0.14 : -0.13, heavy ? -0.18 : 0.14, k) * (e.intensity ?? 1.0);
  if (Math.abs(evVal) < 0.005) return null;
  const isPos = evVal > 0;
  return (
    <AbsoluteFill
      style={{
        pointerEvents: 'none',
        background: isPos ? '#ffffff' : '#000000',
        mixBlendMode: isPos ? 'screen' : 'multiply',
        opacity: Math.min(0.32, Math.abs(evVal) * 0.95),
      }}
    />
  );
};

// vipfx Ready-Made Optical Transition Overlay (`kind='vipfx_trans'`, pack='bluegreen'|'purplegold', n=1..23)
// All 44 pack clips are optical prism/light-leak sweeps on pure #000000 black -> screen blend centered on the cut!
const VipfxTrans: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const pack = e.pack ?? 'purplegold';
  const num = String(e.n ?? 1).padStart(2, '0');
  const src = e.src ?? `xs/vipfx/trans/${pack}/${num}.mp4`;
  const fadeF = Math.min(3, Math.floor(n / 4));
  const env = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) : 1;
  const op = env * (e.opacity ?? 0.96);
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: op, pointerEvents: 'none'}}>
      <OffthreadVideo
        src={staticFile(src)}
        startFrom={Math.round((e.from_ ?? 0) * d.fps)}
        muted
        style={{width: W, height: H, objectFit: 'cover'}}
      />
    </AbsoluteFill>
  );
};

// vipfx Color Correction Real-Time Lift Stack (`kind='vipfx_cc'`, mode='cc1'|'cc1_aura'|'cc2'|'cc2_dark')
const VipfxCC: React.FC<{e: Ev; d: FData}> = ({e}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  const isBurst = mode === 'cc1_aura' || mode === 'cc2_dark';
  const fadeF = isBurst ? Math.min(4, Math.floor(n / 4)) : 0;
  const env = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) * strength : strength;

  if (mode === 'cc1_aura') {
    // CC+SHAKE #1 L20-L25: warm screen colorhot + Orton soft-light contrast + overlay top-down lighting + subtle 10Hz flicker
    const fl = 0.5 + 0.5 * Math.sin(f * 2.1);
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 72% 62% at 50% 44%, rgba(255,215,170,0.22) 0%, rgba(255,95,45,0.14) 55%, transparent 100%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.18) 0%, rgba(136,136,136,0.24) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: '#ffffff', mixBlendMode: 'screen', opacity: 0.04 * fl}} />
      </AbsoluteFill>
    );
  }
  if (mode === 'cc2') {
    // CC+SHAKE #2 L3-L9: warm colortemperature(6.30) + soft lighten halation + radial soft-light + violet-purple rays(#8c1ef6)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,232,196,0.12) 0%, rgba(25,35,68,0.16) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 64% 56% at 50% 44%, rgba(255,255,255,0.18) 0%, transparent 72%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 50% at 15% 22%, rgba(140,30,246,0.14) 0%, transparent 68%)', mixBlendMode: 'screen'}} />
      </AbsoluteFill>
    );
  }
  if (mode === 'cc2_dark') {
    // CC+SHAKE #2 L11-L25: moody desaturated vignette + bottom-dark multiply gradient + subtle #ff5566 lightglow
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.48) 0%, transparent 55%)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 60% at 50% 46%, rgba(255,140,150,0.12) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }
  // Default cc1 (CC+SHAKE #1 L3-L13): moody bottom-dark multiply vignette + soft-light vibrance + cool cyan-blue overlay glaze (-118.8°)
  return (
    <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.46) 0%, rgba(0,0,0,0.10) 42%, transparent 72%)', mixBlendMode: 'multiply'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 76% 64% at 50% 44%, rgba(255,255,255,0.12) 0%, rgba(0,0,0,0.28) 100%)', mixBlendMode: 'multiply'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(110,195,245,0.12) 0%, rgba(45,105,180,0.08) 100%)', mixBlendMode: 'overlay'}} />
    </AbsoluteFill>
  );
};

// vipfx Circle Effect (`Texts` L8: 23-ray sunburst ring rotating 5.49°->108.66° via cubicBezier(0.42,0,0.58,1), Deep Glow + Edge Glow)
const VipfxCircle: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const p = clamp01(f / Math.max(1, n - 1));
  const rotDeg = lerp(5.49, 108.66, EASE_VIPFX_CIRCLE(p));
  const op = interpolate(p, [0, 0.08, 0.82, 1], [0, 1, 1, 0], clamp) * (e.opacity ?? 0.95);
  const s = e.size ?? 380;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? H * 0.45];
  const col = parseToken(e.color ?? '#ff7200').col;
  const rays = 23;
  const rOut = 92;
  const rIn = 80;
  const wedges = Array.from({length: rays}, (_, i) => {
    const a0 = (i / rays) * Math.PI * 2;
    const a1 = ((i + 0.5) / rays) * Math.PI * 2;
    const x1 = 100 + rOut * Math.cos(a0), y1 = 100 + rOut * Math.sin(a0);
    const x2 = 100 + rOut * Math.cos(a1), y2 = 100 + rOut * Math.sin(a1);
    const x3 = 100 + rIn * Math.cos(a1), y3 = 100 + rIn * Math.sin(a1);
    const x4 = 100 + rIn * Math.cos(a0), y4 = 100 + rIn * Math.sin(a0);
    return `M ${x1.toFixed(1)} ${y1.toFixed(1)} A ${rOut} ${rOut} 0 0 1 ${x2.toFixed(1)} ${y2.toFixed(1)} L ${x3.toFixed(1)} ${y3.toFixed(1)} A ${rIn} ${rIn} 0 0 0 ${x4.toFixed(1)} ${y4.toFixed(1)} Z`;
  });
  return (
    <svg
      width={s} height={s} viewBox="0 0 200 200"
      style={{
        position: 'absolute', left: pt[0] - s / 2, top: pt[1] - s / 2, opacity: op, pointerEvents: 'none', overflow: 'visible',
        transform: `rotate(${rotDeg.toFixed(2)}deg)`,
        filter: `drop-shadow(0 0 8px ${col}) drop-shadow(0 0 22px ${col}cc) drop-shadow(0 0 42px ${col}88)`,
      }}>
      {wedges.map((dPath, idx) => (
        <path key={idx} d={dPath} fill={col} stroke="rgba(255,255,255,0.45)" strokeWidth={0.8} />
      ))}
    </svg>
  );
};

// Speed Edits CC Real-Time Overlay Stack (`kind='se_cc'`, mode='cc1'|'cc2'|'cc3', decoded from footage/packs/speededits/cc.xml):
//   L1 gradientoverlay2(#fff/#00b9ff -> #000, a=0.25)
//   L3 Circle 1 radial center +0.50 EV spotlight + natural vignette
//   L4-L5 dual linear-dodge feathered edge bloom
//   L6 CC1 ONLY: Rectangle 5 pure black #000000 with flicker2(freq=4.37 Hz, mag=0.75) -> exact Limes black flashing!
const SeCC: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const absT = (e.f0 + f) / d.fps;
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  const isCC1 = mode === 'cc1';
  const isCC2 = mode === 'cc2';
  const isCC3 = mode === 'cc3';
  const flickerScale = e.flicker ?? (isCC1 ? 1.0 : 0.0);
  const blackPeak = (e.opacity ?? 0.28) * flickerScale;
  const blackAlpha = blackPeak > 0.005
    ? evalSeFlicker(absT, e.freq ?? 4.37, e.mag ?? 0.75, 0) * (blackPeak / 0.75)
    : 0;

  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* L1 gradientoverlay2 (#fff or #00b9ff -> #000, alpha=0.25) */}
      <AbsoluteFill
        style={{
          opacity: strength,
          background: isCC2
            ? 'linear-gradient(180deg, rgba(0,185,255,0.16) 0%, rgba(0,185,255,0.04) 48%, rgba(0,0,0,0.24) 100%)'
            : 'linear-gradient(180deg, rgba(255,255,255,0.12) 0%, transparent 45%, rgba(0,0,0,0.22) 100%)',
          mixBlendMode: 'overlay',
        }}
      />
      {/* L3 Circle 1 center .circle (+0.50 EV radial spotlight + subtle edge vignette) */}
      <AbsoluteFill
        style={{
          opacity: strength,
          background: 'radial-gradient(ellipse 54% 46% at 50% 46%, rgba(255,255,255,0.20) 0%, rgba(255,255,255,0.05) 55%, rgba(0,0,0,0.14) 100%)',
          mixBlendMode: 'soft-light',
        }}
      />
      {/* L4-L5 Rectangle 3 & 4 linear-dodge feathered edge highlight bloom */}
      <AbsoluteFill
        style={{
          opacity: strength * (isCC1 ? 0.72 : 1.0),
          background: isCC2
            ? 'linear-gradient(90deg, rgba(58,248,252,0.10) 0%, transparent 26%, transparent 72%, rgba(120,143,228,0.13) 100%)'
            : 'linear-gradient(90deg, rgba(215,248,255,0.07) 0%, transparent 26%, transparent 74%, rgba(185,205,255,0.09) 100%)',
          mixBlendMode: 'screen',
        }}
      />
      {/* L6 CC3 moody desaturated glaze */}
      {isCC3 && (
        <AbsoluteFill style={{opacity: strength, backdropFilter: 'saturate(0.72) contrast(1.04)'}} />
      )}
      {/* L6 CC1 Black Flashing (Rectangle 5 #000000 + flicker2 freq=4.37 Hz, mag=0.75) */}
      {blackAlpha > 0.005 && (
        <AbsoluteFill style={{background: '#000000', opacity: Math.min(0.62, blackAlpha)}} />
      )}
    </AbsoluteFill>
  );
};


// B-roll photo (`kind='photo'`): full-frame still, pop-in (scale 1.14 -> 1.0, blur out) then slow Ken Burns push; hard cut out
const Photo: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const t = f / d.fps;
  const pin = EASE_SNAP_OUT(clamp01(t / 0.2));
  const sc = lerp(1.14, 1.0, pin) * (1 + 0.05 * t / Math.max(0.5, (e.f1 - e.f0) / d.fps));
  const bl = (1 - pin) * 10;
  const pos = e.objPos ?? '50% 30%';
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={staticFile(e.src!)} style={{width: W, height: H, objectFit: 'cover', objectPosition: pos, transform: `scale(${sc.toFixed(4)})`,
        filter: `contrast(1.06) saturate(1.05)${bl > 0.3 ? ` blur(${bl.toFixed(1)}px)` : ''}`}} />
    </AbsoluteFill>
  );
};


// Letterbox (`kind='letterbox'`): solid black bars top + bottom (e.size px each); hook text sits on the top bar
const Letterbox: React.FC<{e: Ev}> = ({e}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: e.size ?? 420, background: '#000'}} />
    <div style={{position: 'absolute', left: 0, bottom: 0, width: W, height: e.size ?? 420, background: '#000'}} />
  </AbsoluteFill>
);

// White-bar text hook (`kind='barhook'`): the video opens with two white bars (top/bottom of the visible frame) and the
// hook on the top bar in Sports Sans (falls back to Montserrat Black until the font file is added), keywords in colour.
// After `hold` s the bars slide out (top up, bottom down) while fading; the hook text stays for the whole event and
// turns from dark-on-white to white-with-shadow. Text markup: lines split by '|', keywords as {color:WORDS}.
const BAR_KW: Record<string, string> = {red: '#e8170e', blue: '#1167ff', green: '#11a90e', orange: '#ff7a00', purple: '#8a2be2'};
const parseHookLine = (s: string) => {
  const out: {t: string; c?: string}[] = []; const re = /\{(\w+|#[0-9a-fA-F]{6}):([^}]*)\}/g; let i = 0; let m;
  while ((m = re.exec(s))) { if (m.index > i) out.push({t: s.slice(i, m.index)}); out.push({t: m[2], c: BAR_KW[m[1]] ?? m[1]}); i = m.index + m[0].length; }
  if (i < s.length) out.push({t: s.slice(i)});
  return out;
};
const BarHook: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const top = e.y ?? 240, bot = e.minY ?? 1680, bh = e.size ?? 250;
  const hold = e.from_ ?? 2.2, slide = e.flicker ?? 0.9;
  const p = smoothstep((t - hold) / slide);                 // 0 = bars in, 1 = bars gone
  const inP = smoothstep(t / 0.35);                          // text pop-in
  const lines = (e.text ?? '').split('|');
  const fs = e.width ?? 76;
  const stay = !!e.echo;                                     // echo=true: text stays after the bars leave (white + shadow)
  const base = stay && p >= 0.5 ? '#ffffff' : '#111111';
  const shadow = stay && p > 0 ? `0 4px 14px rgba(0,0,0,${0.85 * p}), 0 0 3px rgba(0,0,0,${0.9 * p})` : 'none';
  const ty = stay ? 0 : -p * bh, tOp = stay ? inP : inP * (1 - p);   // default: text rides the top bar and fades with it
  if (!stay && p >= 1) return null;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: 0, top: top - p * bh, width: W, height: bh, background: '#fff', opacity: 1 - p}} />
      {e.mode !== 'top' && <div style={{position: 'absolute', left: 0, top: bot - bh + p * bh, width: W, height: bh, background: '#fff', opacity: 1 - p}} />}
      <div style={{position: 'absolute', left: 0, width: W, top: top + bh / 2 + ty, transform: `translateY(-50%) scale(${0.88 + 0.12 * inP})`,
        opacity: tOp, textAlign: 'center', fontFamily: "'SportsSans', 'Montserrat', sans-serif", fontWeight: 900,
        fontStyle: e.italic ? 'italic' : 'normal', fontSize: fs, lineHeight: 1.08, letterSpacing: 0.5, textShadow: shadow}}>
        {lines.map((ln, i) => (
          <div key={i}>{parseHookLine(ln).map((s, j) => <span key={j} style={{color: s.c ?? base, transition: 'none'}}>{s.t}</span>)}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// Persistent boxed hook on the split seam (`kind='seamhook'`): white box, black heavy text, the WHOLE video.
// y = seam centre; text lines split by '|', keywords as {color:WORDS}. Pops in on frame 0, then holds.
const SeamHook: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const pop = t < 0.3 ? 0.7 + 0.3 * smoothstep(t / 0.3) + 0.06 * Math.sin(Math.PI * Math.min(1, t / 0.3)) : 1;
  const lines = (e.text ?? '').split('|'); const fs = e.size ?? 58; const pad = e.pad ?? 22;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? 816, display: 'flex', justifyContent: 'center', transform: `translateY(-50%) scale(${pop.toFixed(4)})`}}>
        <div style={{background: e.bg ?? '#ffffff', color: e.fg ?? '#000000', padding: `${pad * 0.55}px ${pad * 1.3}px`, borderRadius: 18,
          maxWidth: e.width ?? 960, textAlign: 'center', fontFamily: "'SportsSans', 'Montserrat', sans-serif", fontWeight: 900,
          fontSize: fs, lineHeight: 1.08, letterSpacing: 0.3, boxShadow: '0 6px 20px rgba(0,0,0,0.55)'}}>
          {lines.map((ln, i) => <div key={i}>{parseHookLine(ln).map((s, j) => <span key={j} style={{color: s.c ?? (e.fg ?? '#000')}}>{s.t}</span>)}</div>)}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// r3 PNG text (`kind='r3text'`, asterisk callouts in S21/S23 etc.): pre-rendered by build_xsf, pops in, centred on y
const R3Text: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const n = (e.f1 - e.f0) / d.fps;
  const sc = t < 0.14 ? 0.6 + 0.4 * smoothstep(t / 0.14) * 1.06 : 1.0;
  const op = Math.min(1, t / 0.05) * (1 - smoothstep((t - (n - 0.1)) / 0.1));
  const ph = e.ph ?? 400;
  if (!e.png) return null;
  if (e.tw && e.tw.length) {   // typewriter: hard per-character reveal, no pop scale
    const k = Math.min(e.tw.length - 1, Math.floor(t / (e.tcps ?? 0.045)));
    const cut = (1 - e.tw[k]) * 100;
    const op2 = 1 - smoothstep((t - (n - 0.1)) / 0.1);
    return <Img src={staticFile(e.png)} style={{position: 'absolute', left: 0, width: W, height: ph, top: (e.y ?? 1248) - ph / 2,
      clipPath: `inset(0 ${cut.toFixed(2)}% 0 0)`, opacity: op2}} />;
  }
  return <Img src={staticFile(e.png)} style={{position: 'absolute', left: 0, width: W, height: ph, top: (e.y ?? 1248) - ph / 2,
    transform: `scale(${sc.toFixed(4)})`, opacity: op}} />;
};

// Standalone Speed Edits Black Flashing effect (`kind='blackflash'`, cc.xml CC1 Rectangle 5 flicker2)
const BlackFlash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const absT = (e.f0 + f) / d.fps;
  const freq = e.freq ?? 4.37;
  const mag = e.mag ?? 0.75;
  const peak = e.opacity ?? 0.28;
  const a = evalSeFlicker(absT, freq, mag, e.f0 * 0.01) * (peak / Math.max(0.1, mag)) * (e.intensity ?? 1.0);
  if (a < 0.005) return null;
  return <AbsoluteFill style={{background: '#000000', opacity: Math.min(0.65, a), pointerEvents: 'none'}} />;
};

// deagzzz "Limes" full-frame colour wash (red '???' / green '*BOUGHT IT*'): strong tint held ~30% then eased out
const Wash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = Math.max(1, e.f1 - e.f0); const p = f / n;
  const col = parseToken(e.color ?? '#ff1f14').col;
  const a = (e.intensity ?? 1) * (p < 0.28 ? 1 : Math.pow(1 - (p - 0.28) / 0.72, 1.6));
  return (
    <>
      <AbsoluteFill style={{background: col, mixBlendMode: 'color', opacity: 0.9 * a}} />
      <AbsoluteFill style={{background: col, opacity: 0.42 * a}} />
    </>
  );
};

// Anime speed lines (deagzzz 'HEY!' red hit): white radial streaks from the frame edge, re-drawn every 2 frames
const SpeedLines: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = Math.max(1, e.f1 - e.f0);
  const a = (e.intensity ?? 1) * Math.min(1, (n - f) / Math.max(1, n * 0.35));
  const seed = Math.floor(f / 2) * 7919 + e.f0;
  const rnd = (i: number) => { const x = Math.sin(seed * 12.9898 + i * 78.233) * 43758.5453; return x - Math.floor(x); };
  const lines = Array.from({length: 46}, (_, i) => {
    const ang = rnd(i) * Math.PI * 2; const r0 = 560 + rnd(i + 99) * 380; const r1 = 1500;
    const cx = W / 2, cy = 960; const w = 2 + rnd(i + 7) * 7;
    return {x0: cx + Math.cos(ang) * r0, y0: cy + Math.sin(ang) * r0 * 1.6, x1: cx + Math.cos(ang) * r1, y1: cy + Math.sin(ang) * r1 * 1.6, w};
  });
  return (
    <AbsoluteFill style={{opacity: a}}>
      <svg width={W} height={1920} style={{position: 'absolute'}}>
        {lines.map((l, i) => <line key={i} x1={l.x0} y1={l.y0} x2={l.x1} y2={l.y1} stroke="#ffffff" strokeWidth={l.w} strokeLinecap="round" opacity={0.85} />)}
      </svg>
    </AbsoluteFill>
  );
};

// deagzzz outro: background blurs, dims and desaturates under the closing '*TEXT*' card (with CC1 black flicker), then fades to pure black
// deagzzz ending (neon10 SPEC 1.1): warm sepia-bronze high-contrast CC + highlight bloom + heavy vignette + 1-frame flash + fade to black
const DeagEndCC: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = Math.max(1, e.f1 - e.f0); const t = f / d.fps; const dur = n / d.fps;
  if (e.mode === 'meme') {
    const fade = interpolate(t, [dur - 0.18, Math.max(0.1, dur - 0.02)], [0, 0.35], clamp);
    return (
      <>
        <AbsoluteFill style={{backdropFilter: 'contrast(1.12) saturate(0.95) brightness(0.98)'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 44%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.42) 78%, rgba(0,0,0,0.72) 100%)'}} />
        {f === 0 && <AbsoluteFill style={{background: '#FFFFFF', opacity: 0.85}} />}
        <AbsoluteFill style={{background: '#000', opacity: fade}} />
      </>
    );
  }
  const fade = interpolate(t, [dur - 0.38, Math.max(0.1, dur - 0.04)], [0, 1], clamp);
  return (
    <>
      <AbsoluteFill style={{backdropFilter: 'saturate(0.62) sepia(0.30) contrast(1.18) brightness(1.02)'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 38%, rgba(10,6,3,0.36) 74%, rgba(0,0,0,0.68) 100%)'}} />
      {f === 0 && <AbsoluteFill style={{background: '#FEFEF3'}} />}
      <AbsoluteFill style={{background: '#000', opacity: fade}} />
    </>
  );
};
// ending emoji + vipfx *PUNCHLINE* (neon10 SPEC 1.2 + Rule 6/8): resolves out of vertical blur at +0.15 s, rides exact CamFX shake/zoom, fades with frame
const DeagEndText: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = Math.max(1, e.f1 - e.f0); const t = f / d.fps; const dur = n / d.fps;
  const isMeme = e.mode === 'meme';
  if (!isMeme && t < 0.14) return null;
  const k = isMeme ? interpolate(t, [0, 0.08], [0, 1], clamp) : interpolate(t, [0.14, 0.25], [0, 1], clamp);
  const fade = isMeme ? 1 : 1 - interpolate(t, [dur - 0.38, Math.max(0.1, dur - 0.04)], [0, 1], clamp);
  const m = evalDeagEndMotion(t);
  const z = m.z / 1.05;
  const col = e.color ?? '#EE0006';
  const rawPreset = e.preset;
  const useDeagzzz = isDeagzzzPreset(rawPreset);
  const preset: TextPresetId = (useDeagzzz ? 'vipfx_text_scale' : (rawPreset ?? 'vipfx_text_scale')) as TextPresetId;
  const st0: XSStyle = {...resolveFont(e.font, XS_DEFAULT), size: e.size ?? 68, shine: e.shine ?? 0.95};
  const words = (e.text ?? '').split(' ').map((w) => ({t: w, c: col, o: 1}));
  const echoT = isMeme ? t : t - 0.14;
  const echoDur = 0.48;
  const showEcho = Boolean(e.echo) && Boolean(e.src) && echoT >= 0 && echoT < echoDur;
  const echoP = clamp01(echoT / echoDur);
  const echoSc = 1.0 + 1.9 * (1 - Math.pow(1 - echoP, 2.2));
  const echoOp = 0.55 * Math.pow(1 - echoP, 1.6);
  const vbId = !isMeme && k < 0.98 ? `deagend-tb-${f}` : undefined;
  const eSz = e.emojiSize ?? 178;
  const eHalf = eSz / 2;
  const emojiPop = isMeme ? popScale(t, 1.32) : 1;
  const textTop = e.emojiSize ? (e.y ?? 952) + eHalf + 74 : (e.y ?? 952) + 178;
  return (
    <AbsoluteFill style={{opacity: fade * k, filter: vbId ? `url(#${vbId})` : undefined,
      transform: `translate(${m.dx.toFixed(1)}px, ${m.dy.toFixed(1)}px) rotate(${m.rot.toFixed(3)}deg) scale(${z.toFixed(4)})`}}>
      {vbId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={vbId} x="-5%" y="-25%" width="110%" height="150%">
              <feGaussianBlur stdDeviation={`0 ${((1 - k) * 26).toFixed(1)}`} />
            </filter>
          </defs>
        </svg>
      )}
      {showEcho && <Img src={staticFile(e.src!)} style={{position: 'absolute', left: W / 2 - eHalf, top: (e.y ?? 952) - eHalf, width: eSz, height: eSz,
        opacity: echoOp, transform: `scale(${echoSc.toFixed(4)})`, filter: 'drop-shadow(0 0 24px rgba(255,220,120,0.55))'}} />}
      {e.src && <Img src={staticFile(e.src)} style={{position: 'absolute', left: W / 2 - eHalf, top: (e.y ?? 952) - eHalf, width: eSz, height: eSz,
        transform: emojiPop !== 1 ? `scale(${emojiPop.toFixed(4)})` : undefined,
        filter: 'drop-shadow(0 8px 22px rgba(0,0,0,0.75)) drop-shadow(0 0 22px rgba(255,220,120,0.45))'}} />}
      <div style={{position: 'absolute', left: 0, width: W, top: textTop, transform: 'translateY(-50%)'}}>
        {e.png ? <Img src={staticFile(e.png)} style={{display: 'block', width: W, height: e.ph ?? 400}} /> : useDeagzzz ? (
          <DeagzzzText
            style={rawPreset}
            text={e.text ?? ''}
            durationInSeconds={dur}
            width={W}
            scale={e.size ? e.size / (DEAGZZZ_STYLES[rawPreset].font.size || 80) : W / (DEAGZZZ_STYLES[rawPreset].reference_width || 1440)}
            maxWidthPx={940}
            noEntry={isMeme}
          />
        ) : (
          <XSLine t={t} dur={dur} st={st0} gs={words} seed={e.f0 + 11} italic={Boolean(e.italic)} preset={preset} />
        )}
      </div>
    </AbsoluteFill>
  );
};

// Meme text glitch swap (e.g. "COME IN MY BUBBLE" glitches into shaking crimson red "CUM" + "IN MY BUBBLE"): 100% DeagzzzText
const TextSwap: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const swapAt = e.swapAt ?? 0.28;
  const swapped = t >= swapAt;
  const st = t - swapAt;
  const beforePr = (e.beforePreset ?? 'deagzzz_white_yellow_accent') as DeagzzzStyleId;
  const afterPr = (e.afterPreset ?? 'deagzzz_aura_crimson_bevel') as DeagzzzStyleId;
  const tailPr = (e.preset ?? 'deagzzz_yellow_shine') as DeagzzzStyleId;
  const sz = e.size ?? 74;
  const posY = e.y ?? d.capY;
  // Glitch jitter right around swapAt + decaying violent shake after swap
  const inGlitch = Math.abs(st) < 0.08;
  const shakeEnv = swapped ? Math.pow(Math.max(0, 1 - st / 0.45), 1.6) * (typeof e.shake === 'number' ? e.shake : 1.0) : 0;
  const jx = inGlitch ? (f % 2 === 0 ? 18 : -18) : shakeEnv * 16 * Math.sin(st * 2 * Math.PI * 26 + e.f0);
  const jy = inGlitch ? (f % 3 === 0 ? -8 : 8) : shakeEnv * 11 * Math.cos(st * 2 * Math.PI * 31 + e.f0);
  const rot = swapped ? shakeEnv * 3.2 * Math.sin(st * 2 * Math.PI * 21) : 0;
  const slamSc = swapped ? (st < 0.14 ? lerp(1.36, 1.06, 1 - Math.pow(1 - st / 0.14, 3)) : lerp(1.06, 1.0, clamp01((st - 0.14) / 0.14))) : 1.0;
  const rgbSplit = inGlitch ? 10 : (swapped && st < 0.16 ? 7 * (1 - st / 0.16) : 0);
  const specB = DEAGZZZ_STYLES[beforePr];
  const specA = DEAGZZZ_STYLES[afterPr];
  const specT = DEAGZZZ_STYLES[tailPr];
  const scB = sz / (specB.font.size || 80);
  const scA = (sz * 1.32) / (specA.font.size || 80);
  const scT = (sz * 0.92) / (specT.font.size || 80);
  if (!swapped) {
    return (
      <div style={{position: 'absolute', left: 0, width: W, top: posY, transform: `translate(${jx.toFixed(1)}px, ${jy.toFixed(1)}px)`}}>
        <DeagzzzText style={beforePr} text={e.before ?? ''} durationInSeconds={dur} width={W} scale={scB} maxWidthPx={940} noEntry />
      </div>
    );
  }
  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: posY - (e.afterTail ? sz * 0.36 : 0),
        display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 4,
        transform: `translate(${jx.toFixed(1)}px, ${jy.toFixed(1)}px) rotate(${rot.toFixed(2)}deg) scale(${slamSc.toFixed(4)})`,
        transformOrigin: '50% 50%',
      }}>
      <div style={{position: 'relative', width: W}}>
        {rgbSplit > 0.5 && (
          <>
            <div style={{position: 'absolute', left: -rgbSplit, top: 0, width: W, opacity: 0.55, filter: 'hue-rotate(170deg)'}}>
              <DeagzzzText style={afterPr} text={e.after ?? ''} durationInSeconds={dur} width={W} scale={scA} maxWidthPx={940} noEntry />
            </div>
            <div style={{position: 'absolute', left: rgbSplit, top: 0, width: W, opacity: 0.55, filter: 'hue-rotate(-40deg)'}}>
              <DeagzzzText style={afterPr} text={e.after ?? ''} durationInSeconds={dur} width={W} scale={scA} maxWidthPx={940} noEntry />
            </div>
          </>
        )}
        <DeagzzzText style={afterPr} text={e.after ?? ''} durationInSeconds={dur} width={W} scale={scA} maxWidthPx={940} noEntry />
      </div>
      {e.afterTail && (
        <div style={{width: W}}>
          <DeagzzzText style={tailPr} text={e.afterTail} durationInSeconds={dur} width={W} scale={scT} maxWidthPx={940} noEntry />
        </div>
      )}
    </div>
  );
};

const Outro: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = Math.max(1, e.f1 - e.f0); const p = f / n;
  const absT = (e.f0 + f) / d.fps;
  const k = Math.min(1, p / 0.18);
  const blk = p > 0.80 ? (p - 0.80) / 0.20 : 0;
  const flk = (e.flicker ?? 1.0) > 0 && p < 0.84
    ? evalSeFlicker(absT, e.freq ?? 4.37, e.mag ?? 0.75, 0) * ((e.opacity ?? 0.24) / 0.75) * (e.flicker ?? 1.0) * (1 - blk)
    : 0;
  if (e.mode === 'fade') return <AbsoluteFill style={{background: '#000', opacity: blk}} />;  // plain fade to black (CC comes from se_cc)
  return (
    <>
      <AbsoluteFill style={{backdropFilter: e.mode === 'cc3'
        // Speed Edits CC 3 ending (deagzzz closers): moody desaturated (satvib -0.33) + soft haze, light defocus, slight dim
        ? `blur(${(3 * k).toFixed(1)}px) saturate(${(1 - 0.45 * k).toFixed(2)}) brightness(${(1 - 0.12 * k).toFixed(2)}) contrast(${(1 + 0.06 * k).toFixed(2)})`
        : `blur(${(10 * k).toFixed(1)}px) saturate(${(1 - 0.35 * k).toFixed(2)}) brightness(${(1 - 0.16 * k).toFixed(2)})`}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.52) 100%)', opacity: k}} />
      {flk > 0.005 && <AbsoluteFill style={{background: '#000', opacity: Math.min(0.45, flk)}} />}
      <AbsoluteFill style={{background: '#000', opacity: blk}} />
    </>
  );
};

// ===== Unique-moment kit (Neon 19, from deagzzz refs; see analysis/neon19/UNIQUE_MOMENTS.md) =====
// objglow: the key object itself turns a colour (ref_bird ball goes neon green on each clean touch, red on a miss).
// keys = tracked source px, rx = object radius (src px), hits = [[t_rel, colour], ...], hold = seconds per hit.
const ObjGlow: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? H / 2];
  const x = pt[0], y = pt[1], r = e.rx ?? 60, hold = e.hold ?? 0.28;
  const hits = (e.hits ?? [[0, e.color ?? '#24FF18']]) as [number, string?][];
  let a = 0; let col = e.color ?? '#24FF18';
  for (const [ht, hc] of hits) {
    if (t >= ht && t < ht + hold + 0.18) { const k = t < ht + hold ? 1 : 1 - (t - ht - hold) / 0.18; if (k > a) { a = k; col = hc ?? col; } }
  }
  if (a <= 0.001) return null;
  const pulse = 1 + 0.08 * Math.sin(t * 30);
  return (
    <>
      <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', background: `radial-gradient(circle, ${col} 0%, ${col} 60%, transparent 78%)`, mixBlendMode: 'color', opacity: 0.9 * a}} />
      <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', mixBlendMode: 'screen', opacity: 0.32 * a,
        background: `radial-gradient(circle, ${col} 0%, ${col}99 45%, transparent 70%)`}} />
      <div style={{position: 'absolute', left: x - 2.3 * r * pulse, top: y - 2.3 * r * pulse, width: 4.6 * r * pulse, height: 4.6 * r * pulse, borderRadius: '50%',
        mixBlendMode: 'screen', opacity: 0.55 * a, filter: 'blur(10px)', background: `radial-gradient(circle, ${col}cc 0%, ${col}55 32%, transparent 62%)`}} />
    </>
  );
};

// count: numbers / tallies pop one by one next to the action, each a new colour (ref_mrbeast juggle 1-2-3-4, then red *FAILED*).
// items = [[t_rel, text, preset?], ...]; position = keys (follows a person) or x/y; each pops with the 40->150->90->100% bounce.
const COUNT_PRESETS = ['deagzzz_money_lime', 'deagzzz_pink_italic', 'deagzzz_cyan_italic', 'deagzzz_yellow_shine'];
const Count: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const items = (e.items ?? []) as [number, string, string?][];
  let i = -1; items.forEach((it, j) => { if (t >= it[0]) i = j; });
  if (i < 0) return null;
  const [t0, txt, pr] = items[i]; const lt = t - t0;
  const presets = e.presets ?? COUNT_PRESETS;
  const preset = (pr ?? presets[i % presets.length]) as string;
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : [e.x ?? W / 2, e.y ?? H / 2];
  const sc = popScale(lt, 1.5); const op = interpolate(lt, [0, 0.04], [0, 1], clamp);
  if (!isDeagzzzPreset(preset)) return null;
  const spec = DEAGZZZ_STYLES[preset]; const baseSc = (e.size ?? 96) / (spec.font.size || 80);
  return (
    <div style={{position: 'absolute', left: pt[0] - W / 2, width: W, top: pt[1] - (e.size ?? 96) * 0.6, opacity: op,
      transform: `scale(${sc.toFixed(4)})`, transformOrigin: `${W / 2}px ${(e.size ?? 96) * 0.6}px`}}>
      <DeagzzzText style={preset} text={String(txt)} durationInSeconds={9} width={W} scale={baseSc} noEntry maxWidthPx={900} />
    </div>
  );
};

// snapshot: "picture effect" - cut to a still photo of the moment (white fade in, slow push), glowing rings pop on the
// people that matter (red / green), then a warm burn + white flash back to the video (ref_leaked high-school photo 7.0-8.5 s).
// src = image in public/ (build can make it from a source frame with snap_t); rings = [[x, y, r, colour, t_pop], ...] in output px.
const Snapshot: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const dur = Math.max(0.3, (e.f1 - e.f0) / d.fps);
  const white = interpolate(t, [0, 0.16], [1, 0], clamp) + interpolate(t, [dur - 0.12, dur], [0, 1], clamp);
  const burn = interpolate(t, [dur - 0.34, dur - 0.1], [0, 0.85], clamp);
  const sc = 1.0 + 0.045 * (t / dur);
  const tilt = e.rot ?? 0;
  const rings = (e.rings ?? []) as [number, number, number, string, number?][];
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={staticFile(e.src!)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, objectFit: 'cover', objectPosition: e.objPos ?? '50% 50%',
        transform: `scale(${sc.toFixed(4)}) rotate(${tilt}deg)`, filter: 'contrast(1.05) saturate(1.06)'}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {rings.map(([x, y, r, c, tp], k) => {
          const lt = t - (tp ?? 0.18); if (lt < 0) return null;
          const p = interpolate(lt, [0, 0.12, 0.2], [1.45, 0.94, 1], clamp); const o = interpolate(lt, [0, 0.06], [0, 1], clamp);
          return <circle key={k} cx={x} cy={y} r={r * p} fill="none" stroke={c} strokeWidth={9} opacity={o}
            style={{filter: `drop-shadow(0 0 10px ${c}) drop-shadow(0 0 22px ${c})`}} />;
        })}
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 50%, rgba(255,190,60,0.9), rgba(255,90,20,0.85))', mixBlendMode: 'screen', opacity: burn}} />
      <AbsoluteFill style={{background: '#fff', opacity: Math.min(1, white)}} />
    </AbsoluteFill>
  );
};

export const XSF: React.FC<{project: string}> = ({project}) => {
  const ok = useFonts(); const d = FPROJECTS[project];
  if (!ok) return null;
  const layer = (k: string) => d.ev.filter((e) => e.kind === k).map((e, i) => (
    <Sequence key={k + i} from={e.f0} durationInFrames={Math.max(1, e.f1 - e.f0)} layout="none">
      {k === 'flash' ? <Flash e={e} d={d} />
        : k === 'whiteflash' ? <WhiteFlash e={e} d={d} />
        : k === 'spotlight' ? <Spotlight e={e} d={d} />
        : k === 'arrow' ? <Arrow e={e} d={d} />
        : k === 'label' ? <Label e={e} d={d} />
        : k === 'glitch' ? <Glitch e={e} />
        : k === 'circle' ? <Circle e={e} d={d} />
        : k === 'vipfx_circle' ? <VipfxCircle e={e} d={d} />
        : k === 'action' ? <Action e={e} d={d} />
        : k === 'emoji' ? <Emoji e={e} d={d} />
        : k === 'rewind' ? <Rewind />
        : k === 'tag' ? <Tag e={e} d={d} />
        : k === 'punch' ? <Punch />
        : k === 'overlay' ? <Overlay e={e} d={d} />
        : k === 'vipfx_trans' ? <VipfxTrans e={e} d={d} />
        : k === 'lightleak' ? <LightLeak e={e} d={d} />
        : k === 'filmburn' ? <FilmBurn e={e} d={d} />
        : k === 'particles' ? <Particles e={e} d={d} />
        : k === 'flare' ? <Flare e={e} d={d} />
        : k === 'alert' ? <Alert e={e} d={d} />
        : k === 'hearts' ? <Hearts e={e} d={d} />
        : k === 'watermark' ? <Watermark e={e} />
        : k === 'title' ? <Title e={e} d={d} />
        : k === 'fire' ? <Fire e={e} d={d} />
        : k === 'poori_cc' ? <PooriCC e={e} d={d} />
        : k === 'vipfx_cc' ? <VipfxCC e={e} d={d} />
        : k === 'se_cc' ? <SeCC e={e} d={d} />
        : k === 'blackflash' ? <BlackFlash e={e} d={d} />
        : k === 'photo' ? <Photo e={e} d={d} />
        : k === 'objglow' ? <ObjGlow e={e} d={d} />
        : k === 'count' ? <Count e={e} d={d} />
        : k === 'snapshot' ? <Snapshot e={e} d={d} />
        : k === 'letterbox' ? <Letterbox e={e} />
        : k === 'barhook' ? <BarHook e={e} d={d} />
        : k === 'seamhook' ? <SeamHook e={e} d={d} />
        : k === 'r3text' ? <R3Text e={e} d={d} />
        : k === 'poori_wipe' ? <PooriWipe e={e} d={d} />
        : k === 'poori_flicker' ? <PooriFlicker e={e} d={d} />
        : k === 'wash' ? <Wash e={e} d={d} />
        : k === 'speedlines' ? <SpeedLines e={e} d={d} />
        : k === 'outro' ? <Outro e={e} d={d} />
        : k === 'deagend' ? <DeagEndCC e={e} d={d} />
        : k === 'deagend_text' ? <DeagEndText e={e} d={d} />
        : k === 'textswap' ? <TextSwap e={e} d={d} />
        : null}
    </Sequence>
  ));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <CamFX d={d}>
        {d.clips.map((c, i) => <Sequence key={i} from={c.f0} durationInFrames={c.n}>{c.split ? <SplitClipView c={c} d={d} /> : <ClipView c={c} d={d} />}</Sequence>)}
        {layer('spotlight')}
        {layer('circle')}
        {layer('vipfx_circle')}
        {layer('arrow')}
        {layer('objglow')}
      </CamFX>
      {layer('photo')}
      {layer('snapshot')}
      {layer('poori_cc')}
      {layer('vipfx_cc')}
      {layer('se_cc')}
      {layer('blackflash')}
      {layer('poori_flicker')}
      {layer('deagend')}
      <Vignette soft={d.ev.some((e) => e.kind === 'se_cc')} />
      {layer('overlay')}
      {layer('vipfx_trans')}
      {layer('particles')}
      {layer('lightleak')}
      {layer('filmburn')}
      {layer('poori_wipe')}
      {layer('flare')}
      {layer('glitch')}
      {layer('outro')}
      {layer('wash')}
      {layer('speedlines')}
      {layer('flash')}
      {layer('whiteflash')}
      {layer('rewind')}
      {layer('label')}
      {layer('alert')}
      {layer('hearts')}
      {layer('letterbox')}
      <Captions d={d} />
      {layer('emoji')}
      {layer('title')}
      {layer('count')}
      {layer('action')}
      {layer('textswap')}
      {layer('deagend_text')}
      {layer('barhook')}
      {layer('r3text')}
      {layer('seamhook')}
      {layer('tag')}
      {layer('fire')}
      {layer('punch')}
      {layer('watermark')}
      <Audio src={staticFile(d.audio)} />
    </AbsoluteFill>
  );
};
