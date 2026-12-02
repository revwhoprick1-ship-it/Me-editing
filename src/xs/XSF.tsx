// xstariix-style edit, full vertical frame: captions / action text / colour flashes / red circles / emoji / B&W time skip / fire loop.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, fillStyle, lineFit} from './textStyle';
import m1 from './m1.json';
import m2 from './m2.json';
import m3 from './m3.json';
import m4 from './m4.json';
import r1 from './r1.json';
import b1 from './b1.json';
import b2 from './b2.json';
import e1 from './e1.json';
import c1 from './c1.json';
import b3 from './b3.json';
import b4 from './b4.json';
import b5 from './b5.json';
import m5 from './m5.json';
import m2b from './m2b.json';
import m6 from './m6.json';

export const W = 1080, H = 1920;
const FONT = 'Montserrat';
const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Clip = {f0: number; n: number; src: number; file: string | null; s: number; top: number; cx: number[]; bw: boolean; sw?: number; sh?: number; enter: string | null};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]};
type Ev = {kind: string; f0: number; f1: number; color?: string; text?: string; pts?: number[][]; rx?: number; ry?: number;
  src?: string; size?: number; from_?: number; mode?: string; y?: number};
export type FData = {name: string; fps: number; frames: number; src: string; audio: string; clips: Clip[]; caps: Cap[]; ev: Ev[]; capY: number};
export const FPROJECTS: Record<string, FData> = {m1: m1 as unknown as FData, m2: m2 as unknown as FData, m3: m3 as unknown as FData, m4: m4 as unknown as FData, r1: r1 as unknown as FData, b1: b1 as unknown as FData, b2: b2 as unknown as FData, e1: e1 as unknown as FData, c1: c1 as unknown as FData, b3: b3 as unknown as FData, b4: b4 as unknown as FData, b5: b5 as unknown as FData, m5: m5 as unknown as FData, m2b: m2b as unknown as FData, m6: m6 as unknown as FData};

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// camera FX on every hit (flash / punch / emoji): zoom punch-in that eases back, a short shake, RGB split on red hits
const hitsOf = (d: FData) => d.ev.filter((e) => e.kind === 'flash' || e.kind === 'punch' || e.kind === 'emoji').map((e) => ({f: e.f0, red: (e.color ?? '').toLowerCase().startsWith('#ff2')}));
const CamFX: React.FC<{d: FData; children: React.ReactNode}> = ({d, children}) => {
  const f = useCurrentFrame(); let z = 1, dx = 0, dy = 0, rgb = 0, blur = 0;
  for (const h of hitsOf(d)) {
    const k = f - h.f; if (k < 0 || k > 14) continue;
    z = Math.max(z, 1 + 0.14 * Math.exp(-k / 3.5));
    if (k < 8) { const a = 22 * (1 - k / 8); dx += a * Math.sin(k * 2.7 + h.f); dy += a * Math.cos(k * 3.3 + h.f); blur = Math.max(blur, 4 * (1 - k / 8)); }
    if (h.red && k < 5) rgb = Math.max(rgb, 14 * (1 - k / 5));
  }
  const tr = `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px) scale(${z.toFixed(4)})`;
  return (
    <AbsoluteFill style={{transform: tr, filter: blur > 0.2 ? `blur(${blur.toFixed(1)}px)` : undefined}}>
      {children}
      {rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.55, transform: `translateX(${rgb}px)`, filter: 'sepia(1) saturate(9) hue-rotate(-50deg)'}}>{children}</AbsoluteFill>}
      {rgb > 0.5 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.55, transform: `translateX(${-rgb}px)`, filter: 'sepia(1) saturate(9) hue-rotate(150deg)'}}>{children}</AbsoluteFill>}
    </AbsoluteFill>
  );
};
// subtle dark vignette (refs: edges a touch darker)
const Vignette: React.FC = () => <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,0.38) 100%)'}} />;

// shot entrance (refs, every cut): starts ~25% zoomed in, heavily blurred and B&W / yellow-tinted / blown-out white,
// settles in ~7 frames (ease-out)
const ENTER_N = 7;
const ClipView: React.FC<{c: Clip; d: FData}> = ({c, d}) => {
  const f = useCurrentFrame(); const cx = c.cx[Math.min(c.cx.length - 1, f)];
  const k = c.enter ? 1 - Math.pow(1 - Math.min(1, f / ENTER_N), 3) : 1;   // 0 -> 1
  const z = 1 + 0.26 * (1 - k), blur = 14 * (1 - k);
  const base = c.bw ? 'grayscale(1) contrast(1.3) brightness(1.05)' : '';
  const fx = k < 1 ? (c.enter === 'bw' ? ` grayscale(${1 - k})` : c.enter === 'white' ? ` brightness(${1 + 1.8 * (1 - k)})` : '') + ` blur(${blur}px)` : '';
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <AbsoluteFill style={{filter: (base + fx).trim() || undefined, transform: `scale(${z * (1 + 0.05 * Math.min(1, f / Math.max(1, c.n)))})`}}>
        <OffthreadVideo src={staticFile(c.file ?? d.src)} startFrom={c.file ? 0 : Math.round(c.src * d.fps)} muted
          style={{position: 'absolute', left: W / 2 - cx * c.s, top: c.top, width: (c.sw ?? 1920) * c.s, height: (c.sh ?? 1080) * c.s, maxWidth: 'none'}} />
      </AbsoluteFill>
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#ffe600', mixBlendMode: 'color', opacity: 0.85 * (1 - k)}} />}
      {c.enter === 'yellow' && k < 1 && <AbsoluteFill style={{background: '#fff3a0', mixBlendMode: 'screen', opacity: 0.35 * (1 - k)}} />}
    </AbsoluteFill>
  );
};

// refs: captions grow slowly while on screen (~8 %/s)
const grow = (t: number) => `scale(${Math.min(1.06, 1 + 0.05 * t)})`;
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && e.y === undefined && f >= e.f0 && f < e.f1)) return null;
  const t = (f - c.f0) / d.fps;
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: d.capY, transform: grow(t), transformOrigin: '50% 30%'}}>
      {c.lines.map((l, i) => <XSLine key={i} t={t} seed={c.f0 + i} fitOverride={Math.min(...c.lines.map((x) => lineFit(x.map((w) => w.t))))} gs={l.map((w) => ({t: w.t, c: w.c, o: f >= w.f ? 1 : 0}))} />)}
    </div>
  );
};

// typed action caption (~1 letter / frame, each letter fades in over 2 frames); asterisks stay white
const Action: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const t = f / d.fps; const rate = 30 / d.fps;
  const gs = e.text!.split('').map((ch, i) => ({t: ch, c: ch === '*' ? 'white' : e.color!, o: Math.max(0, Math.min(1, (f * rate - i + 1) / 2))}));
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? d.capY, transform: grow(t), transformOrigin: '50% 30%'}}>
      <XSLine t={t} gs={gs} gap={0} seed={e.f0} />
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
  return <Img src={staticFile(e.src!)} style={{position: 'absolute', left: ((e as {x?: number}).x ?? W / 2) - s / 2, top: (e.y ?? d.capY) - s - 6, width: s, height: s,
    transform: `scale(${p}) rotate(${wob}deg)`, filter: 'drop-shadow(0 0 14px rgba(255,230,140,0.85)) drop-shadow(0 6px 8px rgba(0,0,0,0.6))'}} />;
};

// small white context tag above the caption (ref v6: "(MISSION)")
const Tag: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: d.capY - 44}}>
      <XSLine t={f / d.fps} st={{...XS_DEFAULT, size: Math.round(XS_DEFAULT.size * 0.6)}} gs={e.text!.split(' ').map((w) => ({t: w, c: 'white', o: 1}))} />
    </div>
  );
};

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

// meme video overlay on a black background (money rain etc.), screen-blended over the shot
const Overlay: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const o = interpolate(f, [0, 3, n - 4, n], [0, 1, 1, 0], clamp);
  const alpha = e.src!.endsWith('.webm');  // keyed overlay with real transparency; otherwise black-bg overlay, screen-blended
  return <AbsoluteFill style={{mixBlendMode: alpha ? 'normal' : 'screen', opacity: o}}><OffthreadVideo src={staticFile(e.src!)} transparent={alpha} startFrom={Math.round((e.from_ ?? 0) * d.fps)} muted style={{width: W, height: H, objectFit: 'cover'}} /></AbsoluteFill>;
};

// fixed title hook at the top (same text look as the captions, no animation so frame 1 is clean)
const Title: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const lines = (e.text ?? '').split('|').map((l) => l.trim().split(' ').map((w) => (w.startsWith('~') ? {t: w.slice(1), c: e.color ?? 'yellow', o: 1} : {t: w, c: 'white', o: 1})));
  return <div style={{position: 'absolute', left: 0, width: W, top: e.y ?? 210}}>{lines.map((l, i) => <XSLine key={i} t={f / d.fps} seed={i + 7} gs={l} />)}</div>;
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
        : k === 'emoji' ? <Emoji e={e} d={d} /> : k === 'rewind' ? <Rewind /> : k === 'tag' ? <Tag e={e} d={d} /> : k === 'punch' ? <Punch /> : k === 'overlay' ? <Overlay e={e} d={d} /> : k === 'title' ? <Title e={e} d={d} /> : k === 'fire' ? <Fire e={e} d={d} /> : null}
    </Sequence>
  ));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <CamFX d={d}>{d.clips.map((c, i) => <Sequence key={i} from={c.f0} durationInFrames={c.n}><ClipView c={c} d={d} /></Sequence>)}{layer('circle')}</CamFX>
      <Vignette />
      {layer('overlay')}
      {layer('flash')}
      {layer('rewind')}
      <Captions d={d} />
      {layer('emoji')}
      {layer('title')}
      {layer('action')}
      {layer('tag')}
      {layer('fire')}
      {layer('punch')}
      <Audio src={staticFile(d.audio)} />
    </AbsoluteFill>
  );
};
