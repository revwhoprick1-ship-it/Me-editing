// Text lab: renders our caption layers on a reference frame (upscaled to 1080 wide) under the ref's own text,
// so both can be compared at the ref's resolution. Used to tune the xstariix text style number by number.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender, Img, staticFile} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XSStyle, XS_DEFAULT} from './textStyle';

const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));

export type LabProps = {bg: string; y: number; lines: [string, string][][]; style?: Partial<XSStyle>; t?: number};
export const TextLab: React.FC<LabProps> = ({bg, y, lines, style, t = 0}) => {
  const [h] = useState(() => delayRender('fonts')); const [ok, setOk] = useState(false);
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  const st = {...XS_DEFAULT, ...(style ?? {})};
  return (
    <AbsoluteFill>
      <Img src={staticFile(bg)} style={{width: 1080, height: 1440}} />
      {ok && <div style={{position: 'absolute', left: 0, top: y, width: 1080}}>
        {lines.map((l, i) => <XSLine key={i} st={st} t={t} seed={i} gs={l.map(([w, c]) => ({t: w, c, o: 1}))} />)}
      </div>}
    </AbsoluteFill>
  );
};
