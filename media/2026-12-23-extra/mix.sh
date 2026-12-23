# Higgsfield sandbox, in this folder; voice lines t0-t4.wav from ~/qtts/ep1 (Qwen3 briefing narrator, silences trimmed). -> final.mp4
set -e
python3 ../../tools/sound.py sound.json foley.wav
D=21.5; V=~/qtts/ep1
ffmpeg -v error -y -i foley.wav -i $V/t0.wav -i $V/t1.wav -i $V/t2.wav -i $V/t3.wav -i $V/t4.wav -filter_complex "[1:a]adelay=100|100[v0];[2:a]adelay=3750|3750[v1];[3:a]adelay=8100|8100[v2];[4:a]adelay=12200|12200[v3];[5:a]adelay=15850|15850[v4];[v0][v1][v2][v3][v4]amix=5:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
