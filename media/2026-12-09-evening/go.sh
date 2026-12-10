#!/bin/bash
# Sandbox render (repo/media/2026-12-09-evening; needs clip/ frames + t1..t4.wav)
set -e
D=17.0; N=510; P=8; S=$(( (N+P-1)/P ))
python3 - <<'PY'
import numpy as np, soundfile as sf
sr=44100; starts=[0.15,5.75,7.9,12.15]; out=np.zeros(int(17.0*sr),dtype='float32')
for i,s0 in enumerate(starts):
    y,r=sf.read(f't{i+1}.wav',dtype='float32'); assert r==sr
    a=int(s0*sr); out[a:a+len(y)]+=y[:len(out)-a]
sf.write('voice.wav',out,sr)
PY
rm -rf frames; for i in $(seq 0 $((P-1))); do a=$((i*S)); b=$(( (i+1)*S )); [ $b -gt $N ] && b=$N; NODE_PATH=$(npm root -g) node render.js reel.html $D $a $b frames & done; wait
ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.png -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p silent.mp4
python3 ../../tools/sound.py sound.json sfx.wav
ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -i sfx.wav -filter_complex "[2:a]volume=-10dB[s];[1:a]apad[v];[v][s]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -t $D mixed.mp4
python3 ../../tools/captions_phrases.py voice.wav mixed.mp4 final.mp4 chunks.txt --start 0.1
python3 ../../tools/motion_score.py final.mp4 | tail -3
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
echo DONE
