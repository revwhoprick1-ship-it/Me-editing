// xstariix-style split-screen edit: reaction pane on top, the thing on the bottom, captions sitting on the white seam.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import m1 from './m1.json';

export const W = 1080, H = 1920;
const FONT = 'Montserrat';
const fontsReady = loadFont({family: FONT, url: staticFile('fonts/montserrat-var-normal.woff2'), weight: '100 900'});
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Clip = {f0: number; n: number; src: number; left: number; top: number; s: number};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]};
type Ev = {kind: string; f0: number; f1: number; color?: string; text?: string; y?: string | number; pane?: string; keys?: number[][];
  rx?: number; ry?: number; src?: string; size?: number; from_?: number; mode?: string};
export type XData = {name: string; fps: number; frames: number; seam: number; src: string; audio: string; top: Clip[]; bot: Clip[]; caps: Cap[]; ev: Ev[]; bw: number[][]};
export const PROJECTS: Record<string, XData> = {m1: m1 as unknown as XData};

const COL: Record<string, string> = {white: '#ffffff', red: '#ff2626', green: '#2bff3c', yellow: '#ffe81a', cyan: '#2ee6ff', pink: '#ff3df2'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const SIZE = 46;

// text: wide heavy sans, all caps. White words carry a hard dark drop shadow; coloured words glow in their own colour.
const wordStyle = (c: string): React.CSSProperties => {
  const col = COL[c] ?? c; const white = col.toLowerCase() === '#ffffff';
  return {color: col, fontFamily: FONT, fontWeight: 800, fontSize: SIZE, letterSpacing: '0.03em', lineHeight: 1.08, whiteSpace: 'pre',
    textShadow: white ? '0 0 2px #000, 0 3px 0 rgba(0,0,0,0.9), 0 6px 8px rgba(0,0,0,0.7)'
      : `0 0 2px rgba(0,0,0,0.6), 0 0 10px ${col}, 0 0 24px ${col}aa, 0 3px 0 rgba(0,0,0,0.8), 0 6px 8px rgba(0,0,0,0.55)`};
};

const Pane: React.FC<{clips: Clip[]; y: number; h: number; d: XData}> = ({clips, y, h, d}) => {
  const f = useCurrentFrame();
  const bw = d.bw.some(([a, b]) => f >= a && f < b);
  return (
    <div style={{position: 'absolute', left: 0, top: y, width: W, height: h, overflow: 'hidden', background: '#000',
      filter: bw ? 'grayscale(1) contrast(1.25) brightness(1.05)' : 'saturate(1.18) contrast(1.06)'}}>
      {clips.map((c, i) => (
        <Sequence key={i} from={c.f0} durationInFrames={c.n} layout="none">
          <OffthreadVideo src={staticFile(d.src)} startFrom={Math.round(c.src * d.fps)} muted
            style={{position: 'absolute', left: c.left, top: c.top, width: 1920 * c.s, height: 1080 * c.s, maxWidth: 'none'}} />
        </Sequence>
      ))}
    </div>
  );
};

const Captions: React.FC<{d: XData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && e.y !== 'below' && f >= e.f0 && f < e.f1)) return null;
  const line = (ws: Word[], k: number) => (
    <div key={k} style={{display: 'flex', justifyContent: 'center', gap: '0.36em', fontSize: SIZE}}>
      {ws.map((w, i) => {
        const on = f >= w.f; const p = interpolate(f - w.f, [0, 2], [1.12, 1], clamp);
        return <span key={i} style={{...wordStyle(w.c), opacity: on ? 1 : 0, transform: `scale(${on ? p : 1})`, display: 'inline-block'}}>{w.t}</span>;
      })}
    </div>
  );
  const l1 = c.lines[0], l2 = c.lines[1];
  return (
    <>
      <div style={{position: 'absolute', left: 0, width: W, bottom: H - d.seam + 4}}>{line(l1, 0)}</div>
      {l2 && <div style={{position: 'absolute', left: 0, width: W, top: d.seam + 10}}>{line(l2, 1)}</div>}
    </>
  );
};

// typed action caption, asterisks stay white
const Action: React.FC<{e: Ev; d: XData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const t = e.text!; const shown = Math.min(t.length, Math.floor(f * 30 / d.fps) + 1);
  const pos: React.CSSProperties = e.y === 'below' ? {top: d.seam + 125} : typeof e.y === 'number' ? {top: e.y} : {bottom: H - d.seam + 4};
  return (
    <div style={{position: 'absolute', left: 0, width: W, display: 'flex', justifyContent: 'center', ...pos}}>
      <span style={{...wordStyle('white'), visibility: 'hidden', position: 'absolute'}}>{t}</span>
      <div style={{display: 'flex'}}>
        {t.slice(0, shown).split('').map((ch, i) => <span key={i} style={wordStyle(ch === '*' ? 'white' : e.color!)}>{ch}</span>)}
      </div>
    </div>
  );
};

const Flash: React.FC<{e: Ev}> = ({e}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const a = interpolate(f, [0, 1, n], [0.95, 0.85, 0], clamp);
  return (
    <>
      <AbsoluteFill style={{background: e.color, mixBlendMode: 'color', opacity: a}} />
      <AbsoluteFill style={{background: e.color, mixBlendMode: 'screen', opacity: a * 0.35}} />
    </>
  );
};

// thin red ellipse with a dark-red glow (the CapCut shape the refs use), pops in and follows its keyframes
const Circle: React.FC<{e: Ev; d: XData}> = ({e, d}) => {
  const f = useCurrentFrame(); const ks = e.keys!;
  const t = f / d.fps;
  const xs = ks.map((k) => k[0]); const x = ks.length > 1 ? interpolate(t, xs, ks.map((k) => k[1]), clamp) : ks[0][1];
  const y = ks.length > 1 ? interpolate(t, xs, ks.map((k) => k[2]), clamp) : ks[0][2];
  const p = interpolate(f, [0, 4], [1.3, 1], clamp); const o = interpolate(f, [0, 2], [0, 1], clamp);
  const rx = e.rx! * p, ry = e.ry! * p;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o, filter: 'drop-shadow(0 0 4px #b00000) drop-shadow(0 0 2px #500)'}}>
      <ellipse cx={x} cy={y} rx={rx} ry={ry} fill="none" stroke="#ff1f1f" strokeWidth={7} transform={`rotate(-6 ${x} ${y})`} />
    </svg>
  );
};

const Emoji: React.FC<{e: Ev; d: XData}> = ({e, d}) => {
  const f = useCurrentFrame(); const s = e.size ?? 220;
  const p = interpolate(f, [0, 3, 6], [0.2, 1.15, 1], clamp);
  const wob = Math.sin(f / 3) * 3;
  return <Img src={staticFile(e.src!)} style={{position: 'absolute', left: W / 2 - s / 2, top: d.seam + 30 - s / 2, width: s, height: s,
    transform: `scale(${p}) rotate(${wob}deg)`, filter: 'drop-shadow(0 0 14px rgba(255,230,140,0.85)) drop-shadow(0 6px 8px rgba(0,0,0,0.6))'}} />;
};

// rewind glyph for the black-and-white "earlier that day" beat
const Rewind: React.FC<{d: XData}> = ({d}) => {
  const f = useCurrentFrame(); const o = 0.75 + 0.25 * Math.sin(f / 2);
  const tri = (x: number) => `M ${x} 0 L ${x} 120 L ${x - 100} 60 Z`;
  return (
    <svg width={230} height={120} style={{position: 'absolute', left: W - 300, top: d.seam * 0.32, opacity: o, filter: 'drop-shadow(0 4px 8px rgba(0,0,0,0.6))'}}>
      <path d={tri(110)} fill="#fff" /><path d={tri(220)} fill="#fff" />
    </svg>
  );
};

// fire burst: the edit opens as it fades and ends as it starts, so the Short loops
const Fire: React.FC<{e: Ev; d: XData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const o = e.mode === 'out' ? interpolate(f, [0, n], [1, 0], clamp) : interpolate(f, [0, n - 1], [0.35, 1], clamp);
  const s = 1920 / 720 * 1.15;
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: o}}>
      <OffthreadVideo src={staticFile('xs/fire.mp4')} startFrom={Math.round((e.from_ ?? 0) * d.fps)} muted
        style={{position: 'absolute', width: 1280 * s, height: 720 * s, left: W / 2 - 640 * s, top: H / 2 - 360 * s, maxWidth: 'none'}} />
    </AbsoluteFill>
  );
};

export const XS: React.FC<{project: string}> = ({project}) => {
  const ok = useFonts(); const d = PROJECTS[project];
  if (!ok) return null;
  const S = d.seam;
  const layer = (k: string) => d.ev.filter((e) => e.kind === k).map((e, i) => (
    <Sequence key={k + i} from={e.f0} durationInFrames={Math.max(1, e.f1 - e.f0)} layout="none">
      {k === 'flash' ? <Flash e={e} /> : k === 'circle' ? <Circle e={e} d={d} /> : k === 'action' ? <Action e={e} d={d} />
        : k === 'emoji' ? <Emoji e={e} d={d} /> : k === 'rewind' ? <Rewind d={d} /> : k === 'fire' ? <Fire e={e} d={d} /> : null}
    </Sequence>
  ));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Pane clips={d.top} y={0} h={S} d={d} />
      <Pane clips={d.bot} y={S} h={H - S} d={d} />
      <div style={{position: 'absolute', left: 0, top: S - 4, width: W, height: 8, background: '#fff', boxShadow: '0 0 6px rgba(0,0,0,0.35)'}} />
      {layer('circle')}
      {layer('flash')}
      {layer('rewind')}
      <Captions d={d} />
      {layer('emoji')}
      {layer('action')}
      {layer('fire')}
      <Audio src={staticFile(d.audio)} />
    </AbsoluteFill>
  );
};
