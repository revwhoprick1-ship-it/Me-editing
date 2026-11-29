import {Composition} from 'remotion';
import {Main} from './Main';
import {TestEdit, TEST_EDIT_FRAMES} from './testedit/TestEdit';
import {LJClip, CLIPS, outFrames} from './lj/LJClip';
import {VVER1, PROJECTS} from './vver1/VVER1';

// Add compositions here. Main is an empty vertical canvas to start from.
export const Root: React.FC = () => (
  <>
    <Composition id="Main" component={Main} durationInFrames={30 * 15} fps={30} width={1080} height={1920} />
    <Composition id="TestEdit" component={TestEdit} durationInFrames={TEST_EDIT_FRAMES} fps={30} width={1080} height={1920} />
    {Object.values(CLIPS).map((c) => (
      <Composition key={c.id} id={`LJ-${c.id}`} component={LJClip} defaultProps={{id: c.id}} durationInFrames={outFrames(c)} fps={c.fps ?? 30} width={1080} height={1920} />
    ))}
    {Object.values(PROJECTS).map((p) => (
      <Composition key={p.name} id={`VVER1-${p.name}`} component={VVER1} defaultProps={{project: p.name}} durationInFrames={p.frames} fps={p.fps} width={1080} height={1920} />
    ))}
    <Composition id="VVER1-rr3-square" component={VVER1} defaultProps={{project: 'rr3', square: true, hook: [[['WOULD A', 'white'], ['ROBOT', 'red']], [['PULL THE TRIGGER?', 'yellow']]] as [string, string][][]}}
      durationInFrames={PROJECTS.rr3.frames} fps={PROJECTS.rr3.fps} width={1080} height={1920} />
  </>
);
