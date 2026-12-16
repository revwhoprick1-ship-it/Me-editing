import {Composition} from 'remotion';
import {Main} from './Main';
import {TestEdit, TEST_EDIT_FRAMES} from './testedit/TestEdit';
import {LJClip, CLIPS, outFrames} from './lj/LJClip';
import {VVER1, PROJECTS} from './vver1/VVER1';
import {XSF, FPROJECTS, FData} from './xs/XSF';
import {SigmaOhio} from './sigma/SigmaOhio';
import {SIGMA} from './sigma/projects';
import tjr12 from './xs/tjr12.json';
if (!FPROJECTS.tjr12) FPROJECTS.tjr12 = tjr12 as unknown as FData;
import {TextLab} from './xs/TextLab';
import {PooriLab, PooriRefPreview} from './xs/PooriLab';
import {VipfxLab} from './xs/VipfxLab';
import {PresetSheet, SHEETS, sheetHeight} from './xs/PresetSheet';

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
    <Composition id="WD-w1" component={VVER1} defaultProps={{project: 'w1', wide: true, hook: ["One of them is an AI.", "Kill it… or no one gets out 🔒"]}} durationInFrames={PROJECTS.w1.frames} fps={PROJECTS.w1.fps} width={1080} height={1920} />
    <Composition id="WD-w2" component={VVER1} defaultProps={{project: 'w2', wide: true, hook: ["She helped build the killer AI…", "now she's trapped in a room with it 😨"]}} durationInFrames={PROJECTS.w2.frames} fps={PROJECTS.w2.fps} width={1080} height={1920} />
    <Composition id="WD-w3" component={VVER1} defaultProps={{project: 'w3', wide: true, hook: ["Prove you're human in 60 seconds", "or they'll pull the trigger 🔫"]}} durationInFrames={PROJECTS.w3.frames} fps={PROJECTS.w3.fps} width={1080} height={1920} />
    <Composition id="WD-w4" component={VVER1} defaultProps={{project: 'w4', wide: true, hook: ["They had to kill the AI…", "but they shot the wrong person 😳"]}} durationInFrames={PROJECTS.w4.frames} fps={PROJECTS.w4.fps} width={1080} height={1920} />
    <Composition id="WD-w5" component={VVER1} defaultProps={{project: 'w5', wide: true, hook: ["1 bullet. 6 chambers.", "Would an AI ever risk it? 🤖"]}} durationInFrames={PROJECTS.w5.frames} fps={PROJECTS.w5.fps} width={1080} height={1920} />
    <Composition id="WD-x1" component={VVER1} defaultProps={{project: 'x1', wide: true, hook: ["They woke up trapped with an AI…", "and the cop just grabbed the gun 🔫"]}} durationInFrames={PROJECTS.x1.frames} fps={PROJECTS.x1.fps} width={1080} height={1920} />
    <Composition id="WD-x2" component={VVER1} defaultProps={{project: 'x2', wide: true, hook: ["To escape they must kill the AI…", "so he aimed the gun at her 😨"]}} durationInFrames={PROJECTS.x2.frames} fps={PROJECTS.x2.fps} width={1080} height={1920} />
    <Composition id="WD-x3" component={VVER1} defaultProps={{project: 'x3', wide: true, hook: ["Kill the AI or never leave…", "then the gun hit the floor 😳"]}} durationInFrames={PROJECTS.x3.frames} fps={PROJECTS.x3.fps} width={1080} height={1920} />
    <Composition id="WD-x4" component={VVER1} defaultProps={{project: 'x4', wide: true, hook: ["He pulled the trigger", "to prove he's not the AI 💀"]}} durationInFrames={PROJECTS.x4.frames} fps={PROJECTS.x4.fps} width={1080} height={1920} />
    <Composition id="WD-x5" component={VVER1} defaultProps={{project: 'x5', wide: true, hook: ["Her turn to prove", "she's not the AI 🔫"]}} durationInFrames={PROJECTS.x5.frames} fps={PROJECTS.x5.fps} width={1080} height={1920} />
    <Composition id="WD-l1" component={VVER1} defaultProps={{project: 'l1', wide: true, hook: ["1 of these 5 is a killer AI 🤖", "can you spot it before the end?"]}} durationInFrames={PROJECTS.l1.frames} fps={PROJECTS.l1.fps} width={1080} height={1920} />
    <Composition id="WD-l2" component={VVER1} defaultProps={{project: 'l2', wide: true, hook: ["They must kill the AI to escape…", "can YOU tell who it is? 🤖"]}} durationInFrames={PROJECTS.l2.frames} fps={PROJECTS.l2.fps} width={1080} height={1920} />
    <Composition id="WD-l3" component={VVER1} defaultProps={{project: 'l3', wide: true, hook: ["The AI is in this room 🤖", "watch closely… who is it?"]}} durationInFrames={PROJECTS.l3.frames} fps={PROJECTS.l3.fps} width={1080} height={1920} />
    <Composition id="WD-l4" component={VVER1} defaultProps={{project: 'l4', wide: true, hook: ["He pulled the trigger to prove he's human…", "but is he? 🤖"]}} durationInFrames={PROJECTS.l4.frames} fps={PROJECTS.l4.fps} width={1080} height={1920} />
    <Composition id="WD-l5" component={VVER1} defaultProps={{project: 'l5', wide: true, hook: ["Her turn to prove she's human 🔫", "is she lying? watch till the end"]}} durationInFrames={PROJECTS.l5.frames} fps={PROJECTS.l5.fps} width={1080} height={1920} />
    {Object.values(FPROJECTS).map((p) => (
      <Composition key={p.name} id={`XS-${p.name}`} component={XSF} defaultProps={{project: p.name}} durationInFrames={p.frames} fps={p.fps} width={1080} height={1920} />
    ))}
    {Object.values(SIGMA).map((d) => (
      <Composition key={'sigma-' + d.name} id={`SIGMA-${d.name}`} component={SigmaOhio} defaultProps={{data: d}} durationInFrames={d.frames} fps={d.fps} width={d.width} height={d.height} />
    ))}
    <Composition id="TL" component={TextLab} durationInFrames={1} fps={30} width={1080} height={1440}
      defaultProps={{bg: 'xs/lab/a.png', y: 760, lines: [[['GETTING', 'yellow'], ['JASON', 'yellow'], ['OUT', 'yellow'], ['OF', 'yellow'], ['THE', 'yellow']]]}} />
    <Composition id="PooriLab" component={PooriLab} durationInFrames={540} fps={30} width={1080} height={1920} />
    <Composition id="PooriRefPreview" component={PooriRefPreview} durationInFrames={936} fps={30} width={1080} height={1300} />
    {Object.keys(SHEETS).map((k) => (
      <Composition key={'sheet-' + k} id={`Sheet-${k}`} component={PresetSheet} defaultProps={{sheet: k}} durationInFrames={1} fps={30} width={1080} height={sheetHeight(k)} />
    ))}
    <Composition id="VipfxLab" component={VipfxLab} durationInFrames={510} fps={30} width={1080} height={1920} />
    <Composition id="VVER1-rr3-square" component={VVER1} defaultProps={{project: 'rr3', square: true, hook: ['He put a gun to his own head', 'to prove he isn\'t the robot 😨']}}
      durationInFrames={PROJECTS.rr3.frames} fps={PROJECTS.rr3.fps} width={1080} height={1920} />
  </>
);
