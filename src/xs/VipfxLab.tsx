// Verification showcase composition for all vipfx IshowSpeed Editing Pack presets:
// 17 slots (30 frames each @ 30fps) covering all 4 CC modes, 2 shakes, 2 transition packs + snow, 8 text presets, and Circle Effect.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, XSStyle, VipfxTextPresetId, resolvePooriStyle} from './textStyle';
import {
  clamp01,
  EASE_TEXT_ZOOM_74,
  EASE_VIPFX_CIRCLE,
  EASE_VIPFX_COLOR_SCALE,
  EASE_VIPFX_SCALE_UP,
  elasticEase,
  evalVipfxShake1,
  evalVipfxShake2,
  lerp,
} from './pooriMath';

const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false);
  const [h] = useState(() => delayRender('vipfx-lab-fonts'));
  useEffect(() => {
    fontsReady.then(() => { setOk(true); continueRender(h); });
  }, [h]);
  return ok;
};

const MirrorWrap: React.FC<{active: boolean; children: React.ReactNode}> = ({active, children}) => {
  if (!active) return <>{children}</>;
  const dirs: ReadonlyArray<[number, number, number, number]> = [
    [0, -1920, 1, -1], [0, 1920, 1, -1], [-1080, 0, -1, 1], [1080, 0, -1, 1],
    [-1080, -1920, -1, -1], [1080, -1920, -1, -1], [-1080, 1920, -1, -1], [1080, 1920, -1, -1],
  ];
  return (
    <AbsoluteFill style={{overflow: 'visible'}}>
      {dirs.map(([ox, oy, sx, sy], i) => (
        <AbsoluteFill key={i} style={{transform: `translate(${ox}px, ${oy}px) scale(${sx}, ${sy})`}}>
          {children}
        </AbsoluteFill>
      ))}
      <AbsoluteFill>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};

const Badge: React.FC<{label: string}> = ({label}) => (
  <div
    style={{
      position: 'absolute', left: 32, top: 32, padding: '10px 18px', borderRadius: 10,
      background: 'rgba(0,0,0,0.74)', border: '1px solid rgba(255,255,255,0.28)',
      color: '#fff', fontFamily: 'monospace', fontSize: 26, fontWeight: 700,
    }}>
    {label}
  </div>
);

const VIPFX_TEXT_SLOTS: ReadonlyArray<{preset: VipfxTextPresetId; sample: string; label: string; color?: string}> = [
  {preset: 'vipfx_text_popup', sample: 'LOOK AT HIM', label: 'Texts L0: vipfx_text_popup (#0092c7 + elastic)'},
  {preset: 'vipfx_text_scale', sample: 'RKO ON THE TABLE!', label: 'Texts L1: vipfx_text_scale (#fdf418 + 135° stripes)'},
  {preset: 'vipfx_text_fade', sample: 'FADE IN TEXT', label: 'Texts L2: vipfx_text_fade (#cd2d00 + tracking)'},
  {preset: 'vipfx_text_colorchange', sample: 'COLOR CHANGE', label: 'Texts L3: vipfx_text_colorchange (9-stop RGB)'},
  {preset: 'vipfx_text_money', sample: 'MOM A HOUSE', label: 'Texts L4: vipfx_text_money (slam elastic + 2x bevel)'},
  {preset: 'vipfx_text_realization', sample: '*MOMENT OF TRUTH*', label: 'Texts L5: vipfx_text_realization (blue wavewarp)'},
  {preset: 'vipfx_text_texture', sample: 'PURE FIRE', label: 'Texts L6: vipfx_text_texture (turbulence2 red/white)'},
  {preset: 'vipfx_text_stroke', sample: "WOULD'VE CAME", label: 'Texts L7: vipfx_text_stroke (#f00 + 2.5px white)'},
];

export const VipfxLab: React.FC = () => {
  const ok = useFonts();
  const f = useCurrentFrame();
  if (!ok) return null;
  const slot = Math.floor(f / 30);
  const lf = f % 30;
  const t = lf / 30;
  const bg = <Img src={staticFile('xs/lab/speed_bg.png')} style={{width: 1080, height: 1920, objectFit: 'cover'}} />;

  if (slot === 0) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.14) saturate(1.22) brightness(1.04)'}}>{bg}</AbsoluteFill>
        <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.46) 0%, rgba(0,0,0,0.10) 42%, transparent 72%)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(110,195,245,0.12) 0%, rgba(45,105,180,0.08) 100%)', mixBlendMode: 'overlay'}} />
        <Badge label="vipfx_cc1 (CC+SHAKE #1 L3-L13)" />
      </AbsoluteFill>
    );
  }
  if (slot === 1) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.15) saturate(1.18) brightness(1.06)'}}>{bg}</AbsoluteFill>
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 72% 62% at 50% 44%, rgba(255,215,170,0.22) 0%, rgba(255,95,45,0.14) 55%, transparent 100%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.18) 0%, rgba(136,136,136,0.24) 100%)', mixBlendMode: 'soft-light'}} />
        <Badge label="vipfx_cc1_aura (CC+SHAKE #1 L20-L25)" />
      </AbsoluteFill>
    );
  }
  if (slot === 2) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.13) saturate(1.12) brightness(1.04)'}}>{bg}</AbsoluteFill>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,232,196,0.12) 0%, rgba(25,35,68,0.16) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 50% at 15% 22%, rgba(140,30,246,0.16) 0%, transparent 68%)', mixBlendMode: 'screen'}} />
        <Badge label="vipfx_cc2 (CC+SHAKE #2 L3-L9)" />
      </AbsoluteFill>
    );
  }
  if (slot === 3) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.18) saturate(0.82) brightness(1.02)'}}>{bg}</AbsoluteFill>
        <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.48) 0%, transparent 55%)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 60% at 50% 46%, rgba(255,140,150,0.14) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
        <Badge label="vipfx_cc2_dark (CC+SHAKE #2 L11-L25)" />
      </AbsoluteFill>
    );
  }
  if (slot === 4) {
    const sh = evalVipfxShake1(t, 2.016, 1.0, 1);
    const bright = Math.pow(2, sh.exposureEv * 0.52);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill
          style={{
            transform: `translate(${sh.x.toFixed(1)}px, ${sh.y.toFixed(1)}px) rotate(${sh.rot.toFixed(2)}deg) scale(${sh.scale.toFixed(4)})`,
            filter: `blur(${sh.blurPx.toFixed(1)}px) brightness(${bright.toFixed(3)})`,
          }}>
          <MirrorWrap active>{bg}</MirrorWrap>
        </AbsoluteFill>
        <Sequence from={120} durationInFrames={30}>
          <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.78}}>
            <OffthreadVideo src={staticFile('xs/vipfx/snow.mp4')} startFrom={45} muted style={{width: 1080, height: 1920, objectFit: 'cover'}} />
          </AbsoluteFill>
        </Sequence>
        <Badge label={`vipfx_shake1 + snow.mp4 (x=${sh.x.toFixed(0)} sc=${sh.scale.toFixed(2)})`} />
      </AbsoluteFill>
    );
  }
  if (slot === 5) {
    const sh = evalVipfxShake2(t, 2.016, 1.0, 2);
    const bright = Math.pow(2, sh.exposureEv * 0.48);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill
          style={{
            transform: `translate(${sh.x.toFixed(1)}px, ${sh.y.toFixed(1)}px) rotate(${sh.rot.toFixed(2)}deg) scale(${sh.scale.toFixed(4)})`,
            filter: `blur(${sh.blurPx.toFixed(1)}px) brightness(${bright.toFixed(3)})`,
          }}>
          <MirrorWrap active>{bg}</MirrorWrap>
        </AbsoluteFill>
        <Badge label={`vipfx_shake2 (disp=${sh.x.toFixed(0)},${sh.y.toFixed(0)} blur=${sh.blurPx.toFixed(1)})`} />
      </AbsoluteFill>
    );
  }
  if (slot === 6) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        {bg}
        <Sequence from={180} durationInFrames={30}>
          <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.95}}>
            <OffthreadVideo src={staticFile('xs/vipfx/trans/bluegreen/04.mp4')} muted style={{width: 1080, height: 1920, objectFit: 'cover'}} />
          </AbsoluteFill>
        </Sequence>
        <Badge label={`vipfx_trans bluegreen #04 (screen blend)`} />
      </AbsoluteFill>
    );
  }
  if (slot === 7) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        {bg}
        <Sequence from={210} durationInFrames={30}>
          <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.95}}>
            <OffthreadVideo src={staticFile('xs/vipfx/trans/purplegold/04.mp4')} muted style={{width: 1080, height: 1920, objectFit: 'cover'}} />
          </AbsoluteFill>
        </Sequence>
        <Badge label={`vipfx_trans purplegold #04 (screen blend)`} />
      </AbsoluteFill>
    );
  }
  if (slot >= 8 && slot < 8 + VIPFX_TEXT_SLOTS.length) {
    const item = VIPFX_TEXT_SLOTS[slot - 8];
    const st0: XSStyle = {...XS_DEFAULT, size: 82};
    const st = resolvePooriStyle(item.preset, st0, t, 1.0);
    const words = item.sample.split(' ').map((w) => ({t: w, c: item.color ?? 'white', o: 1}));
    let sc = 1;
    if (item.preset === 'vipfx_text_popup') sc = lerp(0.76, 1.0, elasticEase(clamp01(t / 0.325), 0.3580729, 0.135));
    else if (item.preset === 'vipfx_text_scale') sc = lerp(0.65, 1.0, EASE_VIPFX_SCALE_UP(clamp01(t / 0.37)));
    else if (item.preset === 'vipfx_text_money') sc = lerp(1.42, 1.0, elasticEase(clamp01(t / 0.458), 0.35416666, 0.14));
    else if (item.preset === 'vipfx_text_colorchange') sc = lerp(0.87, 1.0, EASE_VIPFX_COLOR_SCALE(clamp01(t / 0.58)));
    else if (item.preset === 'vipfx_text_texture') sc = lerp(0.87, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / 0.74)));
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'brightness(0.76) contrast(1.08)'}}>{bg}</AbsoluteFill>
        <div style={{position: 'absolute', left: 0, width: 1080, top: 1280, transform: `scale(${sc.toFixed(4)})`, transformOrigin: '50% 45%'}}>
          <XSLine t={t} dur={1.0} st={st} gs={words} seed={slot * 17} preset={item.preset} />
        </div>
        <Badge label={item.label} />
      </AbsoluteFill>
    );
  }
  // Slot 16: vipfx_circle (Texts L8 23-ray rotating sunburst ring)
  const rotDeg = lerp(5.49, 108.66, EASE_VIPFX_CIRCLE(t));
  const rays = 23;
  const wedges = Array.from({length: rays}, (_, i) => {
    const a0 = (i / rays) * Math.PI * 2, a1 = ((i + 0.5) / rays) * Math.PI * 2;
    const x1 = 100 + 92 * Math.cos(a0), y1 = 100 + 92 * Math.sin(a0);
    const x2 = 100 + 92 * Math.cos(a1), y2 = 100 + 92 * Math.sin(a1);
    const x3 = 100 + 80 * Math.cos(a1), y3 = 100 + 80 * Math.sin(a1);
    const x4 = 100 + 80 * Math.cos(a0), y4 = 100 + 80 * Math.sin(a0);
    return `M ${x1.toFixed(1)} ${y1.toFixed(1)} A 92 92 0 0 1 ${x2.toFixed(1)} ${y2.toFixed(1)} L ${x3.toFixed(1)} ${y3.toFixed(1)} A 80 80 0 0 0 ${x4.toFixed(1)} ${y4.toFixed(1)} Z`;
  });
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {bg}
      <svg
        width={420} height={420} viewBox="0 0 200 200"
        style={{
          position: 'absolute', left: 540 - 210, top: 760 - 210, overflow: 'visible',
          transform: `rotate(${rotDeg.toFixed(2)}deg)`,
          filter: 'drop-shadow(0 0 8px #ff7200) drop-shadow(0 0 22px #ff7200cc) drop-shadow(0 0 42px #ff720088)',
        }}>
        {wedges.map((dPath, idx) => <path key={idx} d={dPath} fill="#ff7200" stroke="rgba(255,255,255,0.45)" strokeWidth={0.8} />)}
      </svg>
      <Badge label={`Texts L8: vipfx_circle (23-ray sunburst rot=${rotDeg.toFixed(1)}°)`} />
    </AbsoluteFill>
  );
};
