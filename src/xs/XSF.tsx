// xstariix-style edit, full vertical frame: captions / action text / colour flashes / red circles / emoji / B&W time skip / fire loop.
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

type Clip = {f0: number; n: number; src: number; file: string | null; s: number; top: number; cx: number[]; bw: boolean};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]};
type Ev = {kind: string; f0: number; f1: number; color?: string; text?: string; pts?: number[][]; rx?: number; ry?: number;
  src?: string; size?: number; from_?: number; mode?: string; y?: number};
export type FData = {name: string; fps: number; frames: number; src: string; audio: string; clips: Clip[]; caps: Cap[]; ev: Ev[]; capY: number};
export const FPROJECTS: Record<string, FData> = {m1: m1 as unknown as FData};

const COL: Record<string, string> = {white: '#ffffff', red: '#ff2626', green: '#2bff3c', yellow: '#ffe81a', cyan: '#2ee6ff', pink: '#ff3df2'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const SIZE = 50;

// wide heavy sans, all caps: white words = hard dark drop shadow, coloured words glow in their own colour (refs)
const wordStyle = (c: string): React.CSSProperties => {
  const col = COL[c] ?? c; const white = col.toLowerCase() === '#ffffff';
  return {color: col, fontFamily: FONT, fontWeight: 800, fontSize: SIZE, letterSpacing: '0.06em', lineHeight: 1.1, whiteSpace: 'pre',
    textShadow: white ? '0 0 2px #000, 0 3px 0 rgba(0,0,0,0.9), 0 6px 9px rgba(0,0,0,0.75)'
      : `0 0 2px rgba(0,0,0,0.6), 0 0 10px ${col}, 0 0 26px ${col}aa, 0 3px 0 rgba(0,0,0,0.8), 0 6px 9px rgba(0,0,0,0.6)`};
};

const ClipView: React.FC<{c: Clip; d: FData}> = ({c, d}) => {
  const f = useCurrentFrame(); const cx = c.cx[Math.min(c.cx.length - 1, f)];
  return (
    <AbsoluteFill style={{overflow: 'hidden', filter: c.bw ? 'grayscale(1) contrast(1.3) brightness(1.05)' : 'saturate(1.18) contrast(1.06)'}}>
      <OffthreadVideo src={staticFile(c.file ?? d.src)} startFrom={c.file ? 0 : Math.round(c.src * d.fps)} muted
        style={{position: 'absolute', left: W / 2 - cx * c.s, top: c.top, width: 1920 * c.s, height: 1080 * c.s, maxWidth: 'none'}} />
    </AbsoluteFill>
  );
};

const Line: React.FC<{ws: Word[]}> = ({ws}) => {
  const f = useCurrentFrame();
  return (
    <div style={{display: 'flex', justifyContent: 'center', gap: '0.34em', fontSize: SIZE}}>
      {ws.map((w, i) => {
        const on = f >= w.f;  // words appear instantly (refs: no pop/scale)
        return <span key={i} style={{...wordStyle(w.c), opacity: on ? 1 : 0, display: 'inline-block'}}>{w.t}</span>;
      })}
    </div>
  );
};
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && f >= e.f0 && f < e.f1)) return null;
  return <div style={{position: 'absolute', left: 0, width: W, top: d.capY}}>{c.lines.map((l, i) => <Line key={i} ws={l} />)}</div>;
};

// typed action caption; asterisks stay white
const Action: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = e.text!; const shown = Math.min(t.length, Math.floor(f * 30 / d.fps) + 1);
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? d.capY, display: 'flex', justifyContent: 'center'}}>
      {t.slice(0, shown).split('').map((ch, i) => <span key={i} style={wordStyle(ch === '*' ? 'white' : e.color!)}>{ch}</span>)}
    </div>
  );
};

// colour flash, measured on the refs: full tint on the hit frame, then exponential fade (~0.5 s; red ~0.7 s)
const Flash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps;
  const k = e.color && e.color.toLowerCase().startsWith('#ff2') ? 2.4 : 4.8;
  const a = 0.92 * Math.exp(-k * t);
  return (<>
    <AbsoluteFill style={{background: e.color, mixBlendMode: 'color', opacity: a}} />
    <AbsoluteFill style={{background: e.color, mixBlendMode: 'screen', opacity: a * 0.38}} />
  </>);
};

// hard-cut punch (ref v6): one posterised B&W frame, then one white frame
const Punch: React.FC = () => {
  const f = useCurrentFrame();
  return f === 0 ? <AbsoluteFill style={{backdropFilter: 'grayscale(1) contrast(9) brightness(1.1)'}} /> : <AbsoluteFill style={{background: '#fff'}} />;
};

// thin red ellipse with a dark-red glow (the refs' CapCut shape), pops in, follows the tracked object
const Circle: React.FC<{e: Ev}> = ({e}) => {
  const f = useCurrentFrame(); const [x, y] = e.pts![Math.min(e.pts!.length - 1, f)];
  const p = interpolate(f, [0, 4], [1.3, 1], clamp); const o = interpolate(f, [0, 2], [0, 1], clamp);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o, filter: 'drop-shadow(0 0 4px #b00000) drop-shadow(0 0 2px #500)'}}>
      <ellipse cx={x} cy={y} rx={e.rx! * p} ry={e.ry! * p} fill="none" stroke="#ff1f1f" strokeWidth={7} transform={`rotate(-6 ${x} ${y})`} />
    </svg>
  );
};

const Emoji: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const s = e.size ?? 180;
  const p = interpolate(f, [0, 3, 6], [0.2, 1.15, 1], clamp); const wob = Math.sin(f / 3) * 3;
  return <Img src={staticFile(e.src!)} style={{position: 'absolute', left: W / 2 - s / 2, top: (e.y ?? d.capY) - s - 6, width: s, height: s,
    transform: `scale(${p}) rotate(${wob}deg)`, filter: 'drop-shadow(0 0 14px rgba(255,230,140,0.85)) drop-shadow(0 6px 8px rgba(0,0,0,0.6))'}} />;
};

// small white context tag above the caption (ref v6: "(MISSION)")
const Tag: React.FC<{e: Ev; d: FData}> = ({e, d}) => (
  <div style={{position: 'absolute', left: 0, width: W, top: d.capY - 52, display: 'flex', justifyContent: 'center'}}>
    <span style={{...wordStyle('white'), fontSize: 32}}>{e.text}</span>
  </div>
);

// big white rewind glyph for the B&W time skip (ref: white fast-forward arrows on the B&W shot)
const Rewind: React.FC = () => {
  const f = useCurrentFrame(); const o = 0.8 + 0.2 * Math.sin(f / 2);
  const tri = (x: number) => `M ${x} 0 L ${x} 150 L ${x - 125} 75 Z`;
  return (
    <svg width={290} height={150} style={{position: 'absolute', left: W - 360, top: 330, opacity: o, filter: 'drop-shadow(0 4px 10px rgba(0,0,0,0.6))'}}>
      <path d={tri(140)} fill="#fff" /><path d={tri(275)} fill="#fff" />
    </svg>
  );
};

// fire burst: opens as it fades, ends as it starts -> the Short loops
const Fire: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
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

export const XSF: React.FC<{project: string}> = ({project}) => {
  const ok = useFonts(); const d = FPROJECTS[project];
  if (!ok) return null;
  const layer = (k: string) => d.ev.filter((e) => e.kind === k).map((e, i) => (
    <Sequence key={k + i} from={e.f0} durationInFrames={Math.max(1, e.f1 - e.f0)} layout="none">
      {k === 'flash' ? <Flash e={e} d={d} /> : k === 'circle' ? <Circle e={e} /> : k === 'action' ? <Action e={e} d={d} />
        : k === 'emoji' ? <Emoji e={e} d={d} /> : k === 'rewind' ? <Rewind /> : k === 'tag' ? <Tag e={e} d={d} /> : k === 'punch' ? <Punch /> : k === 'fire' ? <Fire e={e} d={d} /> : null}
    </Sequence>
  ));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {d.clips.map((c, i) => <Sequence key={i} from={c.f0} durationInFrames={c.n}><ClipView c={c} d={d} /></Sequence>)}
      {layer('circle')}
      {layer('flash')}
      {layer('rewind')}
      <Captions d={d} />
      {layer('emoji')}
      {layer('action')}
      {layer('tag')}
      {layer('fire')}
      {layer('punch')}
      <Audio src={staticFile(d.audio)} />
    </AbsoluteFill>
  );
};
