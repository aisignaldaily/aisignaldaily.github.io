# Higgsfield sandbox, in this folder: bash mix.sh <voice dir with 0-7.wav>  -> final.mp4
V=$1; python3 ../../tools/sound.py sound.json foley.wav
D=$(python3 -c "import json;print(json.load(open('sound.json'))['dur'])")
I="";F="";i=0; for t in $(python3 -c "import json;print(*json.load(open('voice.json'))['voice'])"); do ms=$(python3 -c "print(int($t*1000))"); I="$I -i $V/$i.wav"; F="$F[$((i+1)):a]adelay=$ms|$ms[v$i];"; i=$((i+1)); done
ffmpeg -v error -y -i foley.wav $I -filter_complex "${F}$(for k in $(seq 0 $((i-1))); do printf "[v$k]"; done)amix=$i:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|Duration"; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_
