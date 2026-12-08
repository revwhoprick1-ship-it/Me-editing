#!/bin/bash
# High-quality fast render for Neon Task 15 (Rule 9):
#   - Remotion renders JPEG quality 96 + libx264 ultrafast CRF 10 (near-lossless intermediate, same speed)
#   - Eliminates the redundant 3rd lossy encode from tools/export.sh by doing 2-pass loudnorm + SINGLE
#     crop=1440:1920:0:320 high-quality libx264 encode (CRF 14, preset slow, High@4.1, AAC 192k, faststart).
# usage: bash /tmp/neon15/render_hq.sh NAME OUTNAME
set -e
export PATH="/usr/local/bin:$PATH"
cd /home/user/Me-editing
N=$1; OUT=$2
F=$(python3 -c "import json;print(json.load(open('src/xs/$N.json'))['frames'])")
FPS=$(python3 -c "import json;print(json.load(open('src/xs/$N.json'))['fps'])")
H=$((F/2))
O="--concurrency=4 --scale=1.3333333333333333 --x264-preset=ultrafast --crf=10 --jpeg-quality=96 --log=error --muted --offthreadvideo-cache-size-in-bytes=800000000"
echo "=== $N HQ render $F frames @ ${FPS}fps $(date +%T)"
T0=$(date +%s)
npx remotion render /tmp/claude-0/bnd XS-$N /tmp/claude-0/${N}_p1.mp4 --frames=0-$((H-1)) $O
npx remotion render /tmp/claude-0/bnd XS-$N /tmp/claude-0/${N}_p2.mp4 --frames=$H-$((F-1)) $O
printf "file '/tmp/claude-0/${N}_p1.mp4'\nfile '/tmp/claude-0/${N}_p2.mp4'\n" > /tmp/claude-0/${N}_l.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/claude-0/${N}_l.txt -c:v copy /tmp/claude-0/${N}_v.mp4

# 2-pass linear EBU R128 loudnorm on audio (-14 LUFS / -1.5 dBTP)
J=$(ffmpeg -hide_banner -i public/xs/$N.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }

# Single high-quality crop + H.264 High@4.1 CRF 14 encode + normalized AAC 192k
ffmpeg -v error -y -i /tmp/claude-0/${N}_v.mp4 -i public/xs/$N.wav \
  -map 0:v:0 -map 1:a:0 -map_metadata -1 -map_chapters -1 \
  -vf "crop=1440:1920:0:320,format=yuv420p" \
  -c:v libx264 -profile:v high -level 5.1 -preset slow -crf 12 -g 48 -r $FPS -fps_mode cfr -threads 0 \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
  -ar 48000 -ac 2 -c:a aac -b:a 192k -shortest -movflags +faststart out/xs/$OUT.mp4

rm -f /tmp/claude-0/${N}_p1.mp4 /tmp/claude-0/${N}_p2.mp4 /tmp/claude-0/${N}_v.mp4 /tmp/claude-0/${N}_l.txt
rm -rf /tmp/puppeteer_dev_chrome_profile-* /tmp/react-motion-render* 2>/dev/null || true
T1=$(date +%s)
echo "DONE $N out/xs/$OUT.mp4 ($(($T1-$T0))s) $(date +%T)"
ffprobe -v error -select_streams v:0 -show_entries stream=profile,width,height,r_frame_rate,bit_rate -of csv=p=0 out/xs/$OUT.mp4
