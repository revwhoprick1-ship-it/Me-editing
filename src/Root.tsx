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
    <Composition id="SQ-k1" component={VVER1} defaultProps={{project: 'k1', square: true, hook: ["5 strangers. 1 of them is an AI.", "Find it and kill it… or never leave 🔒"]}} durationInFrames={PROJECTS.k1.frames} fps={PROJECTS.k1.fps} width={1080} height={1920} />
    <Composition id="SQ-k2" component={VVER1} defaultProps={{project: 'k2', square: true, hook: ["She helped build the killer AI…", "now she's locked in a room with it 😨"]}} durationInFrames={PROJECTS.k2.frames} fps={PROJECTS.k2.fps} width={1080} height={1920} />
    <Composition id="SQ-k3" component={VVER1} defaultProps={{project: 'k3', square: true, hook: ["60 seconds to prove you're human", "or they pull the trigger 🔫"]}} durationInFrames={PROJECTS.k3.frames} fps={PROJECTS.k3.fps} width={1080} height={1920} />
    <Composition id="SQ-k4" component={VVER1} defaultProps={{project: 'k4', square: true, hook: ["They killed the wrong person…", "and the AI is still in the room 🤖"]}} durationInFrames={PROJECTS.k4.frames} fps={PROJECTS.k4.fps} width={1080} height={1920} />
    <Composition id="SQ-k5" component={VVER1} defaultProps={{project: 'k5', square: true, hook: ["She put a gun to her own head", "to prove she's not the AI 💔"]}} durationInFrames={PROJECTS.k5.frames} fps={PROJECTS.k5.fps} width={1080} height={1920} />
    <Composition id="VVER1-rr3-square" component={VVER1} defaultProps={{project: 'rr3', square: true, hook: ['He put a gun to his own head', 'to prove he isn\'t the robot 😨']}}
      durationInFrames={PROJECTS.rr3.frames} fps={PROJECTS.rr3.fps} width={1080} height={1920} />
  </>
);
