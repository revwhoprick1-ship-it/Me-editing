"""Collect the fitted caption looks (tools/sigma/styles/Txx.json) into tools/sigma/looks.json: colour slot -> best style.
Best = lowest text + near12 error (glyph + 12 px ring: glow/shadow) among fits that contain that slot. Missing colours are derived from the nearest fitted one."""
import json, os, glob, copy
HERE = os.path.dirname(os.path.abspath(__file__))
best = {}
for p in sorted(glob.glob(os.path.join(HERE, 'styles', 'T*.json'))):
    d = json.load(open(p))
    if 'styles' not in d:
        continue
    e = round(d['metrics']['text'] + d['metrics'].get('near12', d['metrics']['text']), 2)
    for slot, st in d['styles'].items():
        if slot not in best or e < best[slot][0]:
            best[slot] = (e, d['id'], st)
looks = {k: v[2] for k, v in best.items()}
for k, v in best.items():
    print(f'{k:10s} from {v[1]:5s} text+ring err {v[0]}')
# orange: derive from yellow/red (deagzzz uses it on labels/timers); only if not fitted
if 'orange' not in looks and 'yellow' in looks:
    o = copy.deepcopy(looks['yellow']); o['fill_bot'] = '#ff8a1c'
    for g in o['glow']: g['color'] = '#ff8a1c'
    looks['orange'] = o
# hand-set looks (pixel-measured where the fitter failed) override fitted ones
man = os.path.join(HERE, 'looks_manual.json')
if os.path.exists(man):
    for k, v in json.load(open(man)).items():
        if not k.startswith('_'):
            looks[k] = v; print(f'{k:10s} from looks_manual.json')
json.dump(looks, open(os.path.join(HERE, 'looks.json'), 'w'), indent=1)
print('looks:', sorted(looks))
