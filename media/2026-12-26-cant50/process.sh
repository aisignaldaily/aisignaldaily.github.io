# sandbox, in ~/repo/media/2026-12-26-cant50: trim voice lines -> v/, word stamps, timing
set -e
V=$HOME/qtts/c26d; mkdir -p v; rm -f v/*.wav
for i in 0 1 2 3 4 5 6; do ffmpeg -v error -y -i $V/line$i.wav -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.25:stop_threshold=-45dB,atempo=1.1" -ar 44100 -ac 1 v/$i.wav; done
python3 words.py > /dev/null
python3 mk_timing.py
