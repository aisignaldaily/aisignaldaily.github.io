# sandbox, in ~/repo/media/2026-12-25-explainer: trims voice lines, word stamps, timing, mix
set -e
V=$HOME/qtts/fx25; mkdir -p v; rm -f v/*.wav mix.wav foley.wav
for i in 0 1 2 3 4 5 6 7; do ffmpeg -v error -y -i $V/line$i.wav -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.25:stop_threshold=-45dB,atempo=1.1" -ar 44100 -ac 1 v/$i.wav; done
python3 words.py
python3 mk_timing.py
bash mix.sh v
ffprobe -v error -show_entries format=duration -of csv=p=0 mix.wav
