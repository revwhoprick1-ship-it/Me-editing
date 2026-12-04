// Verification & Reference Preview compositions for the decoded poori Alight Motion preset pack
// (footage/deagzzz/preset_poori.xml):
//   1. PooriLab (1080x1920 @ 30fps): 18 preset slots showcasing every CC, transition, shake, and text preset on real footage.
//   2. PooriRefPreview (1080x1300 @ 30fps, 31.2s): clean recreation of preset_poori.xml's own timeline (text & shapes).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender, Img, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, XSStyle, PooriTextPresetId, resolvePooriStyle} from './textStyle';
import {
  clamp01,
  cyclicEase,
  EASE_SNAP_OUT,
  EASE_TEXT_ZOOM_16,
  EASE_TEXT_ZOOM_51,
  EASE_TEXT_ZOOM_74,
  elasticEase,
  evalPooriShake,
  evalPooriSlideBlur,
  lerp,
} from './pooriMath';

const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false);
  const [h] = useState(() => delayRender('poori-lab-fonts'));
  useEffect(() => {
    fontsReady.then(() => { setOk(true); continueRender(h); });
  }, [h]);
  return ok;
};

const MirrorWrap: React.FC<{active: boolean; w: number; h: number; children: React.ReactNode}> = ({active, w, h, children}) => {
  if (!active) return <>{children}</>;
  const dirs: ReadonlyArray<[number, number, number, number]> = [
    [0, -h, 1, -1], [0, h, 1, -1], [-w, 0, -1, 1], [w, 0, -1, 1],
    [-w, -h, -1, -1], [w, -h, -1, -1], [-w, h, -1, -1], [w, h, -1, -1],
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

const CCOverlay: React.FC<{mode: 'cc1' | 'cc2' | 'red' | 'gold'}> = ({mode}) => {
  if (mode === 'red') {
    return (
      <AbsoluteFill style={{pointerEvents: 'none'}}>
        <AbsoluteFill style={{backdropFilter: 'contrast(1.16) brightness(1.06)', background: 'rgba(255,0,0,0.92)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 58% at 50% 48%, rgba(255,65,45,0.28) 0%, transparent 72%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.12) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }
  if (mode === 'gold') {
    return (
      <AbsoluteFill style={{pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,198,64,0.44) 0%, rgba(255,148,18,0.28) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 78% 68% at 50% 44%, rgba(255,232,140,0.42) 0%, rgba(230,145,24,0.26) 48%, rgba(136,79,0,0.16) 78%, transparent 100%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,245,200,0.14) 0%, rgba(40,20,0,0.24) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.14) 0%, rgba(0,0,0,0.22) 100%)', mixBlendMode: 'overlay'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 56% 48% at 50% 47%, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0.06) 56%, transparent 100%)', mixBlendMode: 'soft-light'}} />
      <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(58,248,252,0.10) 0%, transparent 26%, transparent 74%, rgba(120,143,228,0.14) 100%)', mixBlendMode: 'screen'}} />
      {mode === 'cc2' && (
        <>
          <AbsoluteFill style={{background: 'rgba(18,168,185,0.18)', mixBlendMode: 'multiply'}} />
          <AbsoluteFill style={{background: 'rgba(65,155,215,0.20)', mixBlendMode: 'soft-light'}} />
        </>
      )}
    </AbsoluteFill>
  );
};

const Badge: React.FC<{label: string}> = ({label}) => (
  <div
    style={{
      position: 'absolute', left: 36, top: 36, padding: '10px 20px', borderRadius: 10,
      background: 'rgba(0,0,0,0.72)', border: '1px solid rgba(255,255,255,0.28)',
      color: '#fff', fontFamily: 'monospace', fontSize: 28, fontWeight: 700, letterSpacing: '0.03em',
    }}>
    {label}
  </div>
);

const TEXT_SLOTS: ReadonlyArray<{preset: PooriTextPresetId; sample: string; label: string; color?: string}> = [
  {preset: 'poori_text_shine', sample: 'RKO ON THE TABLE!', label: 'L41 poori_text_shine (135° stripes + 2x bevel + 2x edgeglow)'},
  {preset: 'poori_text_gold_aura', sample: '+999 AURA', label: 'G1-L7 poori_text_gold_aura (gold grad + bevel + 2x deepglow)'},
  {preset: 'poori_text_green_stroke', sample: '“W SPEED”', label: 'G2-L10 poori_text_green_stroke (#0f0 + 3px stroke + 2x deepglow)'},
  {preset: 'poori_text_orange', sample: 'PRESET PACK', label: 'L39 poori_text_orange (grad + bevel + randomdisplace + motionblur)'},
  {preset: 'poori_text_wave_pink', sample: 'WAVE SHIMMER', label: 'L40 poori_text_wave_pink (white->magenta + wavewarp2 + 2x edgeglow)'},
  {preset: 'poori_text_rainbow', sample: '14-STOP RGB', label: 'L42 poori_text_rainbow (14-kf solidcolor + yellow bevel + 2x edgeglow)'},
  {preset: 'poori_text_pink', sample: 'MY MOM', label: 'L43 poori_text_pink (#ecb0d4->#ff3ce0 + bevel + deepglow2)'},
  {preset: 'poori_text_fire', sample: 'PURE FIRE', label: 'L44 poori_text_fire (turbulence2 #ea1900/#fff + 2x edgeglow)'},
  {preset: 'poori_text_blue_pop', sample: 'LOOK AT HIM', label: 'L45 poori_text_blue_pop (#0084ff + deepglow2 + elastic spring)'},
  {preset: 'poori_text_red_stroke', sample: "WOULD'VE CAME", label: 'L46 poori_text_red_stroke (#f00 + 3px white stroke + deepglow2)'},
];

export const PooriLab: React.FC = () => {
  const ok = useFonts();
  const f = useCurrentFrame();
  if (!ok) return null;
  const fps = 30;
  const slot = Math.floor(f / 30);
  const lf = f % 30;
  const t = lf / fps;
  const bg = <Img src={staticFile('xs/lab/speed_bg.png')} style={{width: 1080, height: 1920, objectFit: 'cover'}} />;

  // Slots 0..5: CC + Transitions + Shakes
  if (slot === 0) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.12) saturate(1.155) brightness(1.04)'}}>{bg}</AbsoluteFill>
        <CCOverlay mode="cc1" />
        <Badge label={`poori_cc1 (L3-L9) t=${t.toFixed(2)}s`} />
      </AbsoluteFill>
    );
  }
  if (slot === 1) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.13) saturate(1.155) brightness(1.02)'}}>{bg}</AbsoluteFill>
        <CCOverlay mode="cc2" />
        <Badge label={`poori_cc2 (L31-L38) t=${t.toFixed(2)}s`} />
      </AbsoluteFill>
    );
  }
  if (slot === 2) {
    // Group 1: poori_cc red + poori_shake (oscillate3 + shake2 + randomdisplace + swing2 + motionblur4 + mirror tile)
    const span = 0.45;
    const samples = Array.from({length: 5}, (_, i) => evalPooriShake(Math.max(0, t + ((i / 4) - 0.5) * span * 0.08), 1.75, 1.0, 11));
    const mid = samples[2];
    const travel = Math.hypot(samples[4].x - samples[0].x, samples[4].y - samples[0].y);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: travel > 3 ? `blur(${Math.min(10, travel * 0.06).toFixed(1)}px)` : undefined}}>
          {samples.map((sm, idx) => (
            <AbsoluteFill
              key={idx}
              style={{
                opacity: idx === 0 ? 1 : 1 / (idx + 1),
                transform: `translate(${sm.x.toFixed(1)}px, ${sm.y.toFixed(1)}px) rotate(${sm.rot.toFixed(2)}deg) scale(${sm.scale.toFixed(4)})`,
              }}>
              <MirrorWrap active w={1080} h={1920}>{bg}</MirrorWrap>
            </AbsoluteFill>
          ))}
        </AbsoluteFill>
        <CCOverlay mode="red" />
        <Badge label={`poori_cc(red) + poori_shake (G1) y=${mid.y.toFixed(0)}px`} />
      </AbsoluteFill>
    );
  }
  if (slot === 3) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.10) saturate(1.12)'}}>{bg}</AbsoluteFill>
        <CCOverlay mode="gold" />
        <Badge label={`poori_cc(gold) (G2) t=${t.toFixed(2)}s`} />
      </AbsoluteFill>
    );
  }
  if (slot === 4) {
    // Rectangle 2: poori_slide_blur (0.432s vertical whip-slide + mirror tile + 5-sample motionblur4 + exposure +1.01->0)
    const sb = evalPooriSlideBlur(t, 0.432, 'down', 1.0);
    const samples = Array.from({length: 5}, (_, i) => {
      const dt = ((i / 4) - 0.5) * 0.055 * sb.shutterTune;
      return evalPooriSlideBlur(Math.max(0, t + dt), 0.432, 'down', 1.0);
    });
    const travel = Math.hypot(samples[4].dx - samples[0].dx, samples[4].dy - samples[0].dy);
    const bright = Math.pow(2, sb.exposureEv * 0.65);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: `blur(${Math.min(18, travel * 0.032 * Math.min(2.5, sb.shutterTune)).toFixed(1)}px) brightness(${bright.toFixed(3)})`}}>
          {samples.map((sm, idx) => (
            <AbsoluteFill key={idx} style={{opacity: idx === 0 ? 1 : 1 / (idx + 1), transform: `translate(${sm.dx.toFixed(1)}px, ${sm.dy.toFixed(1)}px)`}}>
              <MirrorWrap active w={1080} h={1920}>{bg}</MirrorWrap>
            </AbsoluteFill>
          ))}
        </AbsoluteFill>
        <Badge label={`poori_slide_blur (L13-L18) dy=${sb.dy.toFixed(0)}px EV=+${sb.exposureEv.toFixed(2)}`} />
      </AbsoluteFill>
    );
  }
  if (slot === 5) {
    // poori_wipe: stretchsegment(900) + wipe2(feather=100) + gaussianblur(0.19) in linear-dodge
    const p = clamp01(t / 0.55);
    const sweep = EASE_SNAP_OUT(p);
    const env = Math.sin(p * Math.PI);
    const bandX = lerp(-20, 120, sweep);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        {bg}
        <AbsoluteFill style={{mixBlendMode: 'screen', opacity: env * 0.94}}>
          <AbsoluteFill
            style={{
              background: `linear-gradient(90deg, transparent ${Math.max(0, bandX - 38)}%, #3af8fc88 ${Math.max(0, bandX - 14)}%, rgba(255,255,255,0.96) ${bandX}%, #788fe488 ${Math.min(100, bandX + 14)}%, transparent ${Math.min(100, bandX + 38)}%)`,
              filter: 'blur(22px)',
            }}
          />
        </AbsoluteFill>
        <Badge label={`poori_wipe (L5-L7) p=${p.toFixed(2)}`} />
      </AbsoluteFill>
    );
  }

  // Slots 6..15: All 10 Text Style Presets on real Speed background
  if (slot >= 6 && slot < 6 + TEXT_SLOTS.length) {
    const item = TEXT_SLOTS[slot - 6];
    const st0: XSStyle = {...XS_DEFAULT, size: 84};
    const st = resolvePooriStyle(item.preset, st0, t, 1.0);
    const words = item.sample.split(' ').map((w) => ({t: w, c: item.color ?? 'white', o: 1}));
    let sc = 1;
    if (item.preset === 'poori_text_blue_pop') {
      sc = lerp(0.41, 1.0, elasticEase(clamp01(t / 0.492), 0.31705728, 0.12849265));
    } else if (item.preset === 'poori_text_orange') {
      sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(clamp01(t / 0.49)));
    } else if (item.preset === 'poori_text_red_stroke') {
      sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(clamp01(t / 0.46)));
    } else if (item.preset !== 'poori_text_gold_aura' && item.preset !== 'poori_text_green_stroke') {
      sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / 0.46)));
    }
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'brightness(0.76) contrast(1.08)'}}>{bg}</AbsoluteFill>
        <CCOverlay mode="cc1" />
        <div style={{position: 'absolute', left: 0, width: 1080, top: 1280, transform: `scale(${sc.toFixed(4)})`, transformOrigin: '50% 45%'}}>
          <XSLine t={t} dur={1.0} st={st} gs={words} seed={slot * 13} preset={item.preset} />
        </div>
        <Badge label={item.label} />
      </AbsoluteFill>
    );
  }

  // Slot 16: poori_zoom (elastic) + poori_wave
  if (slot === 16) {
    const z = lerp(0.84, 1.08, elasticEase(clamp01(t / 0.55), 0.31705728, 0.12849265));
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{transform: `scale(${z.toFixed(4)})`}}>
          <MirrorWrap active w={1080} h={1920}>{bg}</MirrorWrap>
        </AbsoluteFill>
        <Badge label={`poori_zoom (elastic) z=${z.toFixed(3)}`} />
      </AbsoluteFill>
    );
  }

  // Slot 17: poori_flicker
  const k = cyclicEase(t, 0.06696429, 1.0);
  const evVal = lerp(-0.13, 0.14, k);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {bg}
      <AbsoluteFill style={{background: evVal > 0 ? '#fff' : '#000', mixBlendMode: evVal > 0 ? 'screen' : 'multiply', opacity: Math.abs(evVal)}} />
      <Badge label={`poori_flicker EV=${evVal >= 0 ? '+' : ''}${evVal.toFixed(2)}`} />
    </AbsoluteFill>
  );
};

// Reference Preview: Clean recreation of footage/deagzzz/preset_poori.xml's own 1080x1300 timeline (31.215s @ 30fps)
export const PooriRefPreview: React.FC = () => {
  const ok = useFonts();
  const f = useCurrentFrame();
  if (!ok) return null;
  const t = f / 30;

  // Placeholder card for missing Android media URIs (clean portrait gradient + Speed frame)
  const mediaCard = (title: string) => (
    <AbsoluteFill>
      <Img src={staticFile('xs/lab/speed_bg.png')} style={{width: 1080, height: 1300, objectFit: 'cover'}} />
      <div style={{position: 'absolute', right: 24, bottom: 24, padding: '6px 14px', background: 'rgba(0,0,0,0.65)', color: '#ddd', fontFamily: 'monospace', fontSize: 22, borderRadius: 6}}>
        {title}
      </div>
    </AbsoluteFill>
  );

  // 0.000 - 3.882 s: Media 0/1/2 + cc1 - poori am
  if (t < 3.883) {
    const label = t < 1.75 ? '0.00-3.88s: cc1 - poori am (Media 0)' : t < 2.933 ? '0.00-3.88s: cc1 - poori am (Media 1)' : '0.00-3.88s: cc1 - poori am (Media 2)';
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.12) saturate(1.155) brightness(1.04)'}}>{mediaCard(label)}</AbsoluteFill>
        <CCOverlay mode="cc1" />
      </AbsoluteFill>
    );
  }

  // 3.883 - 5.633 s: Group 1 (+999 AURA, Red ChannelMap CC, poori_shake, poori_slide_blur 0..0.432s, simplestars2 preview)
  if (t < 5.650) {
    const lt = t - 3.883;
    const sh = evalPooriShake(lt, 1.75, 1.0, 1);
    const sb = lt < 0.432 ? evalPooriSlideBlur(lt, 0.432, 'down', 1.0) : {dx: 0, dy: 0, exposureEv: 0, shutterTune: 0};
    const bright = Math.pow(2, sb.exposureEv * 0.65);
    const stars = Array.from({length: 23}, (_, i) => ({
      x: ((i * 193 + 65) % 1020) + 30,
      y: (((i * 271) % 1200) - lt * 130 + 1300) % 1300,
      r: 3 + (i % 3) * 2,
    }));
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill
          style={{
            transform: `translate(${(sh.x + sb.dx).toFixed(1)}px, ${(sh.y + sb.dy).toFixed(1)}px) rotate(${sh.rot.toFixed(2)}deg) scale(${sh.scale.toFixed(4)})`,
            filter: `brightness(${bright.toFixed(3)})`,
          }}>
          <MirrorWrap active w={1080} h={1300}>
            {mediaCard('3.88-5.63s: Group 1 (Red CC + Shake + SlideBlur)')}
            <CCOverlay mode="red" />
            <div style={{position: 'absolute', left: 0, width: 1080, top: 820}}>
              <XSLine t={lt} dur={1.75} st={{...XS_DEFAULT, size: 96}} gs={[{t: '+999', c: 'white', o: 1}, {t: 'AURA', c: 'white', o: 1}]} preset="poori_text_gold_aura" />
            </div>
          </MirrorWrap>
        </AbsoluteFill>
        {/* L11 simplestars2 (preview-only recreation of XML) */}
        <AbsoluteFill style={{mixBlendMode: 'screen', pointerEvents: 'none'}}>
          {stars.map((s, i) => (
            <div key={i} style={{position: 'absolute', left: s.x, top: s.y, width: s.r * 2, height: s.r * 2, borderRadius: '50%', background: '#fff', boxShadow: '0 0 8px #fff', opacity: 0.78}} />
          ))}
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }

  // 5.650 - 9.532 s: cc2 - poori am
  if (t < 9.533) {
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'contrast(1.13) saturate(1.155) brightness(1.02)'}}>{mediaCard('5.65-9.53s: cc2 - poori am (Cool Teal CC)')}</AbsoluteFill>
        <CCOverlay mode="cc2" />
      </AbsoluteFill>
    );
  }

  // 9.533 - 11.549 s: Group 2 (“W SPEED”, Gold Aura CC, poori_shake, poori_slide_blur 0..0.432s)
  if (t < 11.550) {
    const lt = t - 9.533;
    const sh = evalPooriShake(lt, 2.016, 1.0, 2);
    const sb = lt < 0.432 ? evalPooriSlideBlur(lt, 0.432, 'down', 1.0) : {dx: 0, dy: 0, exposureEv: 0, shutterTune: 0};
    const bright = Math.pow(2, sb.exposureEv * 0.65);
    return (
      <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill
          style={{
            transform: `translate(${(sh.x + sb.dx).toFixed(1)}px, ${(sh.y + sb.dy).toFixed(1)}px) rotate(${sh.rot.toFixed(2)}deg) scale(${sh.scale.toFixed(4)})`,
            filter: `brightness(${bright.toFixed(3)})`,
          }}>
          <MirrorWrap active w={1080} h={1300}>
            {mediaCard('9.53-11.55s: Group 2 (Gold CC + W SPEED)')}
            <CCOverlay mode="gold" />
            <div style={{position: 'absolute', left: 0, width: 1080, top: 820}}>
              <XSLine t={lt} dur={2.016} st={{...XS_DEFAULT, size: 96}} gs={[{t: '“W', c: 'white', o: 1}, {t: 'SPEED”', c: 'white', o: 1}]} preset="poori_text_green_stroke" />
            </div>
          </MirrorWrap>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }

  // 13.850 - 31.215 s: All 8 XML text showcase layers ("“Preset after 100 like”") on pure #000000 canvas
  const textLayers: ReadonlyArray<{t0: number; t1: number; preset: PooriTextPresetId; tag: string}> = [
    {t0: 13.850, t1: 15.865, preset: 'poori_text_orange', tag: 'L39 13.85-15.87s: Orange + RandomDisplace + MotionBlur'},
    {t0: 15.950, t1: 17.965, preset: 'poori_text_wave_pink', tag: 'L40 15.95-17.97s: White->Magenta + WaveWarp2 + 2x EdgeGlow'},
    {t0: 18.033, t1: 20.048, preset: 'poori_text_shine', tag: 'L41 18.03-20.05s: Amber + 2x Bevel + 135° Stripes Moving Shine'},
    {t0: 20.200, t1: 22.416, preset: 'poori_text_rainbow', tag: 'L42 20.20-22.42s: 14-Stop Rainbow + Yellow Bevel + 2x EdgeGlow'},
    {t0: 22.600, t1: 24.615, preset: 'poori_text_pink', tag: 'L43 22.60-24.62s: Blush->Hot Pink + Bevel + DeepGlow2'},
    {t0: 24.683, t1: 26.849, preset: 'poori_text_fire', tag: 'L44 24.68-26.85s: Turbulence2 Red/White Fire + 2x EdgeGlow'},
    {t0: 27.016, t1: 29.031, preset: 'poori_text_blue_pop', tag: 'L45 27.02-29.03s: Electric Blue + Elastic Spring Pop'},
    {t0: 29.200, t1: 31.215, preset: 'poori_text_red_stroke', tag: 'L46 29.20-31.22s: Red + 3px White Stroke + DeepGlow2'},
  ];

  const active = textLayers.find((x) => t >= x.t0 && t <= x.t1);
  if (!active) return <AbsoluteFill style={{background: '#000'}} />;
  const lt = t - active.t0;
  const dur = active.t1 - active.t0;
  const words = ['“Preset', 'after', '100', 'like”'].map((w) => ({
    t: w,
    c: active.preset === 'poori_text_shine' ? '#ff8e00' : 'white',
    o: 1,
  }));
  let sc = 1;
  if (active.preset === 'poori_text_blue_pop') sc = lerp(0.379, 0.923, elasticEase(clamp01(lt / 0.492), 0.31705728, 0.12849265));
  else if (active.preset === 'poori_text_orange') sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(clamp01(lt / (dur * 0.4923))));
  else if (active.preset === 'poori_text_red_stroke') sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(clamp01(lt / (dur * 0.4591))));
  else if (active.preset === 'poori_text_pink') sc = lerp(0.529, 1.0, EASE_TEXT_ZOOM_74(clamp01(lt / (dur * 0.4174))));
  else sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(clamp01(lt / (dur * 0.4591))));

  return (
    <AbsoluteFill style={{background: '#000'}}>
      <div style={{position: 'absolute', left: 0, width: 1080, top: 585, transform: `scale(${sc.toFixed(4)})`, transformOrigin: '50% 50%'}}>
        <XSLine t={lt} dur={dur} st={{...XS_DEFAULT, size: 78}} gs={words} seed={Math.round(active.t0 * 10)} preset={active.preset} />
      </div>
      <Badge label={active.tag} />
    </AbsoluteFill>
  );
};
