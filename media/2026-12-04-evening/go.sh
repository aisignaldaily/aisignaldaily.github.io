#!/bin/bash
# Sandbox render for the Dec 4 evening Reel. Run from repo/media/2026-12-04-evening. Needs ~/toys/voice.wav.
set -e
CLIP=https://d8j0ntlcm91z4.cloudfront.net/user_3MbUidJFDKMQU4i1XB1MVHYKxMH/hf_20261205_002159_d0aeeed2-ccdc-47a2-965f-8ece974b4811.mp4
mkdir -p clip; [ -f clip/f150.jpg ] || { curl -sfL -o clip.mp4 "$CLIP"; ffmpeg -y -loglevel error -i clip.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -q:v 3 -frames:v 150 clip/f%03d.jpg; }
cp ~/toys/voice.wav voice.wav
N=$(python3 -c "print(int(27.8*30))"); P=6; S=$(( (N+P-1)/P ))
rm -rf frames; for i in $(seq 0 $((P-1))); do a=$((i*S)); b=$(( (i+1)*S )); [ $b -gt $N ] && b=$N; NODE_PATH=$(npm root -g) node render.js reel.html 27.8 $a $b frames & done; wait
ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.png -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p silent.mp4
python3 ../../tools/sound.py sound.json sfx.wav
ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -i sfx.wav -filter_complex "[2:a]volume=-12dB[s];[1:a]apad[v];[v][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -t 27.8 mixed.mp4
python3 ../../tools/captions_phrases.py voice.wav mixed.mp4 final.mp4 chunks.txt --start 3.5
python3 ../../tools/motion_score.py final.mp4 | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
