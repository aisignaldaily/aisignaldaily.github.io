#!/bin/bash
# Re-render only the hook (0-3.7 s) and end card (25.1 s-end) frames after a fix, then rebuild final.mp4.
set -e
for r in "0 28" "28 56" "56 84" "84 112" "753 803" "803 852"; do NODE_PATH=$(npm root -g) node render.js reel.html 28.4 $r frames & done; wait
ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.png -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p silent.mp4
ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -i sfx.wav -filter_complex "[2:a]volume=-12dB[s];[1:a]apad[v];[v][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -t 28.4 mixed.mp4
python3 ../../tools/captions_phrases.py voice.wav mixed.mp4 final.mp4 chunks.txt --start 2.6
python3 ../../tools/motion_score.py final.mp4 | tail -2
