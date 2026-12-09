// Still sheets of every text preset in the kit (vipfx pack, Speed Edits pack, poori pack, per-word fonts), over a real a7 frame.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender, Img, staticFile} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, TextPresetId, Glyph} from './textStyle';

const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));

type Row = {label: string; preset?: TextPresetId; gs: Glyph[]};
const g = (t: string, c = 'white'): Glyph => ({t, c, o: 1});

export const SHEETS: Record<string, Row[]> = {
  vipfx: [
    {label: 'vipfx_text (house caption)', preset: 'vipfx_text', gs: [g('BEEN'), g('BARKING', 'yellow')]},
    {label: 'L0 Pop Up', preset: 'vipfx_text_popup', gs: [g('LOOK'), g('AT HIM', 'cyan')]},
    {label: 'L1 Scale Up/Down (moving stripes)', preset: 'vipfx_text_scale', gs: [g('SINCE'), g('A KID', 'yellow')]},
    {label: 'L2 Fade In/Out', preset: 'vipfx_text_fade', gs: [g('ALWAYS'), g('DANCING', 'orange')]},
    {label: 'L3 Color Change', preset: 'vipfx_text_colorchange', gs: [g('COLOR'), g('CHANGE', 'green')]},
    {label: 'L4 Money Pop-Up', preset: 'vipfx_text_money', gs: [g('$1,000', 'pink')]},
    {label: 'L5 *Moment of Realization*', preset: 'vipfx_text_realization', gs: [g('*SAME PERSON*', 'cyan')]},
    {label: 'L6 Texture', preset: 'vipfx_text_texture', gs: [g('TEXTURE'), g('TEXT', 'red')]},
    {label: 'L7 Text with Stroke', preset: 'vipfx_text_stroke', gs: [g('PERSONALITY', 'red_outline')]},
  ],
  se: [
    {label: 'se_text1 (Speed Edits Group 1)', preset: 'se_text1', gs: [g("I'VE BEEN"), g('BARKING', 'red_outline')]},
    {label: 'se_text2 (Group and Mask, wave warp)', preset: 'se_text2', gs: [g('SINCE I WAS'), g('A KID', 'green')]},
    {label: 'se_text3 (Group 2, ridges shimmer)', preset: 'se_text3', gs: [g('"ARE YOU', 'cyan'), g('KIDDING ME?"', 'cyan')]},
    {label: 'se_text4 (Group 2 + wave, crimson stroke)', preset: 'se_text4', gs: [g('PERSONALITY', 'red_outline')]},
    {label: 'se_text5 (*Text* wipe)', preset: 'se_text5', gs: [g('*NEVER CHANGED*', 'yellow')]},
  ],
  poori: [
    {label: 'poori_text', preset: 'poori_text', gs: [g('POORI'), g('TEXT', 'yellow')]},
    {label: 'poori_text_shine', preset: 'poori_text_shine', gs: [g('SHINE'), g('TEXT', 'yellow')]},
    {label: 'poori_text_gold_aura', preset: 'poori_text_gold_aura', gs: [g('GOLD AURA', 'yellow')]},
    {label: 'poori_text_green_stroke', preset: 'poori_text_green_stroke', gs: [g('GREEN'), g('STROKE', 'green')]},
    {label: 'poori_text_orange', preset: 'poori_text_orange', gs: [g('ORANGE', 'orange')]},
    {label: 'poori_text_wave_pink', preset: 'poori_text_wave_pink', gs: [g('WAVE PINK', 'pink')]},
    {label: 'poori_text_rainbow', preset: 'poori_text_rainbow', gs: [g('RAINBOW', 'yellow:rainbow')]},
    {label: 'poori_text_pink', preset: 'poori_text_pink', gs: [g('PINK', 'pink')]},
    {label: 'poori_text_fire', preset: 'poori_text_fire', gs: [g('FIRE', 'orange')]},
    {label: 'poori_text_blue_pop', preset: 'poori_text_blue_pop', gs: [g('BLUE POP', 'cyan')]},
    {label: 'poori_text_red_stroke', preset: 'poori_text_red_stroke', gs: [g('RED STROKE', 'red_outline')]},
  ],
  fonts: [
    {label: 'a7 mix: Montserrat white + Poppins italic', preset: 'vipfx_text', gs: [g('I HAVE', 'white:mont'), g('SINCE I WAS A KID', 'green:italic:poppins')]},
    {label: 'a7 mix: LEMON MILK red outline', preset: 'vipfx_text', gs: [g("I'VE BEEN", 'white:mont'), g('BARKING', 'red_outline:lemon')]},
    {label: 'a7 mix: Baloo rounded', preset: 'vipfx_text', gs: [g('I HAVE', 'white:mont'), g('VIDEOS', 'yellow:baloo')]},
    {label: 'a7 mix: Poppins Black', preset: 'vipfx_text', gs: [g('SAY', 'white:mont'), g('SPEED', 'yellow:italic:poppinsblack')]},
    {label: 'Fredoka', preset: 'vipfx_text', gs: [g('???', 'yellow:fredoka')]},
    {label: 'Luckiest Guy', preset: 'vipfx_text', gs: [g('LUCKIEST', 'white:luckiest'), g('GUY', 'yellow:luckiest')]},
  ],
};

export const sheetHeight = (k: string) => 120 + SHEETS[k].length * 200;

export const PresetSheet: React.FC<{sheet: string}> = ({sheet}) => {
  const [ok, setOk] = useState(false);
  const [h] = useState(() => delayRender('sheet-fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  if (!ok) return null;
  const rows = SHEETS[sheet];
  return (
    <AbsoluteFill style={{background: '#111'}}>
      <Img src={staticFile('xs/lab/sheetbg.jpg')} style={{position: 'absolute', width: 1080, height: '100%', objectFit: 'cover', opacity: 0.85}} />
      <div style={{position: 'absolute', left: 30, top: 30, color: '#fff', fontFamily: 'monospace', fontSize: 34, fontWeight: 700, background: 'rgba(0,0,0,0.7)', padding: '6px 14px'}}>
        {sheet.toUpperCase()} TEXT PRESETS
      </div>
      {rows.map((r, i) => (
        <div key={i} style={{position: 'absolute', left: 0, top: 120 + i * 200, width: 1080, height: 200}}>
          <div style={{position: 'absolute', left: 30, top: 6, color: '#fff', fontFamily: 'monospace', fontSize: 24, background: 'rgba(0,0,0,0.72)', padding: '3px 10px'}}>{r.label}</div>
          <div style={{position: 'absolute', left: 0, top: 70, width: 1080}}>
            <XSLine gs={r.gs} t={1.0} dur={2.0} st={{...XS_DEFAULT, size: 74}} preset={r.preset} seed={i} />
          </div>
        </div>
      ))}
    </AbsoluteFill>
  );
};
