#!/bin/bash
# AE-style "quality fix" grade for a source video (Lumetri-like): light denoise, S-curve contrast with lifted shadows /
# soft highlights, a little saturation + vibrance, contrast-adaptive sharpen + unsharp mask. Keeps timing and audio.
# usage: tools/xs/grade.sh in.mp4 out.mp4
G="hqdn3d=1.2:1.2:2.5:2.5,curves=all='0/0.02 0.12/0.09 0.5/0.52 0.85/0.9 1/0.97',eq=contrast=1.07:saturation=1.08:gamma=0.98,vibrance=intensity=0.16,cas=strength=0.55,unsharp=5:5:0.6:5:5:0"
ffmpeg -nostdin -v error -y -i "$1" -vf "$G" -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -c:a copy "$2"
