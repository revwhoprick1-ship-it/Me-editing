// deagzzzshorts caption look (LEMON MILK Bold / Bold Italic), reverse-engineered from tutorial + 3 top shorts:
//   1 back   : AE 2-tier black drop shadow (tight down-right + wide ambient halo) + Deep Glow 3 (multi-radius own-colour bloom)
//   2 fill   : AE S_Gradient vertical top-to-bottom (pale highlight top -> vivid colour bottom), OR red/accent fill + 4 px crisp white stroke
//   3 shine  : optional moving highlight band (disabled by default in deagzzz style; kept for backward compat if st.shine > 0)
import React from 'react';
import {measureText} from '@remotion/layout-utils';

export type XSStyle = {
  family: string; size: number; weight: number; tracking: number; gap: number;
  edge: number; edgeDark: number;                      // legacy fields kept for backward compat (0 = no dark outline)
  dx: number; dy: number; blur: number; shadowAlpha: number;
  ambientBlur: number; ambientAlpha: number;           // AE Drop Shadow wide dark backing halo (Softness 200, Opacity 85%)
  glow: number; glowAlpha: number; glow2: number; glow2Alpha: number;
  shade: number;                                       // optional subtle bottom darkening
  shine: number; shinePeriod: number; shineWidth: number; shineSpeed: number;
  letterLight: number; letterAngle: number;            // vertical S_Gradient: top lightness mix & angle (180 = top-to-bottom)
  strokeWidth: number;                                 // signature white-stroked emphasis width (AE Stroke Over Fill = 4 px)
  colors: Record<string, string>;
};

export const XS_DEFAULT: XSStyle = {
  family: 'LemonMilkBold', size: 60, weight: 700, tracking: 0.08, gap: 0.36,
  edge: 0, edgeDark: 0.2, dx: 5, dy: 5, blur: 8, shadowAlpha: 0.95,
  ambientBlur: 32, ambientAlpha: 0.82,
  glow: 11, glowAlpha: 0.9, glow2: 26, glow2Alpha: 0.65, shade: 0.0,
  shine: 0.0, shinePeriod: 480, shineWidth: 0.5, shineSpeed: 300, letterLight: 0.26, letterAngle: 180,
  strokeWidth: 3.5,
  colors: {
    white: '#ffffff',
    red: '#ff2e16',
    green: '#1cfb14',
    yellow: '#fdf418',
    cyan: '#2cf2ff',
    pink: '#ff4df0',
    orange: '#ff7b1c',
    outline: '#e8383f',
  },
};

const rgb = (hex: string) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
const mix = (c: number[], w: number[], k: number) => c.map((v, i) => Math.round(v + (w[i] - v) * k));
const css = (c: number[], a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// Parse token modifiers: e.g. 'red_outline', 'red_outline:italic', 'yellow:italic', 'outline', '#ff2e16:outline:italic'
export const parseToken = (raw: string, st: XSStyle = XS_DEFAULT) => {
  const parts = raw.split(':');
  let baseName = parts[0] || 'white';
  let outline = parts.includes('outline');
  const italic = parts.includes('italic');
  if (baseName === 'outline') {
    outline = true;
    baseName = 'outline';
  } else if (baseName.endsWith('_outline')) {
    outline = true;
    baseName = baseName.slice(0, -'_outline'.length) || 'outline';
  }
  const col = st.colors[baseName] ?? (baseName.startsWith('#') ? baseName : '#ffffff');
  return {col, outline, italic};
};

const isWhite = (col: string) => col.toLowerCase() === '#ffffff';

const base = (st: XSStyle, col: string, italic: boolean): React.CSSProperties => ({
  fontFamily: st.family, fontWeight: st.weight, fontSize: '1em', letterSpacing: `${st.tracking}em`, lineHeight: 1.12,
  fontStyle: italic ? 'italic' : 'normal', whiteSpace: 'pre', color: col,
});

// Back layer: AE two-tier black drop shadow (tight down-right + wide ambient halo) + Deep Glow 3 own-colour bloom
export const backStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  const glowRgb = white ? [255, 255, 255] : rgbc;
  const glowBoost = col.toLowerCase() === st.colors.red.toLowerCase() || outline ? 1.25 : 1.0;
  const g1 = white ? 0.50 : st.glowAlpha;
  const g2 = white ? 0.25 : st.glow2Alpha;
  const g3 = white ? 0.12 : 0.36;

  const shadows = [
    `${st.dx}px ${st.dy}px ${st.blur}px rgba(0,0,0,${st.shadowAlpha})`,
    `0px 0px ${st.ambientBlur}px rgba(0,0,0,${st.ambientAlpha})`,
    `0px 2px ${Math.round(st.ambientBlur * 1.7)}px rgba(0,0,0,${(st.ambientAlpha * 0.65).toFixed(2)})`,
    `0 0 ${Math.round(st.glow * glowBoost)}px ${css(glowRgb, g1)}`,
    `0 0 ${Math.round(st.glow2 * glowBoost)}px ${css(glowRgb, g2)}`,
    `0 0 ${Math.round(st.glow2 * 1.9 * glowBoost)}px ${css(glowRgb, g3)}`,
  ];

  // For white-stroked emphasis words, give the back layer a matching stroke width so shadow/glow hugs the full outer silhouette
  const stroke = outline ? `${st.strokeWidth}px ${css(glowRgb, 0.9)}` : (st.edge > 0 ? `${st.edge * 2}px rgba(0,0,0,0.85)` : undefined);
  return {
    ...base(st, col, italic),
    color: outline ? col : (white ? '#ffffff' : col),
    WebkitTextStroke: stroke,
    textShadow: shadows.join(', '),
    filter: white
      ? `drop-shadow(0 0 10px rgba(255,255,255,0.32))`
      : `drop-shadow(0 0 ${Math.round(14 * glowBoost)}px ${css(glowRgb, 0.48)})`,
  };
};

// Fill layer: AE S_Gradient vertical top-to-bottom (pale highlight top -> rich saturated colour bottom),
// OR crisp red/accent fill for white-stroked emphasis words
export const fillStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  if (outline) {
    // Rich translucent-feeling red/accent interior (matches deagzzzshorts "NO WAY" / "MADE THIS WAFFLE")
    const topC = mix(rgbc, [255, 190, 190], 0.14);
    const botC = mix(rgbc, [0, 0, 0], 0.10);
    return {
      ...base(st, col, italic),
      color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
      backgroundImage: `linear-gradient(180deg, ${css(topC)} 0%, ${css(rgbc)} 50%, ${css(botC)} 100%)`,
    };
  }
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], st.letterLight);
  const deep = white ? [236, 238, 244] : mix(rgbc, [0, 0, 0], 0.04);
  return {
    ...base(st, col, italic),
    color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
    backgroundImage: `linear-gradient(${st.letterAngle}deg, ${css(lite)} 0%, ${css(rgbc)} 45%, ${css(deep)} 100%)`,
  };
};

// Crisp white stroke-over-fill layer for AE "Stroke Over Fill = 4 px" emphasis words
const strokeOverStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  if (!outline) {
    return {...base(st, 'transparent', italic), color: 'transparent'};
  }
  return {
    ...base(st, 'transparent', italic),
    color: 'transparent',
    WebkitTextStroke: `${st.strokeWidth}px #ffffff`,
    filter: 'drop-shadow(0 0 3px rgba(255,255,255,0.65))',
  };
};

// Optional moving white highlight band (legacy / disabled by default when st.shine === 0)
export const shineMask = (t: number, st: XSStyle = XS_DEFAULT, seed = 0): React.CSSProperties => {
  const w = st.shineWidth * 50;
  const m = `linear-gradient(90deg, transparent ${50 - w}%, rgba(0,0,0,${st.shine}) 50%, transparent ${50 + w}%)`;
  const x = (t * st.shineSpeed + seed * 137) % st.shinePeriod;
  const sz = `${st.shinePeriod}px 100%`;
  return {
    WebkitMaskImage: m, maskImage: m, WebkitMaskSize: sz, maskSize: sz, WebkitMaskRepeat: 'repeat-x', maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`, maskPosition: `${x.toFixed(1)}px 0`,
  };
};

export type Glyph = {t: string; c: string; o: number; b?: number; italic?: boolean; outline?: boolean};

const wordSpan = (g: Glyph, i: number, styleFn: (c: string, it: boolean, out: boolean) => React.CSSProperties, lineItalic: boolean) => {
  const blurFilter = g.b && g.b > 0.1 ? `blur(${g.b.toFixed(1)}px)` : undefined;
  const s = styleFn(g.c, lineItalic || Boolean(g.italic), Boolean(g.outline));
  const combinedFilter = [s.filter, blurFilter].filter(Boolean).join(' ') || undefined;
  return (
    <span key={i} style={{...s, opacity: g.o, filter: combinedFilter, display: 'inline-block'}}>
      {g.t}
    </span>
  );
};

// Fit: scale a line down if it would come within 64 px of frame edges (with room for subtle float/scale)
export const lineFit = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap, safety = 1.07) => {
  const wid = words.reduce((a, t) => a + measureText({text: t, fontFamily: st.family, fontWeight: String(st.weight), fontSize: st.size, letterSpacing: `${st.tracking}em`}).width, 0)
    + Math.max(0, words.length - 1) * g * st.size + st.strokeWidth * 2 + st.dx + 12;
  return Math.min(1, (1080 - 128) / safety / Math.max(1, wid));
};

export const XSLine: React.FC<{
  gs: Glyph[]; t: number; st?: XSStyle; gap?: number; seed?: number;
  fitOverride?: number; italic?: boolean; hueDeg?: number;
}> = ({gs, t, st = XS_DEFAULT, gap, seed = 0, fitOverride, italic = false, hueDeg = 0}) => {
  const g = gap ?? st.gap;
  const fit = fitOverride ?? lineFit(gs.map((x) => x.t), st, g);
  const row: React.CSSProperties = {display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: `${g}em`, fontSize: st.size * fit};
  const over: React.CSSProperties = {...row, position: 'absolute', left: 0, top: 0, width: '100%'};
  const hasOutline = gs.some((x) => x.outline || parseToken(x.c, st).outline);
  const shade = st.shade > 0 ? `linear-gradient(180deg, transparent 50%, rgba(0,0,0,${st.shade}) 100%)` : undefined;
  const shineW = (c: string, it: boolean): React.CSSProperties => ({
    ...base(st, '#fff', it),
    color: isWhite(parseToken(c, st).col) ? 'rgba(255,255,255,0)' : '#fff',
  });
  return (
    <div style={{position: 'relative', filter: Math.abs(hueDeg) > 0.5 ? `hue-rotate(${hueDeg.toFixed(1)}deg)` : undefined}}>
      <div style={row}>{gs.map((x, i) => wordSpan(x, i, (c, it, out) => backStyle(c, st, it, out), italic))}</div>
      <div style={over}>{gs.map((x, i) => wordSpan(x, i, (c, it, out) => fillStyle(c, st, it, out), italic))}</div>
      {hasOutline && <div style={over}>{gs.map((x, i) => wordSpan(x, i, (c, it, out) => strokeOverStyle(c, st, it, out), italic))}</div>}
      {shade && <div style={{...over, WebkitMaskImage: shade, maskImage: shade}}>{gs.map((x, i) => wordSpan(x, i, (_c, it) => base(st, '#000', it), italic))}</div>}
      {st.shine > 0 && <div style={{...over, ...shineMask(t, st, seed)}}>{gs.map((x, i) => wordSpan(x, i, (c, it) => shineW(c, it), italic))}</div>}
    </div>
  );
};

// fonts: LEMON MILK (Bold + BoldItalic locked to exact OTF faces) + Montserrat fallback
export const xsFontFaces = [
  ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '100 900', 'normal'], ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '100 900', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '700', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '700', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Medium.otf', '500', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-MediumItalic.otf', '500', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Regular.otf', '400', 'normal'],
  ['Montserrat', 'fonts/montserrat-var-normal.woff2', '100 900', 'normal'], ['Montserrat', 'fonts/montserrat-var-italic.woff2', '100 900', 'italic'],
] as const;
