import React, {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/fonts';

import yellowShine from '../../tools/textstyles/deagzzz_yellow_shine.json';
import pinkItalic from '../../tools/textstyles/deagzzz_pink_italic.json';
import splitGreenRed from '../../tools/textstyles/deagzzz_split_green_red.json';
import flagTricolor from '../../tools/textstyles/deagzzz_flag_tricolor.json';
import cyanItalic from '../../tools/textstyles/deagzzz_cyan_italic.json';
import whiteYellowAccent from '../../tools/textstyles/deagzzz_white_yellow_accent.json';
import redStrokeLime from '../../tools/textstyles/deagzzz_red_stroke_lime.json';
import auraCrimsonBevel from '../../tools/textstyles/deagzzz_aura_crimson_bevel.json';
import moneyLime from '../../tools/textstyles/deagzzz_money_lime.json';
import checkingOrangeType from '../../tools/textstyles/deagzzz_checking_orange_type.json';
import endingGoldSweep from '../../tools/textstyles/deagzzz_ending_gold_sweep.json';
import r3WhitePink from '../../tools/textstyles/deagzzz_r3_white_pink.json';
import r3RedOutline from '../../tools/textstyles/deagzzz_r3_red_outline.json';
import r3WhiteCyan from '../../tools/textstyles/deagzzz_r3_white_cyan.json';
import r3RedOrange from '../../tools/textstyles/deagzzz_r3_red_orange.json';
import r3PinkCyan from '../../tools/textstyles/deagzzz_r3_pink_cyan.json';

export type FillSpec =
  | {type: 'solid'; color: string}
  | {type: 'linear_gradient'; angle_deg?: number; stops: [number, string][]};

export type BevelSpec = {
  enabled?: boolean;
  radius?: number;
  angle_deg?: number;
  spec_angle_deg?: number;
  highlight_color?: string;
  highlight_strength?: number;
  highlight_blend?: 'screen' | 'normal' | 'add';
  shadow_color?: string;
  shadow_strength?: number;
  shadow_blend?: 'normal' | 'multiply';
  specular_power?: number;
  bevel_profile?: 'smooth' | 'round' | 'linear';
  inner_rim_width?: number;
  inner_rim_color?: string;
  inner_rim_strength?: number;
};

export type StrokeSpec = {
  enabled?: boolean;
  width?: number;
  color?: string;
  position?: 'outside' | 'center' | 'inner' | 'over';
  softness?: number;
};

export type ShadowLayerSpec = {
  dx?: number;
  dy?: number;
  blur?: number;
  color?: string;
  opacity?: number;
  layer?: 'back' | 'mid' | 'under_fill';
  attenuate_glow?: number;
};

export type GlowLayerSpec = {
  radius?: number;
  opacity?: number;
  color?: string;
  blend?: 'normal' | 'screen' | 'add';
  spread?: number;
};

export type ShineSweepSpec = {
  enabled?: boolean;
  angle_deg?: number;
  color?: string;
  opacity?: number;
  width_px?: number;
  feather_px?: number;
  period_s?: number;
  phase_offset?: number;
  span_px?: number;
  blend?: 'normal' | 'screen' | 'add';
};

export type TurbulenceSpec = {
  enabled?: boolean;
  scale_px?: number;
  octaves?: number;
  evolution_hz?: number;
  phase_offset?: number;
  drift_vx?: number;
  drift_vy?: number;
  seed?: number;
  color_hi?: string;
  color_lo?: string;
  strength?: number;
  bias?: number;
  blend?: 'normal' | 'two_tone' | 'screen' | 'add';
};

export type SlotOverrideSpec = {
  fill?: FillSpec;
  glow_color?: string;
  glow_scale?: number;
  bevel?: BevelSpec;
  bevel2?: BevelSpec;
  stroke?: StrokeSpec;
  stroke2?: StrokeSpec;
  shine_sweep?: ShineSweepSpec;
  turbulence?: TurbulenceSpec;
};

export type DeagzzzStyleJson = {
  name: string;
  display_name: string;
  base_preset?: string;
  usage: string;
  description: string;
  reference_width: number;
  font: {
    file: string;
    family: string;
    weight: number;
    italic: boolean;
    size: number;
    tracking_em: number;
    word_gap_em?: number;
    line_height?: number;
    skew_deg?: number;
    uppercase?: boolean;
  };
  layout?: {
    align?: 'center' | 'left' | 'right';
    auto_split_lines?: number;
    asterisk_wrap?: boolean;
    default_y_ratio?: number;
  };
  color_mode?: 'accent_words' | 'uniform' | 'split_two' | 'accent_last_word' | 'flag_tricolor_two_line' | 'two_line_dual';
  split_ratio?: number;
  palette: {
    fill: FillSpec;
    glow_color: string;
    glow_scale?: number;
  };
  slots?: Record<string, SlotOverrideSpec>;
  bevel?: BevelSpec;
  bevel2?: BevelSpec;
  stroke?: StrokeSpec;
  stroke2?: StrokeSpec;
  shadow?: ShadowLayerSpec[];
  glow?: GlowLayerSpec[];
  texture?: {
    shine_sweep?: ShineSweepSpec;
    turbulence?: TurbulenceSpec;
    flicker?: {enabled?: boolean; freq_hz?: number; depth?: number};
  };
  animation?: {
    entry?: 'none' | 'fade' | 'blur_fade' | 'word_fade' | 'word_blur_fade' | 'typewriter' | 'pop_scale' | 'ending_slam';
    fade_in_s?: number;
    entry_blur_px?: number;
    word_stagger_s?: number;
    word_fade_s?: number;
    word_blur_px?: number;
    char_stagger_s?: number;
    char_fade_s?: number;
    exit_fade_s?: number;
    exit_blur_px?: number;
    tracking_grow_em?: number;
    scale_start?: number;
    scale_end?: number;
    float_amp_px?: number;
    float_amp_x?: number;
    float_amp_y?: number;
    float_freq_hz?: number;
    float_rot_deg?: number;
    entry_blur_y?: number;
    entry_blur_dur_s?: number;
  };
};

export const DEAGZZZ_STYLES = {
  deagzzz_yellow_shine: yellowShine as unknown as DeagzzzStyleJson,
  deagzzz_pink_italic: pinkItalic as unknown as DeagzzzStyleJson,
  deagzzz_split_green_red: splitGreenRed as unknown as DeagzzzStyleJson,
  deagzzz_flag_tricolor: flagTricolor as unknown as DeagzzzStyleJson,
  deagzzz_cyan_italic: cyanItalic as unknown as DeagzzzStyleJson,
  deagzzz_white_yellow_accent: whiteYellowAccent as unknown as DeagzzzStyleJson,
  deagzzz_red_stroke_lime: redStrokeLime as unknown as DeagzzzStyleJson,
  deagzzz_aura_crimson_bevel: auraCrimsonBevel as unknown as DeagzzzStyleJson,
  deagzzz_money_lime: moneyLime as unknown as DeagzzzStyleJson,
  deagzzz_checking_orange_type: checkingOrangeType as unknown as DeagzzzStyleJson,
  deagzzz_ending_gold_sweep: endingGoldSweep as unknown as DeagzzzStyleJson,
  // ref3 ("The ending is CRAZY") caption family
  deagzzz_r3_white_pink: r3WhitePink as unknown as DeagzzzStyleJson,
  deagzzz_r3_red_outline: r3RedOutline as unknown as DeagzzzStyleJson,
  deagzzz_r3_white_cyan: r3WhiteCyan as unknown as DeagzzzStyleJson,
  deagzzz_r3_red_orange: r3RedOrange as unknown as DeagzzzStyleJson,
  deagzzz_r3_pink_cyan: r3PinkCyan as unknown as DeagzzzStyleJson,
} as const;

export type DeagzzzStyleName = keyof typeof DEAGZZZ_STYLES;

const fontLoadPromise = Promise.all([
  loadFont({
    family: 'LemonMilkBold',
    url: staticFile('fonts/lemonmilk/LEMONMILK-Bold.otf'),
    weight: '700',
    style: 'normal',
  }),
  loadFont({
    family: 'LemonMilkBold',
    url: staticFile('fonts/lemonmilk/LEMONMILK-BoldItalic.otf'),
    weight: '700',
    style: 'italic',
  }),
]);

const useDeagzzzFonts = () => {
  const [ready, setReady] = useState(false);
  const [handle] = useState(() => delayRender('DeagzzzText-fonts'));
  useEffect(() => {
    fontLoadPromise
      .then(() => {
        setReady(true);
        continueRender(handle);
      })
      .catch(() => {
        setReady(true);
        continueRender(handle);
      });
  }, [handle]);
  return ready;
};

const clamp01 = (x: number) => (x < 0 ? 0 : x > 1 ? 1 : x);
const easeOutCubic = (x: number) => 1 - Math.pow(1 - clamp01(x), 3);

const hexToRgb = (hex: string): [number, number, number] => {
  const h = hex.trim().replace(/^#/, '');
  const full = h.length === 3 ? h.split('').map((c) => c + c).join('') : h;
  return [
    parseInt(full.slice(0, 2), 16) || 0,
    parseInt(full.slice(2, 4), 16) || 0,
    parseInt(full.slice(4, 6), 16) || 0,
  ];
};

const rgba = (hex: string, alpha: number) => {
  const [r, g, b] = hexToRgb(hex);
  return `rgba(${r},${g},${b},${clamp01(alpha).toFixed(3)})`;
};

const splitLines = (text: string, style: DeagzzzStyleJson): string[] => {
  const up = style.font.uppercase !== false ? text.toUpperCase() : text;
  if (up.includes('\n')) {
    return up.split('\n').map((s) => s.trim()).filter(Boolean);
  }
  const autoLines = style.layout?.auto_split_lines ?? 1;
  if (autoLines >= 2) {
    const words = up.trim().split(/\s+/);
    if (words.length >= 2) {
      const mid = Math.floor(words.length / 2);
      return [words.slice(0, mid).join(' '), words.slice(mid).join(' ')];
    }
  }
  return [up];
};

const assignCharSlots = (lines: string[], style: DeagzzzStyleJson, accentMask?: boolean[]): string[][] => {
  let mode = style.color_mode ?? 'uniform';
  if (mode === 'accent_words') {
    if (!accentMask || !accentMask.some(Boolean)) {
      mode = 'accent_last_word';
    } else {
      let wi = 0;
      return lines.map((ln) => {
        const res = Array.from(ln, () => 'base');
        for (const m of ln.matchAll(/\S+/g)) {
          const acc = Boolean(accentMask[wi++]);
          const st = m.index ?? 0;
          if (acc) for (let i = st; i < st + m[0].length; i++) res[i] = 'accent';
        }
        return res;
      });
    }
  }
  if (mode === 'uniform') {
    return lines.map((ln) => Array.from(ln, () => 'default'));
  }
  if (mode === 'split_two') {
    const ratio = style.split_ratio ?? 0.57;
    return lines.map((ln) => {
      const words = ln.split(' ');
      if (words.length >= 2) {
        const cutW = Math.max(1, Math.floor(words.length / 2));
        const res: string[] = [];
        words.forEach((w, wi) => {
          const sl = wi < cutW ? 'slot_a' : 'slot_b';
          for (let k = 0; k < w.length; k++) res.push(sl);
          if (wi < words.length - 1) res.push(sl);
        });
        return res;
      }
      const cutC = Math.max(1, Math.round(ln.length * ratio));
      return Array.from(ln, (_, i) => (i < cutC ? 'slot_a' : 'slot_b'));
    });
  }
  if (mode === 'accent_last_word') {
    return lines.map((ln, li) => {
      const res = Array.from(ln, () => 'base');
      if (li === lines.length - 1) {
        const matches = Array.from(ln.matchAll(/\S+/g));
        const last = matches[matches.length - 1];
        if (last && last.index !== undefined) {
          const s = last.index;
          let e = s + last[0].length;
          while (e > s && '?!.,;:'.includes(ln[e - 1])) e--;
          if (e === s) e = s + last[0].length;
          for (let i = s; i < e; i++) res[i] = 'accent';
        }
      }
      return res;
    });
  }
  if (mode === 'flag_tricolor_two_line') {
    return lines.map((ln, li) => {
      if (li === 0 && lines.length > 1) return Array.from(ln, () => 'line0');
      const res = Array.from(ln, () => 'plain');
      const m = ln.match(/\S+/);
      if (m && m.index !== undefined) {
        const s = m.index;
        let e = s + m[0].length;
        while (e > s && '?!.,;:'.includes(ln[e - 1])) e--;
        const n = Math.max(1, e - s);
        let c1 = Math.max(1, Math.round(n * 0.4));
        let c2 = n >= 3 ? Math.max(c1 + 1, Math.round(n * 0.68)) : n;
        if (n === 5) {
          c1 = 2;
          c2 = 3;
        } else if (n === 7) {
          c1 = 3;
          c2 = 5;
        }
        for (let i = s; i < e; i++) {
          const k = i - s;
          res[i] = k < c1 ? 'tri0' : k < c2 ? 'tri1' : 'tri2';
        }
      }
      return res;
    });
  }
  if (mode === 'two_line_dual') {
    return lines.map((ln, li) => {
      if (li === 0 && lines.length > 1) return Array.from(ln, () => 'line0');
      const res = Array.from(ln, () => 'line1');
      let idx = ln.length - 1;
      while (idx >= 0 && '?!.,;:'.includes(ln[idx])) {
        res[idx] = 'punct';
        idx--;
      }
      return res;
    });
  }
  return lines.map((ln) => Array.from(ln, () => 'default'));
};

const computeCharOpacities = (
  lines: string[],
  t: number,
  dur: number,
  style: DeagzzzStyleJson,
  noEntry: boolean,
  wordStartTimes?: number[],
): number[][] => {
  if (noEntry) return lines.map((ln) => Array.from(ln, () => 1));
  const anim = style.animation ?? {};
  const entry = anim.entry ?? 'none';
  const exitFade = anim.exit_fade_s ?? 0;
  const exitOp = exitFade > 0 && dur > exitFade ? clamp01((dur - t) / exitFade) : 1;

  if (entry === 'word_fade' || entry === 'word_blur_fade' || (wordStartTimes && wordStartTimes.length > 0 && entry !== 'typewriter')) {
    const stagger = anim.word_stagger_s ?? 0.14;
    const fade = Math.max(0.02, anim.word_fade_s ?? 0.12);
    let wi = 0;
    return lines.map((ln) => {
      const ops = Array.from(ln, () => 0);
      for (const m of ln.matchAll(/\S+/g)) {
        const s = m.index ?? 0;
        const e = s + m[0].length;
        const wStart = wordStartTimes && wi < wordStartTimes.length ? wordStartTimes[wi] : wi * stagger;
        const op = clamp01((t - wStart) / fade) * exitOp;
        for (let i = s; i < e; i++) ops[i] = op;
        wi++;
      }
      return ops;
    });
  }
  if (entry === 'typewriter') {
    const stagger = anim.char_stagger_s ?? 0.055;
    const fade = Math.max(0.02, anim.char_fade_s ?? 0.065);
    let ci = 0;
    return lines.map((ln) =>
      Array.from(ln, (ch) => {
        const op = clamp01((t - ci * stagger) / fade) * exitOp;
        if (ch !== ' ') ci++;
        return op;
      }),
    );
  }
  if (entry === 'fade' || entry === 'blur_fade' || entry === 'pop_scale' || entry === 'ending_slam') {
    const fade = Math.max(0.02, anim.fade_in_s ?? (entry === 'fade' || entry === 'blur_fade' ? 0.14 : 0.06));
    const op = clamp01(t / fade) * exitOp;
    return lines.map((ln) => Array.from(ln, () => op));
  }
  return lines.map((ln) => Array.from(ln, () => exitOp));
};

const resolveSlot = (style: DeagzzzStyleJson, slot: string) => {
  const ov = style.slots?.[slot];
  return {
    fill: ov?.fill ?? style.palette.fill,
    glow_color: ov?.glow_color ?? style.palette.glow_color,
    glow_scale: ov?.glow_scale ?? style.palette.glow_scale ?? 1,
    bevel: {...(style.bevel ?? {}), ...(ov?.bevel ?? {})},
    stroke: {...(style.stroke ?? {}), ...(ov?.stroke ?? {})},
    shine_sweep: {...(style.texture?.shine_sweep ?? {}), ...(ov?.shine_sweep ?? {})},
    turbulence: {...(style.texture?.turbulence ?? {}), ...(ov?.turbulence ?? {})},
  };
};

const estLineWidthEm = (ln: string, trackingEm: number): number => {
  let w = 0;
  for (const ch of ln) {
    if (ch === ' ') w += 0.38;
    else if ('I1!|.,:;\'"'.includes(ch)) w += 0.42;
    else if ('MW@'.includes(ch)) w += 1.02;
    else if ('*?$%'.includes(ch)) w += 0.72;
    else w += 0.80;
    w += trackingEm;
  }
  return Math.max(0.5, w);
};

const fillToCssBackground = (fill: FillSpec): string => {
  if (fill.type === 'linear_gradient') {
    const ang = fill.angle_deg ?? 180;
    const stops = fill.stops.map(([p, c]) => `${c} ${(p * 100).toFixed(1)}%`).join(', ');
    return `linear-gradient(${ang}deg, ${stops})`;
  }
  return fill.color;
};

export interface DeagzzzTextProps {
  style: DeagzzzStyleName | DeagzzzStyleJson;
  text: string;
  durationInSeconds?: number;
  width?: number;
  y?: number;
  scale?: number;
  noEntry?: boolean;
  className?: string;
  wordStartTimes?: number[];
  maxWidthPx?: number;
  accentMask?: boolean[];
}

// "DeagzDefault" text look (user): a bit more neon glow + deeper shadow. Not too much.
export const DEAGZ_DEFAULT = {
  glowMult: 1.0,       // style glow layers as designed (toned down from 1.6)
  neonRadius: 6,       // small even halo in the glow colour
  neonOpacity: 0.40,
  dropGlowDy: 6,       // AE-style "drop glow": glow colour, pushed down
  dropGlowBlur: 14,
  dropGlowOpacity: 0.55,
  shadowDx: 4,         // AE-style drop shadow: 135 deg, distance ~7, softness ~4
  shadowDy: 6,
  shadowBlur: 4,
  shadowOpacity: 0.85,
  // ref3 ("The ending is CRAZY"): wide soft bloom in the FILL colour, soft dark shadow, lighter top.
  refLook: false,     // per-style now: only deagzzz_r3_* presets use the ref3 look
  bloomWide: 40, bloomWideOp: 0.62,
  bloomMid: 18, bloomMidOp: 0.5,
  halo: 4, haloOp: 0.55,
  topLift: 0.28,
  soften: 0.12,       // colour fills pulled slightly toward white (ref pink-red, not neon)
  outlineW: 6.0,      // thin white outline on colour words (ref units)
};

const DEAG_SOFTEN = 0.12;
const mixWhite = (hex: string, k: number) => {
  const [r, g, b] = hexToRgb(hex);
  const m = (c: number) => Math.round(c + (255 - c) * k).toString(16).padStart(2, '0');
  return `#${m(r)}${m(g)}${m(b)}`;
};
const fillMid = (f: FillSpec) => (f.type === 'solid' ? f.color : f.stops[Math.floor(f.stops.length / 2)][1]);
const isWhiteish = (hex: string) => hexToRgb(hex).every((v) => v > 215);
const liftFill = (f: FillSpec, k: number): FillSpec => {
  const c0 = fillMid(f);
  const c = isWhiteish(c0) ? c0 : mixWhite(c0, DEAG_SOFTEN);
  return {type: 'linear_gradient', angle_deg: 180, stops: [[0, mixWhite(c, k)], [0.55, c], [1, c]]};
};

export const DeagzzzText: React.FC<DeagzzzTextProps> = ({
  style: styleProp,
  text,
  durationInSeconds,
  width: widthProp,
  y,
  scale: scaleOverride,
  noEntry = false,
  className,
  wordStartTimes,
  maxWidthPx,
  accentMask,
}) => {
  useDeagzzzFonts();
  const frame = useCurrentFrame();
  const {fps, width: videoW, durationInFrames} = useVideoConfig();

  const spec: DeagzzzStyleJson =
    typeof styleProp === 'string' ? DEAGZZZ_STYLES[styleProp] : styleProp;

  const isR3 = spec.name.startsWith('deagzzz_r3');
  const targetW = widthProp ?? videoW;
  const rawSc = scaleOverride ?? targetW / (spec.reference_width || 1440);
  const lines = splitLines(text, spec);
  const stretchX0 = (spec.font as {stretch_x?: number}).stretch_x ?? 1;
  const estMaxW = Math.max(
    1,
    ...lines.map((ln) => estLineWidthEm(ln, spec.font.tracking_em ?? 0.05) * spec.font.size * rawSc * stretchX0),
  );
  const fitK = maxWidthPx && estMaxW > maxWidthPx ? maxWidthPx / estMaxW : 1;
  const sc = rawSc * fitK;
  const t = frame / Math.max(1, fps);
  const dur = durationInSeconds ?? durationInFrames / Math.max(1, fps);

  const anim = spec.animation ?? {};
  const pDur = clamp01(t / Math.max(0.05, dur));
  let animScale = 1;
  let dxAnim = 0;
  let dyAnim = 0;
  let rotAnim = 0;
  let entryBlurY = 0;

  if (!noEntry) {
    const sc0 = anim.scale_start ?? 1;
    const sc1 = anim.scale_end ?? 1;
    if (anim.entry === 'pop_scale') {
      const popK = 0.82 + 0.18 * easeOutCubic(t / 0.14);
      animScale = popK * (sc0 + (sc1 - sc0) * pDur);
    } else {
      animScale = sc0 + (sc1 - sc0) * pDur;
    }
    const ampX = (anim.float_amp_x ?? anim.float_amp_px ?? 0) * sc;
    const ampY = (anim.float_amp_y ?? anim.float_amp_px ?? 0) * sc;
    const fHz = anim.float_freq_hz ?? 1.45;
    const ampRot = anim.float_rot_deg ?? 0;
    if (ampX > 0) {
      dxAnim = ampX * (0.65 * Math.sin(2 * Math.PI * fHz * t + 0.4) + 0.35 * Math.cos(2 * Math.PI * fHz * 2.13 * t));
    }
    if (ampY > 0) {
      dyAnim = ampY * (0.65 * Math.cos(2 * Math.PI * fHz * 0.86 * t + 1.1) + 0.35 * Math.sin(2 * Math.PI * fHz * 1.93 * t));
    }
    if (ampRot > 0) {
      rotAnim = ampRot * Math.sin(2 * Math.PI * fHz * 1.1 * t + 0.7);
    }
    const ebY = (anim.entry_blur_y ?? 0) * sc;
    const ebDur = anim.entry_blur_dur_s ?? 0.2;
    if (ebY > 0 && t < ebDur) {
      entryBlurY = ebY * Math.exp(-t / Math.max(0.02, ebDur * 0.28));
    }
  }

  let flickerMult = 1;
  const fl = spec.texture?.flicker;
  if (fl?.enabled && !noEntry) {
    const ff = fl.freq_hz ?? 4.5;
    const fd = fl.depth ?? 0.2;
    const wave =
      0.55 * Math.sin(2 * Math.PI * ff * t) +
      0.3 * Math.sin(2 * Math.PI * ff * 1.73 * t + 1.1) +
      0.15 * Math.cos(2 * Math.PI * ff * 0.45 * t);
    flickerMult = Math.max(0.55, 1 - fd * (0.5 - 0.5 * wave));
  }

  const charSlots = assignCharSlots(lines, spec, accentMask);
  const charOps = computeCharOpacities(lines, t, dur, spec, noEntry, wordStartTimes);

  const fontSizePx = spec.font.size * sc;
  const trackingEm = (spec.font.tracking_em ?? 0.05) + (!noEntry ? (anim.tracking_grow_em ?? 0) * pDur : 0);
  const lineHeight = spec.font.line_height ?? 1.18;
  const skewDeg = spec.font.skew_deg ?? 0;

  const baseFontStyle: React.CSSProperties = {
    fontFamily: spec.font.family,
    fontWeight: spec.font.weight,
    fontStyle: spec.font.italic ? 'italic' : 'normal',
    fontSize: fontSizePx,
    letterSpacing: `${trackingEm}em`,
    lineHeight,
    whiteSpace: 'pre',
    fontKerning: 'normal',
  };

  const buildShadowCss = (slotName: string): string => {
    const sl = resolveSlot(spec, slotName);
    const parts: string[] = [];
    // Under-fill tight drop shadows first in CSS text-shadow order (frontmost first)
    for (const sh of spec.shadow ?? []) {
      if (sh.layer === 'under_fill') {
        parts.push(
          `${((sh.dx ?? 0) * sc).toFixed(1)}px ${((sh.dy ?? 0) * sc).toFixed(1)}px ${((sh.blur ?? 6) * 2 * sc).toFixed(1)}px ${rgba(sh.color ?? '#000000', sh.opacity ?? 0.9)}`,
        );
      }
    }
    if (isR3) {
      const D = DEAGZ_DEFAULT;
      const fc = fillMid(sl.fill);
      parts.push(`0px 0px ${(D.halo * sc).toFixed(1)}px ${rgba(fc, D.haloOp * flickerMult)}`);
      parts.push(`0px 0px ${(D.bloomMid * sc).toFixed(1)}px ${rgba(fc, D.bloomMidOp * flickerMult)}`);
      parts.push(`0px 0px ${(D.bloomWide * sc).toFixed(1)}px ${rgba(fc, D.bloomWideOp * flickerMult)}`);
      parts.push(`${(3 * sc).toFixed(1)}px ${(6 * sc).toFixed(1)}px ${(14 * sc).toFixed(1)}px rgba(0,0,0,0.6)`);
      parts.push(`${(5 * sc).toFixed(1)}px ${(8 * sc).toFixed(1)}px ${(6 * sc).toFixed(1)}px rgba(0,0,0,0.45)`);
      return parts.join(', ');
    }
    if (sl.glow_scale > 0.001) {
      const D = DEAGZ_DEFAULT;
      parts.push(`0px 0px ${(D.neonRadius * sc).toFixed(1)}px ${rgba(sl.glow_color, clamp01(D.neonOpacity * sl.glow_scale * flickerMult))}`);
      for (const g of spec.glow ?? []) {
        const gCol = g.color && g.color !== 'inherit' ? g.color : sl.glow_color;
        const r = Math.max(1, (g.radius ?? 14) * 1.65 * sc);
        const op = clamp01((g.opacity ?? 0.5) * D.glowMult * sl.glow_scale * flickerMult);
        parts.push(`0px 0px ${r.toFixed(1)}px ${rgba(gCol, op)}`);
      }
    }
    for (const sh of spec.shadow ?? []) {
      if (sh.layer !== 'under_fill') {
        parts.push(
          `${((sh.dx ?? 0) * sc).toFixed(1)}px ${((sh.dy ?? 0) * sc).toFixed(1)}px ${((sh.blur ?? 20) * 2 * sc).toFixed(1)}px ${rgba(sh.color ?? '#000000', sh.opacity ?? 0.75)}`,
        );
      }
    }
    return parts.join(', ');
  };

  const renderLine = (ln: string, li: number) => {
    const slots = charSlots[li];
    const ops = charOps[li];
    const chars = Array.from(ln);

    // Group contiguous chars with same (slot, op) to preserve native browser pair kerning!
    const runs: {text: string; slot: string; op: number}[] = [];
    chars.forEach((ch, ci) => {
      const sl = slots[ci];
      const op = Math.round(ops[ci] * 1000) / 1000;
      const prev = runs[runs.length - 1];
      if (prev && prev.slot === sl && prev.op === op) {
        prev.text += ch;
      } else {
        runs.push({text: ch, slot: sl, op});
      }
    });

    const hasAnyStroke = runs.some((r) => {
      const s = resolveSlot(spec, r.slot).stroke;
      return Boolean(s.enabled && (s.width ?? 0) > 0);
    });
    const hasAnyShine = runs.some((r) => Boolean(resolveSlot(spec, r.slot).shine_sweep.enabled));
    const hasAnyTurb = runs.some((r) => Boolean(resolveSlot(spec, r.slot).turbulence.enabled));
    const runBlur = (op: number): string | undefined => {
      if (noEntry || anim.entry !== 'word_blur_fade' || op >= 0.99) return undefined;
      const b = (anim.word_blur_px ?? 12) * sc * (1 - op);
      return b > 0.3 ? `blur(${b.toFixed(1)}px)` : undefined;
    };

    const rowStyle: React.CSSProperties = {
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'baseline',
      position: 'relative',
    };
    const overStyle: React.CSSProperties = {
      ...rowStyle,
      position: 'absolute',
      inset: 0,
      pointerEvents: 'none',
    };

    return (
      <div key={li} style={{position: 'relative', display: 'inline-block'}}>
        {/* Layer 1: Shadows + Deep Glow */}
        <div style={rowStyle}>
          {runs.map((r, ri) => {
            const sl = resolveSlot(spec, r.slot);
            const stW = sl.stroke.enabled ? (sl.stroke.width ?? 0) * 2 * sc : 0;
            return (
              <span
                key={ri}
                style={{
                  ...baseFontStyle,
                  opacity: r.op,
                  color: sl.fill.type === 'solid' ? sl.fill.color : sl.fill.stops[0][1],
                  WebkitTextStroke: stW > 0 ? `${stW.toFixed(1)}px ${sl.stroke.color ?? '#ffffff'}` : undefined,
                  paintOrder: 'stroke fill',
                  textShadow: buildShadowCss(r.slot),
                }}>
                {r.text}
              </span>
            );
          })}
        </div>

        {/* Layer 2: Crisp outer stroke behind fill */}
        {hasAnyStroke && (
          <div style={overStyle}>
            {runs.map((r, ri) => {
              const sl = resolveSlot(spec, r.slot);
              const enabled = Boolean(sl.stroke.enabled && (sl.stroke.width ?? 0) > 0);
              const stW = (sl.stroke.width ?? 0) * 2 * sc;
              return (
                <span
                  key={ri}
                  style={{
                    ...baseFontStyle,
                    opacity: r.op,
                    color: enabled ? (sl.stroke.color ?? '#ffffff') : 'transparent',
                    WebkitTextStroke: enabled ? `${stW.toFixed(1)}px ${sl.stroke.color ?? '#ffffff'}` : undefined,
                    paintOrder: 'stroke fill',
                  }}>
                  {r.text}
                </span>
              );
            })}
          </div>
        )}

        {/* Layer 3: Gradient Fill + Bevel Highlight/Rim */}
        <div style={overStyle}>
          {runs.map((r, ri) => {
            const sl = resolveSlot(spec, r.slot);
            const bg = fillToCssBackground(sl.fill);
            const bev = sl.bevel;
            const bevFilter = bev.enabled && (bev.shadow_strength ?? 0) > 0.35
              ? `drop-shadow(${(1 * sc).toFixed(1)}px ${(1.5 * sc).toFixed(1)}px 0px ${rgba(bev.shadow_color ?? '#000000', (bev.shadow_strength ?? 0.4) * 0.65)})`
              : undefined;
            return (
              <span
                key={ri}
                style={{
                  ...baseFontStyle,
                  opacity: r.op,
                  color: 'transparent',
                  WebkitBackgroundClip: 'text',
                  backgroundClip: 'text',
                  backgroundImage: bg.startsWith('linear-gradient') ? bg : undefined,
                  backgroundColor: bg.startsWith('linear-gradient') ? undefined : bg,
                  filter: bevFilter,
                }}>
                {r.text}
              </span>
            );
          })}
        </div>

        {/* Layer 4: Moving Diagonal Shine Sweep strictly masked to glyphs */}
        {hasAnyShine && (
          <div style={overStyle}>
            {runs.map((r, ri) => {
              const sl = resolveSlot(spec, r.slot);
              const sh = sl.shine_sweep;
              if (!sh.enabled) {
                return (
                  <span key={ri} style={{...baseFontStyle, color: 'transparent'}}>
                    {r.text}
                  </span>
                );
              }
              const period = Math.max(0.15, sh.period_s ?? 0.8);
              const phase = ((t / period + (sh.phase_offset ?? 0)) % 1 + 1) % 1;
              const ang = sh.angle_deg ?? 120;
              const spanPx = (sh.span_px ?? 680) * sc;
              const wPct = Math.min(35, ((sh.width_px ?? 75) * sc / Math.max(1, spanPx)) * 100);
              const fPct = Math.min(40, ((sh.feather_px ?? 110) * sc / Math.max(1, spanPx)) * 100);
              const maskGrad = `linear-gradient(${ang}deg, transparent ${50 - wPct - fPct}%, rgba(0,0,0,${(sh.opacity ?? 0.85).toFixed(2)}) ${50 - wPct * 0.4}%, rgba(0,0,0,${(sh.opacity ?? 0.85).toFixed(2)}) ${50 + wPct * 0.4}%, transparent ${50 + wPct + fPct}%)`;
              const posX = (phase * spanPx).toFixed(1);
              return (
                <span
                  key={ri}
                  style={{
                    ...baseFontStyle,
                    opacity: r.op,
                    color: sh.color ?? '#ffffff',
                    WebkitMaskImage: maskGrad,
                    maskImage: maskGrad,
                    WebkitMaskSize: `${spanPx.toFixed(0)}px 100%`,
                    maskSize: `${spanPx.toFixed(0)}px 100%`,
                    WebkitMaskRepeat: 'repeat-x',
                    maskRepeat: 'repeat-x',
                    WebkitMaskPosition: `${posX}px 0`,
                    maskPosition: `${posX}px 0`,
                    mixBlendMode: sh.blend === 'screen' ? 'screen' : 'normal',
                  }}>
                  {r.text}
                </span>
              );
            })}
          </div>
        )}
        {/* Layer 4b: In-Place Evolving Cloud Turbulence Texture strictly masked to glyphs */}
        {hasAnyTurb && (
          <div style={overStyle}>
            {runs.map((r, ri) => {
              const sl = resolveSlot(spec, r.slot);
              const tb = sl.turbulence;
              if (!tb.enabled) {
                return (
                  <span key={ri} style={{...baseFontStyle, color: 'transparent'}}>
                    {r.text}
                  </span>
                );
              }
              const hz = tb.evolution_hz ?? 3.0;
              const ph = (tb.phase_offset ?? 0) + (tb.seed ?? 1) * 0.7;
              const w1 = 0.5 + 0.5 * Math.sin(2 * Math.PI * hz * 0.35 * t + ph);
              const w2 = 0.5 + 0.5 * Math.cos(2 * Math.PI * hz * 0.27 * t + ph * 1.7);
              const w3 = 0.5 + 0.5 * Math.sin(2 * Math.PI * hz * 0.43 * t + ph * 2.3);
              const driftX = (tb.drift_vx ?? 0) * t * 0.08;
              const cHi = tb.color_hi ?? '#ffffff';
              const str = clamp01((tb.strength ?? 0.5) * 0.65);
              const p1 = (((22 + driftX) % 100) + 100) % 100;
              const p2 = (((54 + driftX) % 100) + 100) % 100;
              const p3 = (((82 + driftX) % 100) + 100) % 100;
              const cloudBg = [
                `radial-gradient(ellipse 34% 72% at ${p1.toFixed(1)}% ${(36 + 18 * w1).toFixed(1)}%, ${rgba(cHi, str * (0.35 + 0.65 * w1))} 0%, transparent 72%)`,
                `radial-gradient(ellipse 30% 68% at ${p2.toFixed(1)}% ${(44 + 18 * w2).toFixed(1)}%, ${rgba(cHi, str * (0.35 + 0.65 * w2))} 0%, transparent 72%)`,
                `radial-gradient(ellipse 32% 70% at ${p3.toFixed(1)}% ${(38 + 18 * w3).toFixed(1)}%, ${rgba(cHi, str * (0.35 + 0.65 * w3))} 0%, transparent 72%)`,
              ].join(', ');
              return (
                <span
                  key={ri}
                  style={{
                    ...baseFontStyle,
                    opacity: r.op,
                    color: 'transparent',
                    WebkitBackgroundClip: 'text',
                    backgroundClip: 'text',
                    backgroundImage: cloudBg,
                    mixBlendMode: tb.blend === 'add' || tb.blend === 'screen' ? 'screen' : 'normal',
                  }}>
                  {r.text}
                </span>
              );
            })}
          </div>
        )}
      </div>
    );
  };

  const blurId = entryBlurY > 0.5 ? `deagzzz-vblur-${spec.name}-${frame}` : undefined;
  const stretchX = (spec.font as {stretch_x?: number}).stretch_x ?? 1;
  const transformParts = [
    `translate(${dxAnim.toFixed(1)}px, ${dyAnim.toFixed(1)}px)`,
    Math.abs(rotAnim) > 0.01 ? `rotate(${rotAnim.toFixed(2)}deg)` : '',
    Math.abs(animScale - 1) > 0.001 || Math.abs(stretchX - 1) > 0.001
      ? `scale(${(animScale * stretchX).toFixed(4)}, ${animScale.toFixed(4)})`
      : '',
    Math.abs(skewDeg) > 0.05 ? `skewX(${skewDeg.toFixed(1)}deg)` : '',
  ]
    .filter(Boolean)
    .join(' ');

  const neonCol = resolveSlot(spec, 'base').glow_color || '#ffffff';
  const filterParts = isR3 ? [
    `drop-shadow(${(2 * sc).toFixed(1)}px ${(4 * sc).toFixed(1)}px ${(5 * sc).toFixed(1)}px rgba(0,0,0,0.6))`,
    Math.abs(flickerMult - 1) > 0.01 ? `brightness(${flickerMult.toFixed(3)})` : '',
    blurId ? `url(#${blurId})` : '',
  ].filter(Boolean).join(' ') : [
    `drop-shadow(0px 0px ${(DEAGZ_DEFAULT.neonRadius * sc).toFixed(1)}px ${rgba(neonCol, DEAGZ_DEFAULT.neonOpacity)})`,
    `drop-shadow(0px ${(DEAGZ_DEFAULT.dropGlowDy * sc).toFixed(1)}px ${(DEAGZ_DEFAULT.dropGlowBlur * sc).toFixed(1)}px ${rgba(neonCol, DEAGZ_DEFAULT.dropGlowOpacity)})`,
    `drop-shadow(${(DEAGZ_DEFAULT.shadowDx * sc).toFixed(1)}px ${(DEAGZ_DEFAULT.shadowDy * sc).toFixed(1)}px ${(DEAGZ_DEFAULT.shadowBlur * sc).toFixed(1)}px ${rgba('#000000', DEAGZ_DEFAULT.shadowOpacity)})`,
    Math.abs(flickerMult - 1) > 0.01 ? `brightness(${flickerMult.toFixed(3)})` : '',
    blurId ? `url(#${blurId})` : '',
  ]
    .filter(Boolean)
    .join(' ');

  return (
    <div
      className={className}
      style={{
        position: y !== undefined ? 'absolute' : 'relative',
        left: 0,
        top: y,
        width: '100%',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        transform: transformParts || undefined,
        transformOrigin: '50% 50%',
        filter: filterParts || undefined,
      }}>
      {blurId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={blurId} x="-5%" y="-30%" width="110%" height="160%">
              <feGaussianBlur stdDeviation={`0 ${entryBlurY.toFixed(1)}`} />
            </filter>
          </defs>
        </svg>
      )}
      {lines.map((ln, li) => renderLine(ln, li))}
    </div>
  );
};
