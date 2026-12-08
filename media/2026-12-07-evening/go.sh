#!/bin/bash
# Sandbox render, run from repo/media/2026-12-07-evening (needs clip/ frames + voice.wav already there).
set -e
D=28.0; N=$(python3 -c "print(int($D*30))"); P=8; S=$(( (N+P-1)/P ))
rm -rf frames; for i in $(seq 0 $((P-1))); do a=$((i*S)); b=$(( (i+1)*S )); [ $b -gt $N ] && b=$N; NODE_PATH=$(npm root -g) node render.js reel.html $D $a $b frames & done; wait
ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.png -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p silent.mp4
python3 ../../tools/sound.py sound.json sfx.wav
ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -i sfx.wav -filter_complex "[2:a]volume=-12dB[s];[1:a]apad[v];[v][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -t $D mixed.mp4
python3 ../../tools/captions_phrases.py voice.wav mixed.mp4 final.mp4 chunks.txt --start 3.4
python3 ../../tools/motion_score.py final.mp4 | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
