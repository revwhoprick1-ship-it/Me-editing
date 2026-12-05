// VVER1: exact replica of the "his students had other plans" edit, applied to new footage.
// 1080x1920 (9:16, YouTube Shorts). Data: tools/vver1/build.py -> src/vver1/<name>.json. Spec: analysis/VVER1_STYLE.md
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Easing, Freeze, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {measureText} from '@remotion/layout-utils';
import robot60 from './robot60.json';
import walter from './walter.json';
import reveal from './reveal.json';
import body from './body.json';
import rrnarr from './rrnarr.json';
import hernarr from './hernarr.json';
import rr3 from './rr3.json';
import k1 from './k1.json';
import k2 from './k2.json';
import k3 from './k3.json';
import k4 from './k4.json';
import k5 from './k5.json';
import w1 from './w1.json';
import w2 from './w2.json';
import w3 from './w3.json';
import w4 from './w4.json';
import w5 from './w5.json';
import x1 from './x1.json';
import x2 from './x2.json';
import x3 from './x3.json';
import x4 from './x4.json';
import x5 from './x5.json';
import l1 from './l1.json';
import l2 from './l2.json';
import l3 from './l3.json';
import l4 from './l4.json';
import l5 from './l5.json';


export const W = 1080, H = 1920;
const bh = (d: {square?: boolean; wide?: boolean}) => (d.wide ? 608 : 1080); // picture-box height for the barred layouts
let BHH = 1080;
const FONT = 'Montserrat';
const fontsReady = loadFont({family: FONT, url: staticFile('fonts/montserrat-var-normal.woff2'), weight: '100 900'});
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Shot = {f0: number; n: number; zoom?: number[]; rot?: number[]; ease?: string; duck?: boolean; look?: 'butthen' | 'payoff' | 'final'};
type Part = [string, string];
type Ev = {kind: string; f0: number; f1: number; label?: string; parts?: Part[]; rows?: Part[][]; y?: number; size?: number; text?: string; color?: string; src?: string; vol?: number; emoji?: string};
export type VData = {name: string; fps: number; subs: {f0: number; f1: number; words: {t: string; f: number}[]}[]; frames: number; shots: Shot[]; cam: number[]; face: (number[] | null)[]; events: Ev[]; music: {src: string; drop_src: number; vol: number; vol_after: number}; square?: boolean; wide?: boolean; hook?: string[]};
export const PROJECTS: Record<string, VData> = {robot60: robot60 as unknown as VData, walter: walter as unknown as VData, reveal: reveal as unknown as VData, body: body as unknown as VData, rrnarr: rrnarr as unknown as VData, hernarr: hernarr as unknown as VData, rr3: rr3 as unknown as VData, k1: k1 as unknown as VData, k2: k2 as unknown as VData, k3: k3 as unknown as VData, k4: k4 as unknown as VData, k5: k5 as unknown as VData, w1: w1 as unknown as VData, w2: w2 as unknown as VData, w3: w3 as unknown as VData, w4: w4 as unknown as VData, w5: w5 as unknown as VData, x1: x1 as unknown as VData, x2: x2 as unknown as VData, x3: x3 as unknown as VData, x4: x4 as unknown as VData, x5: x5 as unknown as VData, l1: l1 as unknown as VData, l2: l2 as unknown as VData, l3: l3 as unknown as VData, l4: l4 as unknown as VData, l5: l5 as unknown as VData};

const COL: Record<string, string> = {red: '#FF2D2D', green: '#2BFF4F', yellow: '#FFD400', cyan: '#2FE5FF', pink: '#FF4DF0', white: '#FFFFFF'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const shotAt = (d: VData, f: number) => d.shots.find((s) => f >= s.f0 && f < s.f0 + s.n) ?? d.shots[d.shots.length - 1];

// ---------- camera ----------
const K = H / 1080; // fully vertical: picture fills the whole 1080x1920 frame; crop follows the face
const viewAt = (d: VData, f: number) => {
  const fi = Math.max(0, Math.min(d.frames - 1, f)); const s = shotAt(d, fi);
  const t = (fi - s.f0) / Math.max(1, s.n - 1);
  const e = s.ease === 'linear' ? t : Easing.out(Easing.cubic)(t);
  let z = s.zoom ? interpolate(e, [0, 1], s.zoom) : 1;
  const rot = s.rot ? interpolate(e, [0, 1], s.rot) : 0;
  if (s.look === 'final') z = interpolate(t, [0, 1], [1.08, 1.14]);
  const r = Math.abs(rot) * Math.PI / 180; z *= Math.cos(r) + (H / W) * Math.sin(r); // cover the corners when rotated
  const k = (d.wide ? W / 1920 : d.square ? 1 : K) * z, w = 1920 * k, h = 1080 * k; // square: 1080x1080 picture centred, black bars
  const left = Math.min(0, Math.max(W - w, W / 2 - d.cam[fi] * k)); const top = (H - h) / 2;
  return {k, w, h, left, top, rot};
};
const faceAt = (d: VData, f: number) => {
  const fi = Math.max(0, Math.min(d.frames - 1, f)); const b = d.face[fi]; if (!b) return null; const v = viewAt(d, fi);
  return {x: v.left + b[0] * v.k, y: v.top + b[1] * v.k, w: b[2] * v.k, h: b[3] * v.k};
};

const Picture: React.FC<{d: VData}> = ({d}) => {
  const f = useCurrentFrame(); const v = viewAt(d, f); const s = shotAt(d, f); const src = staticFile(`vver1/${d.name}.mp4`);
  const pay = d.shots.find((x) => x.look === 'payoff');
  // whip into the payoff: [-1] blurred, [0..1] grey vertical streaks, [2..5] new shot blur decaying
  const wf = pay ? f - pay.f0 : 99;
  const blur = wf === -1 ? 18 : wf === 0 || wf === 1 ? 60 : wf >= 2 && wf <= 5 ? [36, 22, 10, 4][wf - 2] : 0;
  const grey = wf >= -1 && wf <= 2 ? 0.85 : 0;
  const bt = s.look === 'butthen';
  const fin = s.look === 'final';
  const filt = [blur ? `url(#vb${blur})` : '', grey ? `grayscale(${grey}) brightness(1.15)` : '', bt ? 'brightness(0.42) saturate(0.6) contrast(1.1)' : '',
    fin ? 'sepia(0.35) saturate(0.75) brightness(1.08) contrast(0.92) blur(1.2px)' : ''].join(' ').trim();
  const layer = (style: React.CSSProperties, node: React.ReactNode) => (
    <div style={{position: 'absolute', left: v.left, top: v.top, width: v.w, height: v.h, transform: `rotate(${v.rot}deg)`, transformOrigin: `${W / 2 - v.left}px ${H / 2 - v.top}px`, ...style}}>{node}</div>
  );
  const vid = <OffthreadVideo src={src} muted style={{width: '100%', height: '100%'}} />;
  const fs = d.shots.find((x) => x.look === 'final');
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden', clipPath: d.square ? `inset(${(H - bh(d)) / 2}px 0px ${(H - bh(d)) / 2}px 0px)` : undefined}}>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        {[4, 10, 18, 22, 36, 60].map((b) => <filter key={b} id={`vb${b}`} x="0" y="-20%" width="100%" height="140%"><feGaussianBlur stdDeviation={`0 ${b}`} /></filter>)}
      </svg>
{layer({filter: filt || undefined}, vid)}
      {/* BUT THEN: cold blue bloom over the darkened frame */}
      {bt && layer({filter: 'blur(22px) brightness(1.7) saturate(0)', mixBlendMode: 'screen', opacity: 0.55}, vid)}
      {bt && <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 60% at 50% 45%, rgba(30,110,255,0.35), rgba(5,20,70,0.55) 70%, rgba(0,5,30,0.7))', mixBlendMode: 'normal'}} />}
      {/* final: 4-frame double-exposure dissolve from the payoff shot */}
      {fs && f >= fs.f0 && f < fs.f0 + 4 && (() => { const pv = viewAt(d, fs.f0 - 1); return (
        <div style={{position: 'absolute', left: pv.left, top: pv.top, width: pv.w, height: pv.h, opacity: interpolate(f - fs.f0, [0, 4], [0.65, 0], clamp)}}>
          <Freeze frame={fs.f0 - 1}>{vid}</Freeze>
        </div>); })()}
    </AbsoluteFill>
  );
};

// ---------- text ----------
const MAXW = 1000;
const mw = (text: string, size: number) => measureText({text, fontFamily: FONT, fontWeight: '800', fontSize: size, letterSpacing: `${size * 0.02}px`}).width;
let TS = 1; // text scale: 1 = full vertical, 0.68 = square layout
const fitSize = (texts: string[], base0: number) => { const base = Math.round(base0 * TS); return Math.min(base, ...texts.map((t) => Math.floor(base * Math.min(1, MAXW / mw(t, base))))); };
const shade = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16); const f = (c: number) => Math.max(0, Math.min(255, Math.round(c * k)));
  return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`;
};
const baseFont = (size: number): React.CSSProperties => ({fontFamily: FONT, fontWeight: 800, fontSize: size, letterSpacing: size * 0.02, textTransform: 'uppercase', whiteSpace: 'pre', lineHeight: 1.08});
// Reference text = bevel + grain: lighter top edge, dark bottom rim, top-to-bottom shade, fine noise; glow/shadow on a layer behind
const Txt: React.FC<{t: string; col: string; size: number; bold?: boolean}> = ({t, col, size, bold}) => {
  const c = COL[col] ?? '#fff'; const white = col === 'white'; const fr = useCurrentFrame();
  const sweep = ((fr % 36) / 36) * 260 - 80; // light band travels left -> right every 1.5 s
  const back: React.CSSProperties = white
    ? {...baseFont(size), color: '#000', WebkitTextStroke: `${size * 0.045}px #000`, textShadow: `0 0 ${size * 0.1}px rgba(255,255,255,0.95), 0 0 ${size * 0.28}px rgba(255,255,255,0.7), 0 0 ${size * 0.55}px rgba(255,255,255,0.4), 0 ${size * 0.07}px ${size * 0.03}px #000, 0 ${size * 0.11}px ${size * 0.18}px rgba(0,0,0,0.9)`}
    : {...baseFont(size), color: c, WebkitTextStroke: `${size * 0.035}px #000`, textShadow: `0 0 ${size * 0.12}px ${c}, 0 0 ${size * 0.3}px ${c}, 0 0 ${size * 0.6}px ${c}DD, 0 0 ${size * 1.0}px ${c}88, 0 ${size * 0.07}px ${size * 0.03}px #000, 0 ${size * 0.11}px ${size * 0.18}px rgba(0,0,0,0.9)`};
  const grad = white ? 'linear-gradient(180deg,#ffffff 0%,#ffffff 65%,#ededed 100%)' : `linear-gradient(180deg,${shade(c, 1.25)} 0%,${c} 50%,${shade(c, 0.8)} 100%)`;
  const shine = `linear-gradient(105deg, rgba(255,255,255,0) ${sweep - 18}%, rgba(255,255,255,${white ? 0.55 : 0.75}) ${sweep}%, rgba(255,255,255,0) ${sweep + 18}%)`;
  const front: React.CSSProperties = {...baseFont(size), ...(bold ? {fontWeight: 900} : {}), position: 'absolute', left: 0, top: 0, color: 'transparent', backgroundImage: `${shine}, ${grad}`,
    WebkitBackgroundClip: 'text', backgroundClip: 'text', filter: 'url(#vver1bevel)'};
  if (bold) back.fontWeight = 900;
  return <span style={{position: 'relative', display: 'inline-block'}}><span style={back}>{t}</span><span style={front}>{t}</span></span>;
};
export const TextFX: React.FC = () => (
  <svg width={0} height={0} style={{position: 'absolute'}}>
    <filter id="vver1bevel" x="-5%" y="-25%" width="110%" height="150%" colorInterpolationFilters="sRGB">
      <feGaussianBlur in="SourceAlpha" stdDeviation="1.8" result="blur" />
      <feSpecularLighting in="blur" surfaceScale="5" specularConstant="1.35" specularExponent="14" lightingColor="#ffffff" result="spec">
        <feDistantLight azimuth="270" elevation="48" />
      </feSpecularLighting>
      <feComposite in="spec" in2="SourceAlpha" operator="in" result="specIn" />
      <feColorMatrix in="specIn" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.55 0" result="hi" />
      <feOffset in="SourceAlpha" dy="-4" result="up" />
      <feComposite in="SourceAlpha" in2="up" operator="out" result="rim" />
      <feGaussianBlur in="rim" stdDeviation="0.8" result="rimb" />
      <feFlood floodColor="#000" floodOpacity="0.3" />
      <feComposite in2="rimb" operator="in" result="dark" />
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" result="noise" />
      <feColorMatrix in="noise" type="matrix" values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 -1.6 1.2" result="gr" />
      <feComposite in="gr" in2="SourceAlpha" operator="in" result="grain" />
      <feColorMatrix in="grain" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.07 0" result="grainA" />
      <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="grainA" /><feMergeNode in="dark" /><feMergeNode in="hi" /></feMerge>
    </filter>
  </svg>
);
const wordStyle = (col: string, size: number): React.CSSProperties => ({...baseFont(size), color: COL[col] ?? '#fff'});
const Line: React.FC<{parts: Part[]; size: number; shown?: number}> = ({parts, size, shown = 1e9}) => {
  let used = 0;
  return <div style={{whiteSpace: 'nowrap'}}>{parts.map(([t, c], i) => {
    const txt = (i > 0 ? ' ' : '') + t; const vis = Math.max(0, Math.min(txt.length, shown - used)); used += txt.length;
    return <React.Fragment key={i}>{vis > 0 && <Txt t={txt.slice(0, vis)} col={c} size={size} />}<span style={{...wordStyle(c, size), opacity: 0}}>{txt.slice(vis)}</span></React.Fragment>;
  })}</div>;
};

// ---------- smart text placement ----------
// Every text block tries its preferred positions in order and takes the first one that doesn't cover the tracked face
// (checked every 3 frames over its whole time on screen) or another text block that is on screen at the same time.
type Rect = {y0: number; y1: number};
const faceRects = (d: VData, f0: number, f1: number): Rect[] => {
  const out: Rect[] = [];
  for (let f = f0; f < f1; f += 3) { const b = faceAt(d, f) ?? {x: W / 2, y: H * 0.45, w: 600, h: 700}; // no detection: assume a face mid-frame
    out.push({y0: b.y - b.h * 0.32, y1: b.y + b.h * 0.02}, {y0: b.y + b.h * 0.12, y1: b.y + b.h * 0.4}); } // eyes band, mouth band
  return out;
};
const placeTop = (d: VData, f0: number, f1: number, h: number, prefs: number[], also: Rect[] = []) => {
  const fr = faceRects(d, f0, f1); const ov = (top: number, r: Rect) => Math.max(0, Math.min(top + h, r.y1) - Math.max(top, r.y0));
  const cost = (top: number) => fr.reduce((c, r) => c + ov(top, r), 0) / Math.max(1, fr.length) + also.reduce((c, r) => c + 10 * ov(top, r), 0);
  // square: everything stays inside the 1080x1080 picture (top bar = hook, bottom bar = empty)
  const minTop = d.square ? (H - bh(d)) / 2 + 24 : 40; const maxTop = d.square ? (H + bh(d)) / 2 - 24 - h : H - 230 - h;
  const ok = prefs.map((p) => Math.max(minTop, Math.min(maxTop, p)));
  return ok.find((t) => cost(t) === 0) ?? ok.reduce((a, b) => (cost(b) < cost(a) ? b : a));
};
const capBox = (d: VData, e: Ev) => {
  const lineText = e.parts!.map((p) => p[0]).join(' ');
  const size = fitSize([lineText], 84); const ls = fitSize([e.label ?? ''], Math.round(size * 0.85));
  const h = (e.label ? ls * 1.08 : 0) + size * 1.12;
  const ref = H * (e.y ?? 0.52) - size * 0.55 - (e.label ? ls * 1.08 : 0);
  const top = placeTop(d, e.f0, e.f1, h, [ref, 150, H * 0.66, H * 0.8]);
  return {size, ls, h, top};
};
const typeBox = (d: VData, e: Ev) => {
  const rowText = e.rows!.map((r) => r.map((p) => p[0]).join(' ')); const size = fitSize(rowText, e.size ?? 90);
  const h = rowText.length * size * 1.12; const top = placeTop(d, e.f0, e.f1, h, [H * (e.y ?? 0.5), H * 0.66, 150, H * 0.8]);
  return {size, h, top};
};
const textRectsAt = (d: VData, f0: number, f1: number): Rect[] => d.events.filter((e) => (e.kind === 'caption' || e.kind === 'type' || e.kind === 'arrow' || e.kind === 'label' || e.kind === 'pop') && e.f0 < f1 && e.f1 > f0)
  .map((e) => {
    if (e.kind === 'arrow') { if (d.square) return {y0: -1, y1: -1}; const g = arrowGeom(d, e.f0 + 3); return {y0: g.top - 30, y1: g.top + g.h + 30}; }
    if (e.kind === 'label' || e.kind === 'pop') { const y = headY(d, e, e.f0 + 3); return {y0: y - 30, y1: y + 130}; }
    const b = e.kind === 'caption' ? capBox(d, e) : typeBox(d, e); return {y0: b.top - 20, y1: b.top + b.h + 20};
  });

// caption: speaker label + one line, block centred at 52 % height, 3-frame fade/blur in, hard cut out
const Caption: React.FC<{d: VData; e: Ev}> = ({d, e}) => {
  const f = useCurrentFrame();
  const {size, ls, top} = capBox(d, e);
  const a = interpolate(f, [0, 3], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', left: 0, width: W, top, textAlign: 'center', opacity: a, filter: `blur(${(1 - a) * 5}px)`}}>
      {e.label && <div style={{lineHeight: 1.05}}><Txt t={e.label} col="white" size={ls} bold /></div>}
      <Line parts={e.parts!} size={size} />
    </div>
  );
};

// typewriter: ~44 characters per second (reference rate)
const Typewriter: React.FC<{d: VData; e: Ev; fps: number}> = ({d, e, fps}) => {
  const f = useCurrentFrame(); const rows = e.rows!;
  const rowText = rows.map((r) => r.map((p) => p[0]).join(' '));
  const {size, top} = typeBox(d, e);
  const shown = Math.floor(f * ((e as {cps?: number}).cps ?? 44) / fps) + 1; let used = 0;
  return (
    <div style={{position: 'absolute', left: 0, width: W, top, textAlign: 'center'}}>
      {rows.map((r, i) => { const s0 = used; used += rowText[i].length; return <Line key={i} parts={r} size={size} shown={shown - s0} />; })}
    </div>
  );
};
export const titleTop = (d: VData) => { const t = d.events.find((x) => x.kind === 'type'); return t ? typeBox(d, t).top : H * 0.6; };

// the reference's own red curved arrow (cut out of the reference -> public/vver1/arrow.png), revealed tail-first, tip at the tracked face
const ARW = 342, ARH = 364; // png size; tip at (0.86, 0.11), tail at (0.10, 1.0)
const arrowGeom = (d: VData, f: number) => {
  const face = faceAt(d, f) ?? {x: W * 0.55, y: H * 0.36, w: 300, h: 380};
  const tip = {x: Math.min(W - 60, face.x - face.w * 0.3), y: face.y + face.h * 0.05};
  const tailY = titleTop(d) + 40;
  const sc = d.wide ? Math.max(0.3, Math.min(0.45, (tailY - tip.y) / (ARH * 0.89))) : d.square ? Math.max(0.45, Math.min(0.75, (tailY - tip.y) / (ARH * 0.89))) : Math.max(0.8, Math.min(1.9, (tailY - tip.y) / (ARH * 0.89)));
  const w = ARW * sc, h = ARH * sc;
  const tx = Math.max(30 + 0.86 * w, tip.x); // keep the whole arrow on screen
  return {w, h, left: tx - 0.86 * w, top: tip.y - 0.11 * h};
};
const Arrow: React.FC<{d: VData; e: Ev}> = ({d, e}) => {
  const f = useCurrentFrame(); const {w, h, left, top} = arrowGeom(d, e.f0 + f);
  const p = interpolate(f, [0, 5], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  return <Img src={staticFile('vver1/arrow.png')} style={{position: 'absolute', left, top, width: w, height: h,
    clipPath: `inset(${(1 - p) * 100}% 0 0 0)`, filter: 'drop-shadow(0 6px 8px rgba(0,0,0,0.45))'}} />;
};

const headY = (d: VData, e: Ev, f: number) => {
  const face = faceAt(d, f) ?? {x: W / 2, y: H * 0.36, w: 300, h: 380}; const size = Math.round((e.kind === 'pop' ? 96 : 72) * TS);
  const lo = d.square ? (H - bh(d)) / 2 + 20 : H * 0.1;
  return e.kind === 'pop' ? Math.max(lo, face.y - face.h * 0.42 - size * 0.5) : Math.max(lo, face.y - face.h * 0.75 - size * 1.1);
};
const HeadText: React.FC<{d: VData; e: Ev; mode: 'pop' | 'label'}> = ({d, e, mode}) => {
  const f = useCurrentFrame(); const face = faceAt(d, e.f0 + f) ?? {x: W / 2, y: H * 0.36, w: 300, h: 380};
  const size = mode === 'pop' ? Math.round(96 * TS) : fitSize([e.text!], 72);
  const sc = interpolate(f, [0, 2, 4], [0.4, 1.15, 1], clamp);
  const half = mw(e.text!, size) / 2; const x = Math.max(half + 30, Math.min(W - half - 30, face.x));
  const y = headY(d, e, e.f0 + f);
  return <div style={{position: 'absolute', left: x - half - 30, width: half * 2 + 60, top: y, textAlign: 'center', transform: `scale(${sc})`}}><Txt t={e.text!} col={e.color!} size={size} /></div>;
};

const Flash: React.FC<{color: string; n: number}> = ({color, n}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: color, mixBlendMode: 'screen', opacity: interpolate(f, [0, n], [0.95, 0], {...clamp, easing: Easing.out(Easing.quad)})}} />;
};
const Overlay: React.FC<{e: Ev}> = ({e}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const s = interpolate(f, [0, 3, n], [0.75, 1, 1.06], clamp); const o = interpolate(f, [0, 2, n - 7, n], [0, 0.55, 0.45, 0], clamp);
  const sz = BHH < 700 ? 380 : 660; const cy = BHH < 700 ? H / 2 : H * 0.46;
  return <Img src={staticFile(`vver1/emoji-${e.emoji}.svg`)} style={{position: 'absolute', left: W / 2 - sz / 2, top: cy - sz / 2, width: sz, height: sz, opacity: o, transform: `scale(${s})`}} />;
};

// auto subtitles: 1-3 words, white bevel text, spoken word yellow, lower third, cleared as soon as speech stops
const Subtitle: React.FC<{d: VData; sub: VData['subs'][number]}> = ({d, sub}) => {
  const f = useCurrentFrame() + sub.f0;
  const size = fitSize([sub.words.map((w) => w.t).join(' ')], 66);
  const top = placeTop(d, sub.f0, sub.f1, size * 1.15, d.square ? [(H + bh(d)) / 2 - 24 - size * 1.15, H * 0.68, H * 0.6, H * 0.25] : [H * 0.7, H * 0.79, 160, H * 0.6], textRectsAt(d, sub.f0, sub.f1));
  return (
    <div style={{position: 'absolute', left: 0, width: W, top, textAlign: 'center'}}>
      <div style={{whiteSpace: 'nowrap'}}>{sub.words.map((w, i) => {
        const active = f >= w.f && (i === sub.words.length - 1 || f < sub.words[i + 1].f);
        return <React.Fragment key={i}>{i > 0 && <span style={wordStyle('white', size)}> </span>}<Txt t={w.t} col={active ? 'yellow' : 'white'} size={size} /></React.Fragment>;
      })}</div>
    </div>
  );
};

// square layout: persistent hook text in the top black bar
const Hook: React.FC<{rows: string[]}> = ({rows}) => {
  const bar = (H - BHH) / 2; const size = Math.min(76, ...rows.map((r) => Math.floor(76 * Math.min(1, 990 / mw(r, 76)))));
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: bar / 2 - rows.length * size * 0.62, textAlign: 'center'}}>
      {rows.map((r, i) => <div key={i} style={{fontFamily: FONT, fontWeight: 800, fontSize: size, lineHeight: 1.22, color: '#fff', textShadow: '0 2px 6px rgba(0,0,0,0.6)'}}>{r}</div>)}
    </div>
  );
};

export const VVER1: React.FC<{project: string; square?: boolean; wide?: boolean; hook?: string[]}> = ({project, square, wide, hook}) => {
  const ok = useFonts(); const d0 = PROJECTS[project]; const sq = square || wide; const d = sq ? {...d0, square: sq, wide, hook} : d0; TS = wide ? 0.55 : square ? 0.68 : 1; BHH = bh(d);
  if (!ok) return <AbsoluteFill style={{background: '#000'}} />;
  const pay = d.shots.find((x) => x.look === 'payoff');
  const dropAt = pay ? pay.f0 : d.frames;
  const musicFrom = Math.max(0, Math.round(d.music.drop_src * d.fps) - dropAt);
  const loudShot = (f: number) => { const s = shotAt(d, f); return !!s.duck || s.look === 'butthen'; };
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <TextFX />
      {d.square && d.hook && <Hook rows={d.hook} />}
      <Picture d={d} />
      {d.subs.filter((x) => !d.events.some((e) => e.kind === 'caption' && (e as Ev & {dialogue?: boolean}).dialogue && x.f0 < e.f1 && x.f1 > e.f0)).map((x, i) => <Sequence key={`sub${i}`} from={x.f0} durationInFrames={x.f1 - x.f0} layout="none"><Subtitle d={d} sub={x} /></Sequence>)}
      {d.events.map((e, i) => {
        const n = e.f1 - e.f0; const at = Math.max(0, e.f0);
        switch (e.kind) {
          case 'caption': return <Sequence key={i} from={at} durationInFrames={n} layout="none"><Caption d={d} e={e} /></Sequence>;
          case 'type': return <Sequence key={i} from={at} durationInFrames={n} layout="none"><Typewriter d={d} e={e} fps={d.fps} /></Sequence>;
          case 'arrow': return <Sequence key={i} from={at} durationInFrames={n} layout="none"><Arrow d={d} e={e} /></Sequence>;
          case 'pop': return <Sequence key={i} from={at} durationInFrames={n} layout="none"><HeadText d={d} e={e} mode="pop" /></Sequence>;
          case 'label': return <Sequence key={i} from={at} durationInFrames={n} layout="none"><HeadText d={d} e={e} mode="label" /></Sequence>;
          case 'flash': return <Sequence key={i} from={at} durationInFrames={n}><AbsoluteFill style={{clipPath: d.square ? `inset(${(H - bh(d)) / 2}px 0px ${(H - bh(d)) / 2}px 0px)` : undefined}}><Flash color={e.color!} n={n} /></AbsoluteFill></Sequence>;
          case 'overlay': return <Sequence key={i} from={at} durationInFrames={n}><Overlay e={e} /></Sequence>;
          case 'sfx': return <Sequence key={i} from={at} durationInFrames={n}><Audio src={staticFile(`vver1/${e.src}`)} volume={e.vol} /></Sequence>;
          default: return null;
        }
      })}
      <Audio src={staticFile(`vver1/${d.name}.mp4`)} volume={(f) => { const s = shotAt(d, f) as Shot & {mute?: boolean}; return s.mute ? 0 : s.duck ? 0.18 : 1; }} />
      <Audio src={staticFile(`vver1/${d.music.src.split('/').pop()}`)} trimBefore={musicFrom}
        volume={(f) => (f >= dropAt ? d.music.vol_after : d.music.vol * (loudShot(f) ? 1.7 : 1))} />
    </AbsoluteFill>
  );
};
