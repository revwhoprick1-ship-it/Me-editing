// SigmaOhio: frame-by-frame replica of the @deagzzzshorts edit style (Dec 2026). Spec: analysis/SIGMA_OHIO.md
// 1440x1920 @ 60 fps. All data comes from tools/sigma/build.py -> src/sigma/<name>.json + public/sigma/<name>/*.
import React from 'react';
import {AbsoluteFill, Audio, Img, interpolate, OffthreadVideo, Easing, staticFile, useCurrentFrame, random} from 'remotion';

export type SWord = {f: number; x: number; y: number; w: number; h: number; sh: string; gl: string; tx: string};
export type SCap = {f0: number; f1: number; cx: number; cy: number; words: SWord[]; still?: boolean; type?: boolean};
export type SZoom = {f0: number; f1: number; s0: number; s1: number; ox: number; oy: number; ease?: 'out' | 'inout' | 'linear'; blur?: number};
export type SFlash = {f: number; n: number; color: string; op: number; kind?: 'tint' | 'white' | 'black'};
export type SShake = {f: number; n: number; amp: number; freq?: number};
export type SLayer = {end?: boolean; f0: number; f1: number; src: string; x: number; y: number; w: number; h: number; blend?: string; fin?: number; fout?: number; pop?: boolean; scaleFrom?: number};
export type SEnding = {f0: number; f1: number; still: string; s0: number; s1: number; ox: number; oy: number; bloom: {x: number; y: number; r: number; color: string; op: number; fade: number}; dust: number; darkenFrom: number; flashN: number; streak?: boolean};
export type SData = {
  name: string; fps: number; frames: number; width: number; height: number;
  base: string; audio: string;
  zooms: SZoom[]; flashes: SFlash[]; shakes: SShake[];
  caps: SCap[]; layers: SLayer[];
  ending?: SEnding; watermark?: {src: string; x: number; y: number; w: number; h: number};
};

const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

function zoomAt(f: number, zs: SZoom[]) {
  // last zoom whose f0 <= f wins; holds s1 after it ends
  let s = 1, ox = 720, oy = 960, blur = 0;
  for (const z of zs) {
    if (f < z.f0) continue;
    const k = Math.min(1, (f - z.f0) / Math.max(1, z.f1 - z.f0));
    const e = z.ease === 'linear' ? k : z.ease === 'inout' ? easeInOut(k) : easeOut(k);
    s = z.s0 + (z.s1 - z.s0) * e; ox = z.ox; oy = z.oy;
    if (z.blur && k < 1) {
      const k2 = Math.min(1, (f + 1 - z.f0) / Math.max(1, z.f1 - z.f0));
      const e2 = z.ease === 'linear' ? k2 : z.ease === 'inout' ? easeInOut(k2) : easeOut(k2);
      blur = Math.min(z.blur, Math.abs(e2 - e) * Math.abs(z.s1 - z.s0) * 220);
    }
  }
  return {s, ox, oy, blur};
}

function shakeAt(f: number, ss: SShake[]) {
  let x = 0, y = 0, r = 0;
  for (const s of ss) {
    const t = f - s.f;
    if (t < 0 || t >= s.n) continue;
    const decay = Math.pow(1 - t / s.n, 1.6);
    const fr = (s.freq ?? 20) / 60;
    x += s.amp * decay * Math.sin(2 * Math.PI * fr * t + random(`sx${s.f}`) * 6.28);
    y += s.amp * decay * 0.8 * Math.sin(2 * Math.PI * fr * 1.13 * t + random(`sy${s.f}`) * 6.28);
    r += s.amp * decay * 0.02 * Math.sin(2 * Math.PI * fr * 0.7 * t);
  }
  return {x, y, r};
}

// NOTE: no transformed/opacity wrapper around the words: a wrapper is an isolated group and would stop the glow's
// SCREEN blend from reaching the video (black glow bg shows as a dark box). Scale + shake go on every image instead.
// Ending transition, measured on npc f2168-2183: 1 near-white frame with an orange vertical streak, then ~14 frames of
// heavy VERTICAL directional blur on a washed, zoomed freeze (verdict + emoji arrive ~10 f in, blurred too), sharp at ~15 f.
// (ref +2: fully smeared, +6 heavy, +10 still ~30 px, +14 sharp; frame mean 248 -> ~200 -> ~160 = warm white wash)
export const endVB = (t: number) => (t < 1 || t >= 14 ? 0 : 80 * Math.pow(1 - (t - 1) / 13, 0.9));
const endWash = (t: number) => (t < 1 ? 0.97 : t >= 14 ? 0 : 0.7 * (1 - (t - 1) / 13));

const Caption: React.FC<{c: SCap; f: number; dir: string; sx: number; sy: number; vb?: number}> = ({c, f, dir, sx, sy, vb = 0}) => {
  if (f < c.f0 || f > c.f1) return null;
  const t = f - c.f0;
  // group scale 0.85 -> 1.0 ease-out over 45 f, then slow creep (+1.5% / s)
  const s = c.still ? 1 : 0.85 + 0.15 * easeOut(Math.min(1, t / 45)) + Math.max(0, t - 45) * 0.00025;
  const ex = f - (c.f1 - 10);
  const glowOp = ex >= 0 ? Math.max(0, 1 - ex / 3) : 1;
  const fillOp = ex >= 0 ? Math.max(0, 1 - ex / 10) : 1;
  const exBlur = ex >= 0 ? ex * 0.3 : 0;
  return (
    <>
      {c.words.map((w, i) => {
        const wt = f - w.f;
        if (wt < 0) return null;
        const op = interpolate(wt, [0, 4], [0.35, 1], {extrapolateRight: 'clamp'});
        const bl = interpolate(wt, [0, 4], [5, 0], {extrapolateRight: 'clamp'}) + exBlur;
        const st: React.CSSProperties = {position: 'absolute', left: w.x, top: w.y, width: w.w, height: w.h,
          transform: `translate(${sx}px, ${sy}px) scale(${s})`, transformOrigin: `${c.cx - w.x}px ${c.cy - w.y}px`,
          filter: [bl > 0.05 ? `blur(${bl}px)` : '', c.still && vb > 0.3 ? 'url(#sigvb)' : ''].join(' ').trim() || undefined};
        return (
          <React.Fragment key={i}>
            <Img src={staticFile(`${dir}/${w.sh}`)} style={{...st, opacity: op * glowOp}} />
            <Img src={staticFile(`${dir}/${w.gl}`)} style={{...st, opacity: op * glowOp, mixBlendMode: 'screen'}} />
            <Img src={staticFile(`${dir}/${w.tx}`)} style={{...st, opacity: op * fillOp}} />
          </React.Fragment>
        );
      })}
    </>
  );
};

const Layer: React.FC<{l: SLayer; f: number; dir: string; sx: number; sy: number; vb?: number}> = ({l, f, dir, sx, sy, vb = 0}) => {
  if (f < l.f0 || f > l.f1) return null;
  const fin = l.fin ?? 4, fout = l.fout ?? 6;
  const op = Math.min(fin > 0 ? interpolate(f, [l.f0, l.f0 + fin], [0, 1], {extrapolateRight: 'clamp'}) : 1,
    fout > 0 ? interpolate(f, [l.f1 - fout, l.f1], [1, 0], {extrapolateLeft: 'clamp'}) : 1);
  let sc = 1;
  if (l.pop) {
    const t = f - l.f0; // 40% -> 150% -> 90% -> 100% over 15 f
    sc = t < 5 ? interpolate(t, [0, 5], [0.4, 1.5]) : t < 10 ? interpolate(t, [5, 10], [1.5, 0.9]) : interpolate(t, [10, 15], [0.9, 1], {extrapolateRight: 'clamp'});
  } else if (l.scaleFrom) {
    sc = l.scaleFrom + (1 - l.scaleFrom) * easeOut(Math.min(1, (f - l.f0) / 30));
  }
  return <Img src={staticFile(`${dir}/${l.src}`)} style={{position: 'absolute', left: l.x, top: l.y, width: l.w, height: l.h, opacity: op, mixBlendMode: (l.blend as any) ?? 'normal', transform: `translate(${sx}px, ${sy}px) scale(${sc})`, filter: l.end && vb > 0.3 ? 'url(#sigvb)' : undefined}} />;
};

const Ending: React.FC<{e: SEnding; f: number; dir: string}> = ({e, f, dir}) => {
  if (f < e.f0) return null;
  const t = f - e.f0, n = e.f1 - e.f0;
  // punch zoom (fast ease-out over 18 f) then slow push
  const s = t < 18 ? e.s0 + (e.s1 - e.s0) * easeOut(t / 18) : e.s1 * (1 + (t - 18) * 0.0009);
  const bl = e.bloom;
  const bloomOp = bl.op * interpolate(t, [0, 6, bl.fade], [1, 1, 0], {extrapolateRight: 'clamp'});
  const dark = e.darkenFrom > 0 ? interpolate(f, [e.darkenFrom, e.f1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const vb = endVB(t);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{transform: `scale(${s})`, transformOrigin: `${e.ox}px ${e.oy}px`, filter: vb > 0.3 ? 'url(#sigvb)' : undefined}}>
        <Img src={staticFile(`${dir}/${e.still}`)} style={{width: 1440, height: 1920}} />
      </AbsoluteFill>
      <AbsoluteFill style={{mixBlendMode: 'screen', opacity: bloomOp,
        background: `radial-gradient(ellipse ${bl.r}px ${bl.r * 1.15}px at ${bl.x}px ${bl.y}px, ${bl.color} 0%, ${bl.color}aa 35%, transparent 100%)`}} />
      {Array.from({length: e.dust}).map((_, i) => {
        const x0 = random(`dx${i}`) * 1440, y0 = random(`dy${i}`) * 1920, sp = 0.3 + random(`ds${i}`) * 0.9;
        const r = 1.5 + random(`dr${i}`) * 3;
        const x = x0 + Math.sin(t / 40 + i) * 18, y = y0 - t * sp;
        return <div key={i} style={{position: 'absolute', left: x, top: ((y % 1920) + 1920) % 1920, width: r * 2, height: r * 2, borderRadius: r, background: 'white', opacity: 0.55 * (0.5 + 0.5 * Math.sin(t / 9 + i * 1.7)), filter: 'blur(1px)'}} />;
      })}
      <AbsoluteFill style={{background: '#ffe6c8', opacity: endWash(t)}} />
      {e.streak && t < 3 ? (
        <AbsoluteFill style={{opacity: t < 1 ? 1 : 0.5 * (1 - (t - 1) / 2), background: 'radial-gradient(ellipse 150px 640px at 50% 50%, rgba(205,98,45,0.95) 0%, rgba(232,140,80,0.65) 40%, rgba(255,225,200,0) 100%)'}} />
      ) : null}
      <AbsoluteFill style={{background: 'black', opacity: dark}} />
    </AbsoluteFill>
  );
};

export const SigmaOhio: React.FC<{data: SData}> = ({data: d}) => {
  const f = useCurrentFrame();
  const dir = `sigma/${d.name}`;
  const z = zoomAt(f, d.zooms);
  const sh = shakeAt(f, d.shakes);
  const inEnd = d.ending && f >= d.ending.f0;
  const vb = d.ending ? (f >= d.ending.f0 ? endVB(f - d.ending.f0) : 0) : 0;
  return (
    <AbsoluteFill style={{background: 'black'}}>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        <filter id="sigvb" x="-10%" y="-60%" width="120%" height="220%">
          <feGaussianBlur stdDeviation={`0 ${Math.max(0.01, vb)}`} />
        </filter>
      </svg>
      {!inEnd ? (
        <AbsoluteFill style={{transform: `translate(${sh.x}px, ${sh.y}px) rotate(${sh.r}deg) scale(${z.s})`, transformOrigin: `${z.ox}px ${z.oy}px`, filter: z.blur > 0.15 ? `blur(${z.blur}px)` : undefined}}>
          <OffthreadVideo src={staticFile(`${dir}/${d.base}`)} muted style={{width: 1440, height: 1920}} />
        </AbsoluteFill>
      ) : (
        <Ending e={d.ending!} f={f} dir={dir} />
      )}
      {d.caps.map((c, i) => <Caption key={'c' + i} c={c} f={f} dir={dir} sx={sh.x * 0.6} sy={sh.y * 0.6} vb={vb} />)}
      {d.layers.map((l, i) => <Layer key={'l' + i} l={l} f={f} dir={dir} sx={sh.x * 0.6} sy={sh.y * 0.6} vb={vb} />)}
      {d.watermark ? <Img src={staticFile(`${dir}/${d.watermark.src}`)} style={{position: 'absolute', left: d.watermark.x, top: d.watermark.y, width: d.watermark.w, height: d.watermark.h}} /> : null}
      {d.flashes.map((fl, i) => {
        // measured on deagzzz 100m: solid colour frame at the peak (covers captions + watermark), then a LINEAR fade over ~30 f;
        // the picture under it comes back slower than 1-a (it is darkened): base weight ~ (1-a)^1.5 -> black underlay 1-sqrt(1-a)
        const t = f - fl.f;
        if (t < 0 || t >= fl.n) return null;
        const a = fl.op * (1 - t / fl.n);
        const k = fl.kind === 'white' ? 0 : 1 - Math.sqrt(Math.max(0, 1 - a));
        return (
          <AbsoluteFill key={'fl' + i}>
            {k > 0 ? <AbsoluteFill style={{background: 'black', opacity: k}} /> : null}
            <AbsoluteFill style={{background: fl.kind === 'black' ? 'black' : fl.kind === 'white' ? 'white' : fl.color, opacity: a}} />
          </AbsoluteFill>
        );
      })}
      <Audio src={staticFile(`${dir}/${d.audio}`)} />
    </AbsoluteFill>
  );
};
