# Higgsfield sandbox, in ~/r26/media/2026-12-26-evening: bash build.sh [voice|render|mix|all]
set -e; S=${1:-all}; cd "$(dirname "$0")"
if [ $S = voice ] || [ $S = all ]; then
 mkdir -p v; rm -f v/*.wav
 cp $HOME/qtts/e26/new0.wav $HOME/qtts/e26/L0.wav; cp $HOME/qtts/e26/new1.wav $HOME/qtts/e26/L6.wav; for i in 1 2 3 4 5; do cp $HOME/qtts/e26/line$i.wav $HOME/qtts/e26/L$i.wav; done
 for i in 0 1 2 3 4 5 6; do ffmpeg -v error -y -i $HOME/qtts/e26/L$i.wav -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.25:stop_threshold=-45dB,atempo=1.08" -ar 44100 -ac 1 v/$i.wav; done
 (unset PYTHONPATH; python3 words.py > /dev/null) || python3 words.py > /dev/null
 python3 fixwords.py; python3 mk_timing.py
fi
if [ $S = render ] || [ $S = all ]; then
 END=$(python3 -c "import json;print(json.load(open('voice.json'))['end'])"); N=$(python3 -c "print(int($END*30))")
 (cd ../.. && (python3 -m http.server 8766 >/dev/null 2>&1 &) ); sleep 1; rm -rf /tmp/fr
 for k in 0 1 2 3 4 5 6 7; do node render.js $k 8 $N & done; wait
 ffmpeg -v error -y -framerate 30 -i /tmp/fr/f%04d.jpg -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -movflags +faststart silent.mp4
fi
if [ $S = mix ] || [ $S = all ]; then bash mix.sh v; fi
echo BUILD_OK
