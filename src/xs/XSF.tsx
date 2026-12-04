// deagzzzshorts-aligned VVER2 renderer: full vertical 9:16 frame with deagzzz typography (vertical S_Gradient,
// 2-tier black shadow + Deep Glow, red+4px white stroke emphasis, Bold Italic actions), pop-bounce / S_Shake / Hue-Shift,
// exponential white & color flashes with blur, smooth B&W+blur entrances, circular spotlight dim, curved sticker arrows,
// tracked person labels, glitch bursts, red circles, emoji, B&W rewind, and fire loop.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, XSStyle, lineFit, measureLineWidth, parseToken, resolveFont} from './textStyle';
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

export const W = 1080, H = 1920;
const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Clip = {
  f0: number; n: number; src: number; file: string | null; s: number; top: number; cx: number[];
  bw: boolean; sw?: number; sh?: number; enter: string | null; float?: boolean; zoom?: number;
};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]};
type Ev = {
  kind: string; f0: number; f1: number; color?: string; text?: string; pts?: number[][]; rx?: number; ry?: number;
  src?: string; size?: number; from_?: number; mode?: string; y?: number; x?: number;
  rot?: number; flip?: boolean; anim?: 'type' | 'pop' | 'fade'; shake?: boolean | number;
  hueShift?: number; italic?: boolean; outline?: boolean; dim?: number; feather?: number;
  glowColor?: string; noCamFx?: boolean; minY?: number;
  font?: string; shine?: number; width?: number; opacity?: number; count?: number; drain?: boolean; boost?: boolean;
  echo?: boolean; intensity?: number;
};
export type FData = {
  name: string; fps: number; frames: number; src: string; audio: string;
  clips: Clip[]; caps: Cap[]; ev: Ev[]; capY: number;
  capStyle?: {italic?: boolean; size?: number; font?: string; shine?: number};
};
export const FPROJECTS: Record<string, FData> = {
  m1: m1 as unknown as FData, m2: m2 as unknown as FData, m3: m3 as unknown as FData, m4: m4 as unknown as FData,
  r1: r1 as unknown as FData, b1: b1 as unknown as FData, b2: b2 as unknown as FData, e1: e1 as unknown as FData,
  c1: c1 as unknown as FData, c2: c2 as unknown as FData, b3: b3 as unknown as FData, b4: b4 as unknown as FData, b5: b5 as unknown as FData,
  m5: m5 as unknown as FData, m2b: m2b as unknown as FData, m6: m6 as unknown as FData, a1: a1 as unknown as FData, a2: a2 as unknown as FData, a3: a3 as unknown as FData,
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

// Camera FX on hits (flash / whiteflash / filmburn / punch / emoji / whipblur / dipblur / brightcut / blockglitch):
// zoom punch-in, damped shake, impact blur, exposure dips/lifts, RGB split, and real horizontal slice displacement glitch (ref_fx f=188-196)
const hitsOf = (d: FData) =>
  d.ev
    .filter((e) => !e.noCamFx && (
      e.kind === 'flash' || e.kind === 'whiteflash' || e.kind === 'filmburn' || e.kind === 'punch'
      || e.kind === 'emoji' || e.kind === 'whipblur' || e.kind === 'dipblur' || e.kind === 'brightcut' || e.kind === 'blockglitch'
    ))
    .map((e) => ({
      f: e.f0,
      dur: Math.max(1, e.f1 - e.f0),
      kind: e.kind,
      isFlash: e.kind === 'flash' || e.kind === 'whiteflash' || e.kind === 'filmburn',
      isWhip: e.kind === 'whipblur',
      isDip: e.kind === 'dipblur',
      isBright: e.kind === 'brightcut',
      isBlockGlitch: e.kind === 'blockglitch',
      intensity: e.intensity ?? 1.0,
      red: (e.color ?? '').toLowerCase().startsWith('#ff1') || (e.color ?? '').toLowerCase().startsWith('#ff2') || (e.color ?? '').toLowerCase() === 'red',
    }));

const CamFX: React.FC<{d: FData; children: React.ReactNode}> = ({d, children}) => {
  const f = useCurrentFrame();
  let z = 1, dx = 0, dy = 0, rgb = 0, blur = 0, bright = 1, glitchStrength = 0, glitchSeed = 0;
  for (const h of hitsOf(d)) {
    const k = f - h.f;
    if (k < 0) continue;
    const t = k / d.fps;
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
      // ref_fx f=113-118 & f=215-220: dark exposure dip + motion blur + slight zoom-in bell across cut
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const bell = Math.sin(p * Math.PI);
      z = Math.max(z, 1 + 0.12 * bell * h.intensity);
      blur = Math.max(blur, 16 * bell * h.intensity);
      bright = Math.min(bright, 1 - 0.45 * bell * h.intensity);
      continue;
    }
    if (h.isBright) {
      // ref_fx f=64-68 & f=280-285: soft luminous white-exposure cut + blur + zoom punch
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const bell = Math.sin(p * Math.PI);
      z = Math.max(z, 1 + 0.14 * bell * h.intensity);
      blur = Math.max(blur, 12 * bell * h.intensity);
      bright = Math.max(bright, 1 + 0.65 * bell * h.intensity);
      continue;
    }
    if (h.isBlockGlitch) {
      // ref_fx f=188-196: real horizontal slice displacement + RGB split + jitter
      if (k >= h.dur) continue;
      const p = k / Math.max(1, h.dur - 1);
      const env = Math.sin(p * Math.PI);
      glitchStrength = Math.max(glitchStrength, env * h.intensity);
      glitchSeed = h.f + k * 19;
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
      // deagzzz flashes hit with heavy initial blur that rapidly clears (~0.25s)
      const peakBlur = (h.isFlash ? 16.0 : 5.0) * h.intensity;
      blur = Math.max(blur, peakBlur * Math.exp(-t / 0.10));
    }
    if (h.red && t < 0.22) rgb = Math.max(rgb, 14 * h.intensity * (1 - t / 0.22));
  }
  const tr = `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px) scale(${z.toFixed(4)})`;
  const fltParts = [
    blur > 0.25 ? `blur(${blur.toFixed(1)}px)` : '',
    Math.abs(bright - 1) > 0.02 ? `brightness(${bright.toFixed(3)})` : '',
  ].filter(Boolean);
  const slices = glitchStrength > 0.08
    ? Array.from({length: 6}, (_, i) => {
        const y0 = ((glitchSeed * (i + 3) * 17) % 82);
        const hPct = 5 + ((glitchSeed + i * 11) % 12);
        const dir = ((glitchSeed + i) % 2 === 0 ? 1 : -1);
        const shift = dir * (22 + ((glitchSeed * (i + 1) * 13) % 58)) * glitchStrength;
        return {y0, y1: Math.max(0, 100 - y0 - hPct), shift};
      })
    : [];
  return (
    <AbsoluteFill style={{transform: tr, filter: fltParts.join(' ') || undefined}}>
      {children}
      {slices.map((s, i) => (
        <AbsoluteFill
          key={'gl' + i}
          style={{
            clipPath: `inset(${s.y0}% 0% ${s.y1}% 0%)`,
            transform: `translateX(${s.shift.toFixed(1)}px)`,
          }}>
          {children}
        </AbsoluteFill>
      ))}
      {rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.52, transform: `translateX(${rgb.toFixed(1)}px)`, filter: 'sepia(1) saturate(9) hue-rotate(-50deg)'}}>{children}</AbsoluteFill>}
      {rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.52, transform: `translateX(${(-rgb).toFixed(1)}px)`, filter: 'sepia(1) saturate(9) hue-rotate(150deg)'}}>{children}</AbsoluteFill>}
    </AbsoluteFill>
  );
};

// Subtle dark vignette around frame edges
const Vignette: React.FC = () => <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 56%, rgba(0,0,0,0.36) 100%)'}} />;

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

  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <AbsoluteFill
        style={{
          filter: (base + fx).trim() || undefined,
          transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(zEnter * zPush * floatScale).toFixed(4)})`,
        }}>
        <OffthreadVideo
          src={staticFile(c.file ?? d.src)}
          startFrom={c.file ? 0 : Math.round(c.src * d.fps)}
          muted
          style={{position: 'absolute', left: W / 2 - cx * c.s, top: c.top, width: (c.sw ?? 1920) * c.s, height: (c.sh ?? 1080) * c.s, maxWidth: 'none'}}
        />
      </AbsoluteFill>
      {whiteSolidA > 0.01 && <AbsoluteFill style={{background: '#ffffff', opacity: whiteSolidA}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#f9e504', mixBlendMode: 'color', opacity: 0.85 * (1 - k)}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#fff3a0', mixBlendMode: 'screen', opacity: 0.35 * (1 - k)}} />}
    </AbsoluteFill>
  );
};

// Speech captions: soft per-word fade-in (~0.10 s), smooth Easy Ease scale-in (93% -> 100%), subtle organic float, clean exit fade-out
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && e.y === undefined && f >= e.f0 && f < e.f1)) return null;
  const baseSt = resolveFont(d.capStyle?.font, XS_DEFAULT);
  const st: XSStyle = {
    ...baseSt,
    size: d.capStyle?.size ?? baseSt.size,
    shine: d.capStyle?.shine ?? baseSt.shine,
  };
  const lineItalic = Boolean(d.capStyle?.italic);
  const t = (f - c.f0) / d.fps;
  const rem = (c.f1 - f) / d.fps;
  const dur = (c.f1 - c.f0) / d.fps;
  // Scale-in: 0.93 -> 1.00 over 0.26s, then very slight gentle push up to 1.03 (no motion at f=0 if caption starts in first 1s)
  const scIn = c.f0 < d.fps ? 1.0 : 0.93 + 0.07 * smoothstep(t / 0.26);
  const scDrift = 1 + Math.min(0.03, 0.02 * t);
  // Soft exit fade + phantom blur dissolve over final 0.12 s (ref_fx f=48-52)
  const exitO = dur > 0.40 ? Math.min(1, rem / 0.12) : 1;
  const exitBlur = exitO < 0.99 ? (1 - exitO) * 3.5 : 0;
  // Subtle BCC+Camera Shake organic float (suppressed in first 1.0 s)
  const fl = f >= d.fps ? floatXYR(t, c.f0, 1.8, 0.22) : {x: 0, y: 0, r: 0};
  const wordFadeFrames = Math.max(2, Math.round(0.10 * d.fps));
  const fit = Math.min(...c.lines.map((x) => lineFit(x.map((w) => w.t), st)));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: d.capY, opacity: exitO,
        filter: exitBlur > 0.15 ? `blur(${exitBlur.toFixed(1)}px)` : undefined,
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(scIn * scDrift).toFixed(4)})`,
        transformOrigin: '50% 45%',
      }}>
      {c.lines.map((l, i) => (
        <XSLine
          key={i} t={t} st={st} seed={c.f0 + i} fitOverride={fit} italic={lineItalic}
          gs={l.map((w) => {
            const wp = f < w.f ? 0 : Math.min(1, (f - w.f + 1) / wordFadeFrames);
            return {t: w.t, c: w.c, o: wp, b: wp > 0 && wp < 1 ? 2.2 * (1 - wp) : 0};
          })}
        />
      ))}
    </div>
  );
};

// Action / emphasis caption: defaults to Bold Italic, supports anim: 'type' (Fade Up Characters) | 'pop' (40->150->90->100%) | 'fade',
// S_Shake impact shake (e.shake), continuous Hue/Saturation color-shift (e.hueShift), red+white outline (e.outline), and face-tracking (e.pts)
const Action: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const rem = (n - f) / d.fps;
  const anim = e.anim ?? 'type';
  const italic = e.italic ?? true;
  const outline = Boolean(e.outline);
  const baseSt = resolveFont(e.font, XS_DEFAULT);
  const st: XSStyle = {...baseSt, size: e.size ?? Math.round(baseSt.size * 1.10), shine: e.shine ?? baseSt.shine};
  const text = e.text ?? '';
  const color = e.color ?? 'yellow';

  // Fit inside frame while preserving real 1.35x-1.50x elastic pop overshoot based on actual measured text width
  const toks = anim === 'type' ? text.split('') : text.split(' ');
  const gapEm = anim === 'type' ? 0 : st.gap;
  const baseFit = lineFit(toks, st, gapEm, 1.07);
  const renderedW = measureLineWidth(toks, st, gapEm) * baseFit;
  const maxPopPeak = Math.min(1.5, Math.max(1.16, (1080 - 72) / Math.max(1, renderedW)));

  let sc = 1;
  let op = 1;
  if (anim === 'pop') {
    sc = popScale(t, maxPopPeak);
    op = Math.min(1, t / 0.05 + 0.40);
  } else if (anim === 'fade') {
    sc = 0.90 + 0.10 * smoothstep(t / 0.28);
    op = smoothstep(t / 0.18);
  } else {
    sc = 1 + Math.min(0.04, 0.03 * t);
  }
  if (dur > 0.45) op *= Math.min(1, rem / 0.14);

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

  // Position: tracked pts (face-tracked Null) or static (x, y)
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : null;
  const posX = pt ? pt[0] - W / 2 : (e.x !== undefined ? e.x - W / 2 : 0);
  const posY = pt ? pt[1] : (e.y ?? d.capY);

  // Build glyphs (Fade Up Characters for 'type', full words for 'pop'/'fade')
  const rate = 30 / d.fps;
  const gs = anim === 'type'
    ? text.split('').map((ch, i) => ({
        t: ch,
        c: ch === '*' ? (outline ? color : color) : color,
        o: Math.max(0, Math.min(1, (f * rate - i + 1) / 2.2)),
        outline,
      }))
    : text.split(' ').map((w) => ({t: w, c: color, o: 1, outline}));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: posY, opacity: op,
        transform: `translate(${(posX + sx + fl.x).toFixed(1)}px, ${(sy + fl.y).toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${sc.toFixed(4)})`,
        transformOrigin: '50% 45%',
        filter: sBlur > 0.25 ? `blur(${sBlur.toFixed(1)}px)` : undefined,
      }}>
      <XSLine t={t} st={st} gs={gs} gap={anim === 'type' ? 0 : st.gap} seed={e.f0} fitOverride={baseFit} italic={italic} hueDeg={hueDeg} />
    </div>
  );
};

// Colour flash (Pass 3 calibrated against short1 1.48s R=255/G=23 & short3 8.68s G=242: explosive solid + color + screen impact!)
const Flash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const col = parseToken(e.color ?? '#ff1f14').col;
  const isRed = col.toLowerCase().startsWith('#ff1') || col.toLowerCase().startsWith('#ff2');
  const k = isRed ? 4.2 : 4.8;
  const aSolid = 0.78 * Math.exp(-k * 1.45 * t);
  const aCol = 0.95 * Math.exp(-k * t);
  const aScr = 0.62 * Math.exp(-k * 1.15 * t);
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

// Thin red ellipse with dark-red glow, pops in, follows the tracked object
const Circle: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const [x, y] = e.pts![Math.min(e.pts!.length - 1, f)];
  const p = interpolate(t, [0, 0.14], [1.3, 1], clamp); const o = interpolate(t, [0, 0.07], [0, 1], clamp);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o, filter: 'drop-shadow(0 0 6px #ff1f1f) drop-shadow(0 0 2px #500)'}}>
      <ellipse cx={x} cy={y} rx={e.rx! * p} ry={e.ry! * p} fill="none" stroke="#ff1f1f" strokeWidth={7} transform={`rotate(-6 ${x} ${y})`} />
    </svg>
  );
};

const Emoji: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const n = Math.max(1, e.f1 - e.f0); const dur = n / d.fps;
  const s = e.size ?? 190;
  const p = interpolate(t, [0, 0.10, 0.20], [0.2, 1.18, 1], clamp);
  const op = interpolate(t, [0, 0.06, Math.max(0.10, dur - 0.12), dur], [0, 1, 1, 0], clamp);
  const wob = Math.sin(t * 8.0) * 3;
  const glow = e.glowColor ?? 'rgba(255,230,140,0.92)';
  const commonStyle: React.CSSProperties = {
    position: 'absolute', left: (e.x ?? W / 2) - s / 2, top: (e.y ?? d.capY) - s - 8, width: s, height: s, opacity: op,
    transform: `scale(${p.toFixed(4)}) rotate(${wob.toFixed(2)}deg)`,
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

// Meme video overlay (keyed .webm or black-bg screen-blended)
const Overlay: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const o = interpolate(f, [0, 3, n - 4, n], [0, 1, 1, 0], clamp);
  const alpha = e.src!.endsWith('.webm');
  return (
    <AbsoluteFill style={{mixBlendMode: alpha ? 'normal' : 'screen', opacity: o}}>
      <OffthreadVideo src={staticFile(e.src!)} transparent={alpha} startFrom={Math.round((e.from_ ?? 0) * d.fps)} muted style={{width: W, height: H, objectFit: 'cover'}} />
    </AbsoluteFill>
  );
};

// Fixed title hook at the top (clean & motionless in first 1.0s; ~word=accent, ^word=red_outline, _word=hollow white_outline)
const Title: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const t = f / d.fps;
  const baseSt = resolveFont(e.font, XS_DEFAULT);
  const st: XSStyle = {...baseSt, size: e.size ?? 64, shine: e.shine ?? baseSt.shine};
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
  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: e.y ?? 200,
        display: 'flex', flexDirection: 'column', gap: 6,
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg)`,
        transformOrigin: '50% 50%',
      }}>
      {lines.map((l, i) => <XSLine key={i} t={t} st={st} seed={i + 7} fitOverride={fit} italic={Boolean(e.italic)} gs={l} />)}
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
  const s = e.size ?? 170;
  const sc = popScale(t, 1.35);
  const op = interpolate(t, [0, 0.06, Math.max(0.10, dur - 0.10), dur], [0, 1, 1, 0], clamp);
  const wob = Math.sin(t * 7.5 + e.f0) * 3.5;
  if (e.text) {
    const st: XSStyle = {...resolveFont(e.font ?? 'rubik', XS_DEFAULT), size: e.size ?? 68};
    const col = e.color ?? 'yellow';
    return (
      <div
        style={{
          position: 'absolute', left: pt[0] - W / 2, top: pt[1] - st.size / 2, width: W, opacity: op, pointerEvents: 'none',
          transform: `rotate(${((e.rot ?? 0) + wob).toFixed(1)}deg) scale(${sc.toFixed(4)})`,
          transformOrigin: '50% 50%',
        }}>
        <XSLine t={t} st={st} gs={[{t: e.text, c: col, o: 1}]} seed={e.f0 + 3} italic={e.italic ?? true} />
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
        : k === 'action' ? <Action e={e} d={d} />
        : k === 'emoji' ? <Emoji e={e} d={d} />
        : k === 'rewind' ? <Rewind />
        : k === 'tag' ? <Tag e={e} d={d} />
        : k === 'punch' ? <Punch />
        : k === 'overlay' ? <Overlay e={e} d={d} />
        : k === 'lightleak' ? <LightLeak e={e} d={d} />
        : k === 'filmburn' ? <FilmBurn e={e} d={d} />
        : k === 'particles' ? <Particles e={e} d={d} />
        : k === 'flare' ? <Flare e={e} d={d} />
        : k === 'alert' ? <Alert e={e} d={d} />
        : k === 'hearts' ? <Hearts e={e} d={d} />
        : k === 'watermark' ? <Watermark e={e} />
        : k === 'title' ? <Title e={e} d={d} />
        : k === 'fire' ? <Fire e={e} d={d} />
        : null}
    </Sequence>
  ));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <CamFX d={d}>
        {d.clips.map((c, i) => <Sequence key={i} from={c.f0} durationInFrames={c.n}><ClipView c={c} d={d} /></Sequence>)}
        {layer('spotlight')}
        {layer('circle')}
        {layer('arrow')}
      </CamFX>
      <Vignette />
      {layer('overlay')}
      {layer('particles')}
      {layer('lightleak')}
      {layer('filmburn')}
      {layer('flare')}
      {layer('glitch')}
      {layer('flash')}
      {layer('whiteflash')}
      {layer('rewind')}
      {layer('label')}
      {layer('alert')}
      {layer('hearts')}
      <Captions d={d} />
      {layer('emoji')}
      {layer('title')}
      {layer('action')}
      {layer('tag')}
      {layer('fire')}
      {layer('punch')}
      {layer('watermark')}
      <Audio src={staticFile(d.audio)} />
    </AbsoluteFill>
  );
};
