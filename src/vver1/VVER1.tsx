// VVER1: reusable 1:1 (1080x1080) edit style, reverse-engineered from the "his students had other plans" reference.
// Data comes from tools/vver1/build.py (src/vver1/<name>.json). Spec: analysis/VVER1_STYLE.md
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Easing, Freeze, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {measureText} from '@remotion/layout-utils';
import robot60 from './robot60.json';

export const VVER1_FPS = 24;
const S = 1080; // 1:1 canvas
const FONT = 'Poppins';
const fontsReady = Promise.all([
  loadFont({family: FONT, url: staticFile('vver1/poppins-800.woff2'), weight: '800'}),
  loadFont({family: FONT, url: staticFile('vver1/poppins-900.woff2'), weight: '900'}),
]);
const useFonts = () => {
  const [ok, setOk] = useState(false);
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Seg = {f0: number; n: number; speaker?: string; duck?: boolean; title?: string[][]; title2?: string[][]; butthen?: boolean; wait?: string;
  react?: {pop?: string; label?: string; color: string}; payoff?: string; final?: boolean};
type Cap = {f0: number; f1: number; speaker: string | null; words: {t: string; col: string | null}[]};
export type VData = {name: string; frames: number; segments: Seg[]; cam: number[]; face: (number[] | null)[]; captions: Cap[];
  music: {src: string; start: number; vol: number; duck: number}};
export const PROJECTS: Record<string, VData> = {robot60: robot60 as unknown as VData};

const COL: Record<string, string> = {red: '#FF2E2E', green: '#39FF5A', yellow: '#FFD60A', cyan: '#33E6FF', magenta: '#FF4FE0', white: '#FFFFFF'};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// ---------- camera: one continuous video, 1:1 crop that follows the tracked face ----------
const segAt = (d: VData, f: number) => d.segments.find((s) => f >= s.f0 && f < s.f0 + s.n) ?? d.segments[d.segments.length - 1];
const zoomAt = (d: VData, f: number) => {
  const s = segAt(d, f); const t = (f - s.f0) / Math.max(1, s.n - 1);
  if (s.final) return interpolate(t, [0, 1], [1.22, 1.3]); // slow warm push-in on the last shot
  return 1 + 0.05 * Easing.inOut(Easing.quad)(t); // slow push-in 100 -> 105 % on every shot
};
const camAt = (d: VData, f: number) => {
  const fi = Math.max(0, Math.min(d.frames - 1, f));
  const z = zoomAt(d, fi); const k = z; // source is 1080 tall -> 1 px per px at z = 1
  const w = 1920 * k, h = 1080 * k; const cx = d.cam[fi];
  const left = Math.min(0, Math.max(S - w, S / 2 - cx * k));
  const top = (S - h) / 2;
  return {k, w, h, left, top};
};
// tracked face in output px (or null)
const faceAt = (d: VData, f: number) => {
  const fi = Math.max(0, Math.min(d.frames - 1, f)); const b = d.face[fi]; if (!b) return null;
  const c = camAt(d, fi);
  return {x: c.left + b[0] * c.k, y: c.top + b[1] * c.k, w: b[2] * c.k, h: b[3] * c.k};
};

const Picture: React.FC<{d: VData}> = ({d}) => {
  const f = useCurrentFrame(); const c = camAt(d, f); const s = segAt(d, f);
  const src = staticFile(`vver1/${d.name}.mp4`);
  // payoff whip: vertical motion blur + grey on the 3 frames either side of the cut
  const pay = d.segments.find((x) => x.payoff);
  const dist = pay ? Math.abs(f - pay.f0 + 0.5) : 99;
  const whip = dist < 4 ? 1 - dist / 4 : 0;
  const bt = s.butthen ? interpolate(f - s.f0, [0, 3], [0, 1], clamp) : 0;
  const filters = [
    whip ? `url(#vblur${Math.round(whip * 4)}) grayscale(${whip * 0.8})` : '',
    bt ? `brightness(${1 - 0.6 * bt}) saturate(${1 - 0.4 * bt})` : '',
    s.final ? 'sepia(0.28) saturate(0.85) brightness(1.06) contrast(0.95) blur(0.6px)' : '',
  ].join(' ').trim();
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        {[1, 2, 3, 4].map((i) => <filter key={i} id={`vblur${i}`}><feGaussianBlur stdDeviation={`0 ${i * 14}`} /></filter>)}
      </svg>
      <div style={{position: 'absolute', left: c.left, top: c.top + whip * 30, width: c.w, height: c.h, filter: filters || undefined}}>
        <OffthreadVideo src={src} muted style={{width: '100%', height: '100%'}} />
      </div>
      {/* final: dissolve from the payoff shot into the warm push-in (double exposure, 6 frames) */}
      {d.segments.filter((x) => x.final).map((x) => {
        const prev = x.f0 - 1; const pc = camAt(d, prev);
        return f >= x.f0 && f < x.f0 + 6 ? (
          <div key="dx" style={{position: 'absolute', left: pc.left, top: pc.top, width: pc.w, height: pc.h, opacity: interpolate(f - x.f0, [0, 6], [0.6, 0], clamp)}}>
            <Freeze frame={prev}><OffthreadVideo src={src} muted style={{width: '100%', height: '100%'}} /></Freeze>
          </div>
        ) : null;
      })}
      {bt > 0 && (
        <AbsoluteFill style={{opacity: bt, background: 'radial-gradient(ellipse 70% 55% at 50% 45%, rgba(40,140,255,0.28), rgba(0,10,40,0.55) 70%, rgba(0,0,20,0.75))'}} />
      )}
    </AbsoluteFill>
  );
};

// ---------- text ----------
const MAXW = 960;
const fit = (text: string, weight: '800' | '900', size: number, maxW = MAXW) => {
  const w = measureText({text, fontFamily: FONT, fontWeight: weight, fontSize: size, letterSpacing: `${size * 0.01}px`}).width;
  return w > maxW ? Math.floor(size * maxW / w) : size;
};
const glowStyle = (color: string, size: number, colored: boolean): React.CSSProperties => colored
  ? {color, WebkitTextStroke: `${Math.max(2, size * 0.035)}px rgba(0,0,0,0.55)`, paintOrder: 'stroke fill',
     textShadow: `0 0 ${size * 0.18}px ${color}, 0 0 ${size * 0.45}px ${color}AA, 0 ${size * 0.06}px ${size * 0.12}px rgba(0,0,0,0.7)`}
  // white words: white with a dark inner outline (reference "CLASS WITH" look) + soft white glow
  : {color: '#FFFFFF', WebkitTextStroke: `${Math.max(3, size * 0.07)}px #2b2b2b`, paintOrder: 'fill',
     textShadow: `0 0 ${size * 0.16}px rgba(255,255,255,0.55), 0 ${size * 0.06}px ${size * 0.14}px rgba(0,0,0,0.75)`};
const Word: React.FC<{t: string; col: string | null; size: number; weight?: 900 | 800}> = ({t, col, size, weight = 900}) => (
  <span style={{fontFamily: FONT, fontWeight: weight, fontSize: size, letterSpacing: size * 0.01, textTransform: 'uppercase', whiteSpace: 'pre',
    ...glowStyle(COL[col ?? 'white'], size, !!col && col !== 'white')}}>{t}</span>
);

// split a caption into <= 2 lines that each fit MAXW at the largest size <= base
const layoutLines = (words: {t: string; col: string | null}[], base: number) => {
  const txt = (ws: typeof words) => ws.map((w) => w.t).join(' ');
  let lines = [words];
  if (fit(txt(words), '900', base) < base && words.length > 1) {
    let best = 1, bestW = 1e9;
    for (let i = 1; i < words.length; i++) {
      const w = Math.max(measureText({text: txt(words.slice(0, i)), fontFamily: FONT, fontWeight: '900', fontSize: base}).width,
        measureText({text: txt(words.slice(i)), fontFamily: FONT, fontWeight: '900', fontSize: base}).width);
      if (w < bestW) { bestW = w; best = i; }
    }
    lines = [words.slice(0, best), words.slice(best)];
  }
  const size = Math.min(...lines.map((l) => fit(txt(l), '900', base)));
  return {lines, size};
};

// caption band: centre at 64 % height unless the face is there; then lower, then top
const captionY = (d: VData, cap: Cap, h: number) => {
  const boxes = [cap.f0, Math.floor((cap.f0 + cap.f1) / 2), cap.f1 - 1].map((f) => faceAt(d, f)).filter(Boolean) as {x: number; y: number; w: number; h: number}[];
  const clear = (y: number) => boxes.every((b) => b.y + b.h * 0.5 < y - 10 || b.y - b.h * 0.5 > y + h + 10);
  return [700 - h / 2, 1000 - h, 60].find((y) => clear(y) && y + h <= S - 30 && y >= 40) ?? 1000 - h;
};

const Caption: React.FC<{d: VData; cap: Cap}> = ({d, cap}) => {
  const f = useCurrentFrame();
  const {lines, size} = layoutLines(cap.words, 74);
  const label = cap.speaker ? `${cap.speaker}:` : null;
  const labelSize = Math.min(40, fit(label ?? '', '900', 40));
  const h = (label ? labelSize * 1.1 : 0) + lines.length * size * 1.12;
  const y = captionY(d, cap, h);
  const a = interpolate(f, [0, 3], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: S, textAlign: 'center', lineHeight: 1.12, opacity: a, filter: `blur(${(1 - a) * 6}px)`, transform: `scale(${0.92 + 0.08 * a})`}}>
      {label && <div style={{lineHeight: 1.1}}><Word t={label} col={null} size={labelSize} weight={900} /></div>}
      {lines.map((l, i) => (
        <div key={i}>{l.map((w, j) => <React.Fragment key={j}><Word t={w.t} col={w.col} size={size} />{j < l.length - 1 ? <Word t=" " col={null} size={size} /> : null}</React.Fragment>)}</div>
      ))}
    </div>
  );
};

// typewriter text (title / BUT THEN / WAIT FOR IT): ~1 character per frame
const Typewriter: React.FC<{rows: string[][][]; y: number; base: number; start?: number}> = ({rows, y, base, start = 0}) => {
  const f = useCurrentFrame() - start; if (f < 0) return null;
  const rowText = (r: string[][]) => r.map(([t]) => t).join(' ');
  const size = Math.min(...rows.map((r) => fit(rowText(r), '900', base)));
  let used = 0; const shown = Math.floor(f * 1.0);
  return (
    <div style={{position: 'absolute', top: y, left: 0, width: S, textAlign: 'center', lineHeight: 1.12}}>
      {rows.map((r, i) => (
        <div key={i}>{r.map(([t, col], j) => {
          const vis = Math.max(0, Math.min(t.length, shown - used)); used += t.length + 1;
          return <React.Fragment key={j}>
            <Word t={t.slice(0, vis)} col={col} size={size} />
            <span style={{opacity: 0}}><Word t={t.slice(vis)} col={col} size={size} /></span>
            {j < r.length - 1 ? <Word t=" " col={null} size={size} /> : null}
          </React.Fragment>;
        })}</div>
      ))}
    </div>
  );
};
export const typeFrames = (rows: string[][][]) => rows.reduce((n, r) => n + r.reduce((m, [t]) => m + t.length + 1, 0), 0);

// curved red arrow (white outline) drawn on from the title to the tracked face
const Arrow: React.FC<{d: VData; f0: number; tailY: number}> = ({d, f0, tailY}) => {
  const f = useCurrentFrame(); const face = faceAt(d, f0 + f) ?? {x: 640, y: 380, w: 220, h: 260};
  const p = interpolate(f, [0, 6], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const side = face.x > S / 2 ? -1 : 1; // come from the side with more room
  // tip just outside the face edge (capped for big close-ups), tail low beside the title
  const H = {x: Math.max(70, Math.min(S - 70, face.x + side * Math.min(face.w * 0.6, 210))), y: Math.max(90, Math.min(tailY - 180, face.y + Math.min(face.h * 0.2, 90)))};
  const T = {x: Math.max(110, Math.min(S - 110, H.x + side * 190)), y: tailY};
  const Cp = {x: T.x, y: H.y + 10};
  const len = 900;
  const ang = Math.atan2(H.y - Cp.y, H.x - Cp.x);
  const hs = 62; const tip = (a: number, r: number) => `${H.x + Math.cos(ang + a) * r},${H.y + Math.sin(ang + a) * r}`;
  const head = `${tip(0, 18)} ${tip(2.5, hs)} ${tip(-2.5, hs)}`;
  const path = `M${T.x},${T.y} Q${Cp.x},${Cp.y} ${H.x - Math.cos(ang) * 30},${H.y - Math.sin(ang) * 30}`;
  return (
    <svg width={S} height={S} style={{position: 'absolute', left: 0, top: 0, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.5))'}}>
      <path d={path} stroke="#fff" strokeWidth={46} fill="none" strokeLinecap="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      <path d={path} stroke={COL.red} strokeWidth={32} fill="none" strokeLinecap="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      {p > 0.85 && <polygon points={head} fill={COL.red} stroke="#fff" strokeWidth={8} strokeLinejoin="round" />}
    </svg>
  );
};

const PopText: React.FC<{d: VData; f0: number; text: string; color: string; size: number; dur: number; above?: number}> = ({d, f0, text, color, size, dur, above = 0.75}) => {
  const f = useCurrentFrame(); const face = faceAt(d, f0 + f) ?? {x: S / 2, y: 360, w: 240, h: 280};
  const sz = fit(text, '900', size);
  const sc = interpolate(f, [0, 2, 4], [0.5, 1.12, 1], clamp); const o = interpolate(f, [dur - 3, dur], [1, 0], clamp);
  const y = Math.max(30, Math.min(S - sz - 30, face.y - face.h * above - sz));
  const half = measureText({text, fontFamily: FONT, fontWeight: '900', fontSize: sz}).width / 2;
  const x = Math.max(half + 40, Math.min(S - half - 40, face.x));
  return <div style={{position: 'absolute', top: y, left: x - half - 20, width: half * 2 + 40, textAlign: 'center', transform: `scale(${sc})`, opacity: o}}><Word t={text} col={color} size={sz} /></div>;
};

const Flash: React.FC<{color: string; peak: number; decay: number}> = ({color, peak, decay}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: color, opacity: interpolate(f, [0, decay], [peak, 0], {...clamp, easing: Easing.out(Easing.quad)})}} />;
};
const EmojiOverlay: React.FC<{code: string; dur: number}> = ({code, dur}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 6, dur], [0.5, 1.05, 1.15], clamp); const o = interpolate(f, [0, 3, dur - 10, dur], [0, 0.6, 0.5, 0], clamp);
  return <Img src={staticFile(`vver1/emoji-${code}.svg`)} style={{position: 'absolute', left: S / 2 - 330, top: S / 2 - 330, width: 660, height: 660, opacity: o, transform: `scale(${s})`}} />;
};

const Snd: React.FC<{at: number; src: string; vol: number; dur?: number}> = ({at, src, vol, dur = 48}) => (
  <Sequence from={Math.max(0, at)} durationInFrames={dur}><Audio src={staticFile(src)} volume={vol} /></Sequence>
);

export const VVER1: React.FC<{project: string}> = ({project}) => {
  const ready = useFonts(); const d = PROJECTS[project];
  if (!ready) return <AbsoluteFill style={{background: '#000'}} />;
  const src = staticFile(`vver1/${d.name}.mp4`);
  const titleSeg = d.segments.find((s) => s.title);
  const musicVol = (g: number) => {
    const s = segAt(d, g); const m = d.music;
    if (s.payoff || s.final) return Math.min(0.55, m.vol * 3.2);
    if (s.title) return m.vol * 2.2;
    if (s.butthen || s.wait) return m.vol * 1.5;
    return m.vol;
  };
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Picture d={d} />
      {d.captions.map((c, i) => <Sequence key={i} from={c.f0} durationInFrames={c.f1 - c.f0} layout="none"><Caption d={d} cap={c} /></Sequence>)}
      {d.segments.map((s, i) => {
        const items: React.ReactNode[] = [];
        if (s.title) {
          const rows = [s.title, ...(s.title2 ? [s.title2] : [])];
          items.push(<Sequence key="tf" from={s.f0} durationInFrames={9}><Flash color="#F2B705" peak={0.8} decay={9} /></Sequence>);
          items.push(<Sequence key="tt" from={s.f0} durationInFrames={s.n} layout="none"><Typewriter rows={rows} y={630} base={104} start={1} /></Sequence>);
          items.push(<Sequence key="ta" from={s.f0 + 2} durationInFrames={s.n - 2} layout="none"><Arrow d={d} f0={s.f0 + 2} tailY={620} /></Sequence>);
          items.push(<Snd key="s1" at={s.f0} src="sfx/jorho-flash.mp3" vol={0.45} />);
          items.push(<Snd key="s2" at={s.f0 + 1} src="sfx/keyboard-typing.mp3" vol={0.3} dur={Math.min(s.n, typeFrames(rows))} />);
        }
        if (s.butthen) {
          items.push(<Sequence key="bt" from={s.f0} durationInFrames={s.n} layout="none"><Typewriter rows={[[['BUT THEN...', 'cyan']]]} y={640} base={96} start={2} /></Sequence>);
          items.push(<Snd key="b1" at={s.f0} src="sfx/ding-2.mp3" vol={0.35} dur={s.n + 12} />);
          items.push(<Snd key="b2" at={s.f0 + 2} src="sfx/keyboard-typing.mp3" vol={0.3} dur={12} />);
        }
        if (s.wait) {
          const st = 6;
          items.push(<Sequence key="w" from={s.f0} durationInFrames={s.n} layout="none"><Typewriter rows={[[[s.wait, 'magenta']]]} y={720} base={84} start={st} /></Sequence>);
          items.push(<Snd key="w1" at={s.f0 + st} src="sfx/keyboard-typing.mp3" vol={0.3} dur={s.wait.length + 2} />);
        }
        if (s.react) {
          const popN = !s.react.label ? Math.min(12, s.n) : !s.react.pop ? 0 : Math.min(20, Math.floor(s.n * 0.35));
          if (popN > 0) items.push(<Sequence key="rp" from={s.f0} durationInFrames={popN} layout="none"><PopText d={d} f0={s.f0} text={s.react.pop!} color="green" size={92} dur={popN} above={0.45} /></Sequence>);
          if (s.react.label) items.push(<Sequence key="rl" from={s.f0 + popN} durationInFrames={s.n - popN} layout="none"><PopText d={d} f0={s.f0 + popN} text={s.react.label!} color={s.react.color} size={62} dur={s.n - popN} /></Sequence>);
          if (popN > 0) items.push(<Snd key="r1" at={s.f0} src="sfx/jorho-pop.mp3" vol={0.5} />);
        }
        if (s.payoff) {
          items.push(<Sequence key="po" from={s.f0} durationInFrames={s.n}><EmojiOverlay code={s.payoff} dur={s.n} /></Sequence>);
          items.push(<Snd key="p1" at={s.f0 - 5} src="sfx/fast-whoosh.mp3" vol={0.5} />);
          items.push(<Snd key="p2" at={s.f0} src="sfx/808-boom.mp3" vol={0.6} />);
        }
        return <React.Fragment key={i}>{items}</React.Fragment>;
      })}
      {/* dialogue (one continuous track; ducked under the title like the reference) */}
      <Audio src={src} volume={(g) => (segAt(d, g).duck ? 0.25 : 1)} />
      {/* music bed */}
      <Audio src={staticFile(d.music.src)} trimBefore={Math.round(d.music.start * VVER1_FPS)} volume={musicVol} />
      {titleSeg && null}
    </AbsoluteFill>
  );
};
