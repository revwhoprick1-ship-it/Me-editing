// xstariix caption look (LEMON MILK), built as stacked layers like the refs (measured at 480x640 in the text lab):
//   1 back  : wide own-colour glow + dark drop shadow + thin dark edge in a darker shade of the fill
//   2 fill  : flat colour
//   3 shade : slight darkening toward the bottom of the letters
//   4 shine : soft white patches drifting through the fill (After Effects animated gradient look)
import React from 'react';
import {measureText} from '@remotion/layout-utils';

export type XSStyle = {
  family: string; size: number; weight: number; tracking: number; gap: number;
  edge: number; edgeDark: number;                      // dark edge width (px, visible outside the glyph) and how dark (0 = black)
  dx: number; dy: number; blur: number; shadowAlpha: number;
  glow: number; glowAlpha: number; glow2: number; glow2Alpha: number;
  shade: number;                                       // bottom darkening (alpha)
  shine: number; shinePeriod: number; shineWidth: number; shineSpeed: number;  // moving white band: alpha, repeat (px), band width (fraction), px/s
  letterLight: number; letterAngle: number;           // per-letter gradient: how pale the left side gets, direction
  colors: Record<string, string>;
};
export const XS_DEFAULT: XSStyle = {
  family: 'LemonMilkBold', size: 53, weight: 700, tracking: 0.075, gap: 0.42,
  edge: 1.0, edgeDark: 0.3, dx: 3, dy: 4, blur: 4, shadowAlpha: 0.95,
  glow: 18, glowAlpha: 1, glow2: 50, glow2Alpha: 1, shade: 0.12,
  shine: 0.85, shinePeriod: 480, shineWidth: 0.5, shineSpeed: 300, letterLight: 0.72, letterAngle: 100,
  colors: {white: '#ffffff', red: '#ff4048', green: '#72ff62', yellow: '#fff65c', cyan: '#62efff', pink: '#ff6af5'},  // lightened
};
const rgb = (hex: string) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
const colOf = (c: string, st: XSStyle) => st.colors[c] ?? c;
const isWhite = (col: string) => col.toLowerCase() === '#ffffff';

const base = (st: XSStyle, col: string, italic: boolean): React.CSSProperties => ({
  fontFamily: st.family, fontWeight: st.weight, fontSize: '1em', letterSpacing: `${st.tracking}em`, lineHeight: 1.15,
  fontStyle: italic ? 'italic' : 'normal', whiteSpace: 'pre', color: col,
});
const italicFor = (_col: string, _st: XSStyle) => false;   // refs: most captions upright (italic only on some yellow lines)

const mix = (c: number[], w: number[], k: number) => c.map((v, i) => Math.round(v + (w[i] - v) * k));
const css = (c: number[], a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// back layer: thin dark edge + hard 3D extrude to the bottom-right + own-colour glow
export const backStyle = (c: string, st: XSStyle = XS_DEFAULT): React.CSSProperties => {
  const col = colOf(c, st); const rgbc = rgb(col); const white = isWhite(col);
  const dk = white ? [24, 24, 28] : rgbc.map((v) => Math.round(v * st.edgeDark));
  const glowCol = (a: number) => white ? css([255, 255, 255], Math.min(1, a * 0.7)) : css(rgbc, a);
  const red = col === st.colors.red ? 1.5 : 1;
  const ext = [1, 2, 3, 4].map((i) => `${(st.dx * i / 4).toFixed(1)}px ${(st.dy * i / 4).toFixed(1)}px 0 ${css(dk, i < 4 ? 1 : 0.85)}`);
  return {
    ...base(st, col, italicFor(col, st)), color: css(dk), WebkitTextStroke: `${st.edge * 2}px ${css(dk)}`,
    textShadow: [...ext, `${st.dx * 1.3}px ${st.dy * 1.3}px ${st.blur}px ${css(dk, st.shadowAlpha * 0.8)}`,
      `0 0 ${st.glow * red}px ${glowCol(st.glowAlpha)}`, `0 0 ${st.glow2 * red}px ${glowCol(st.glow2Alpha)}`, `0 0 ${st.glow2 * 2.2 * red}px ${glowCol(0.85)}`, `0 0 ${st.glow2 * 3.4 * red}px ${glowCol(0.55)}`].join(', '),
    filter: `drop-shadow(0 0 ${Math.round(16 * red)}px ${glowCol(0.75)}) drop-shadow(0 0 ${Math.round(34 * red)}px ${glowCol(0.55)})`,  // wide haze (text-shadow alone fades out)
  };
};
// fill layer, per letter: pale (towards white) on the letter's left, full colour on its right
export const fillStyle = (c: string, st: XSStyle = XS_DEFAULT): React.CSSProperties => {
  const col = colOf(c, st); const rgbc = rgb(col); const white = isWhite(col);
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], st.letterLight);
  const deep = white ? [214, 214, 220] : mix(rgbc, [0, 0, 0], 0.06);
  return {...base(st, col, italicFor(col, st)), color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
    backgroundImage: `linear-gradient(${st.letterAngle}deg, ${css(lite)} 0%, ${css(rgbc)} 48%, ${css(deep)} 100%)`};
};
// moving white highlight: a soft band repeating every `shinePeriod` px of the line, sliding right
export const shineMask = (t: number, st: XSStyle = XS_DEFAULT, seed = 0): React.CSSProperties => {
  const w = st.shineWidth * 50;   // band = soft peak in the middle of each repeat tile
  const m = `linear-gradient(90deg, transparent ${50 - w}%, rgba(0,0,0,${st.shine}) 50%, transparent ${50 + w}%)`;
  const x = (t * st.shineSpeed + seed * 137) % st.shinePeriod;
  const sz = `${st.shinePeriod}px 100%`;
  return {WebkitMaskImage: m, maskImage: m, WebkitMaskSize: sz, maskSize: sz, WebkitMaskRepeat: 'repeat-x', maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`, maskPosition: `${x.toFixed(1)}px 0`};
};

export type Glyph = {t: string; c: string; o: number};
const chars = (g: Glyph, st: XSStyle, f: (c: string) => React.CSSProperties) =>
  g.t.split('').map((ch, k) => <span key={k} style={{...f(g.c), opacity: g.o}}>{ch}</span>);
// one caption line, all layers stacked with identical layout (letters are separate spans so each has its own gradient)
// fit: scale a line down if it would come within 60 px of the frame edges (captions also grow ~6 %)
export const lineFit = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap) => {
  const wid = words.reduce((a, t) => a + measureText({text: t, fontFamily: st.family, fontWeight: String(st.weight), fontSize: st.size, letterSpacing: `${st.tracking}em`}).width, 0)
    + Math.max(0, words.length - 1) * g * st.size + st.edge * 4 + st.dx;
  return Math.min(1, (1080 - 120) / 1.07 / Math.max(1, wid));
};
export const XSLine: React.FC<{gs: Glyph[]; t: number; st?: XSStyle; gap?: number; seed?: number; fitOverride?: number}> = ({gs, t, st = XS_DEFAULT, gap, seed = 0, fitOverride}) => {
  const g = gap ?? st.gap;
  const fit = fitOverride ?? lineFit(gs.map((x) => x.t), st, g);
  const row: React.CSSProperties = {display: 'flex', justifyContent: 'center', gap: `${g}em`, fontSize: st.size * fit};
  const over: React.CSSProperties = {...row, position: 'absolute', left: 0, top: 0, width: '100%'};
  const shade = `linear-gradient(180deg, transparent 50%, rgba(0,0,0,${st.shade}) 100%)`;
  const word = (g: Glyph, i: number, f: (c: string) => React.CSSProperties) => <span key={i} style={{whiteSpace: 'pre'}}>{chars(g, st, f)}</span>;
  const shineW = (c: string): React.CSSProperties => ({...base(st, '#fff', italicFor(colOf(c, st), st)), color: isWhite(colOf(c, st)) ? 'rgba(255,255,255,0)' : '#fff'});
  return (
    <div style={{position: 'relative'}}>
      <div style={row}>{gs.map((g, i) => word(g, i, (c) => backStyle(c, st)))}</div>
      <div style={over}>{gs.map((g, i) => word(g, i, (c) => fillStyle(c, st)))}</div>
      <div style={{...over, WebkitMaskImage: shade, maskImage: shade}}>{gs.map((g, i) => word(g, i, (c) => ({...base(st, '#000', italicFor(colOf(c, st), st))})))}</div>
      <div style={{...over, ...shineMask(t, st, seed)}}>{gs.map((g, i) => word(g, i, shineW))}</div>
    </div>
  );
};

// fonts: LEMON MILK (the refs' font; marsnev, free for personal use, donationware for commercial) + Montserrat fallback
export const xsFontFaces = [
  ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '100 900', 'normal'], ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '100 900', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '700', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '700', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Medium.otf', '500', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-MediumItalic.otf', '500', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Regular.otf', '400', 'normal'],
  ['Montserrat', 'fonts/montserrat-var-normal.woff2', '100 900', 'normal'], ['Montserrat', 'fonts/montserrat-var-italic.woff2', '100 900', 'italic'],
] as const;
