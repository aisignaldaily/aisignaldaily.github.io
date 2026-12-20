# cloud shell, this folder: voice/0-4.wav (Kokoro, voice.py) + sound.py foley -> reel.mp4
python3 ../../tools/sound.py sound.json foley.wav
D=$(python3 -c "import json;print(json.load(open('sound.json'))['dur'])")
set -e; rm -f mix.wav reel.mp4; I="";F="";L="";i=0; for t in $(python3 -c "import json;print(*json.load(open('voice.json'))['voice'])"); do ms=$(python3 -c "print(int($t*1000))"); I="$I -i voice/$i.wav"; F="$F[$((i+1)):a]aresample=44100,adelay=$ms|$ms[v$i];"; L="$L[v$i]"; i=$((i+1)); done
ffmpeg -v error -y -i foley.wav $I -filter_complex "${F}${L}amix=$i:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart reel.mp4
ffmpeg -hide_banner -i reel.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:"; ffmpeg -hide_banner -i reel.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ ; echo "silence check done"
