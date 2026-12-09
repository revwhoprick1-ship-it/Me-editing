#!/bin/bash
# text lab: render our text on a ref frame under the ref's own text, then show both at the ref's resolution (zoomed).
# usage: tools/xs/lab.sh <bg letter> <our y> '<lines json>' '<style json>' <crop y0 at 480 scale> <out.png>
cd "$(dirname "$0")/../.."
B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion still src/index.ts TL /tmp/claude-0/lab_full.png --browser-executable=$B --log=error \
  --props="{\"bg\":\"xs/lab/$1.png\",\"y\":$2,\"lines\":$3,\"style\":$4,\"t\":${LAB_T:-0}}" >/dev/null 2>&1
ffmpeg -nostdin -v error -y -i /tmp/claude-0/lab_full.png -vf "scale=480:640:flags=area,crop=480:90:0:$5,scale=1440:-1:flags=neighbor" "$6"
