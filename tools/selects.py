"""Join several source ranges into one selects file + a remapped word-level transcript, so single-range
pipelines (tools/lj/build.py) can cut multi-range stories. Keeps the source frame rate (no duplicated frames).
usage: python3 tools/selects.py <src.mp4> <src.words.json> <out.mp4> a1:b1 a2:b2 ...   -> also writes <out>.words.json
prints each range's start time inside the selects file."""
import json, os, subprocess, sys
src, words, out = sys.argv[1:4]; R = [tuple(map(float, r.split(':'))) for r in sys.argv[4:]]
fps = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().strip(','))
fps = round(fps)  # 23.976 -> 24
tmp = out + '_parts'; os.makedirs(tmp, exist_ok=True); parts = []; t = 0.0; W = []; srcw = [w for s in json.load(open(words)) for w in s['w']]
for i, (a, b) in enumerate(R):
    n = round((b - a) * fps); d = n / fps; p = f'{tmp}/{i:02d}.mov'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{d:.4f}', '-vf', f'setpts=N/({fps}*TB),scale=1920:1080,setsar=1', '-r', str(fps),
                    '-frames:v', str(n), '-af', f'aresample=48000,apad,atrim=0:{d:.4f},afade=t=in:d=0.01,afade=t=out:st={max(0, d - 0.012):.4f}:d=0.012',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', p], check=True)
    parts.append(p); print(f'range {i}: {a}-{b} -> {t:.3f}')
    W += [[round(w[0] - a + t, 3), round(min(w[1], b) - a + t, 3), w[2]] for w in srcw if a - 0.1 <= w[0] < b - 0.04]
    t += d
open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', out], check=True)
json.dump([dict(s=W[0][0] if W else 0, e=t, t='', w=W)], open(out.rsplit('.', 1)[0] + '.words.json', 'w'))
print('total', round(t, 3))
