# silent.mp4 + foley.wav + nine voice lines (voice.json) -> final.mp4
D=$(python3 -c "import json;print(json.load(open('voice.json'))['end'])"); I="";F="";M="";i=0
for t in $(python3 -c "import json;print(*json.load(open('voice.json'))['voice'])"); do ms=$(python3 -c "print(int($t*1000))"); I="$I -i /home/claude/ovs/mk/k$i.wav"; F="$F[$((i+1)):a]adelay=$ms|$ms[v$i];"; M="$M[v$i]"; i=$((i+1)); done
ffmpeg -v error -y -i foley.wav $I -filter_complex "${F}${M}amix=$i:normalize=0,apad,atrim=0:$D,volume=1.6,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.9[f];[f][sc]sidechaincompress=threshold=0.04:ratio=4:attack=10:release=200[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 22 -maxrate 14M -bufsize 20M -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
