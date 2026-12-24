# Higgsfield sandbox, in ~/repo/media/2026-12-24-extra. Voice (Qwen3 briefing narrator, silences trimmed): ~/qtts/ep2/t0..t4 at the starts in ~/ep2/plan.json. -> final.mp4
set -e
python3 ../../tools/sound.py sound.json foley.wav
D=24.3; A=~/qtts/ep2; B=~/qtts/ep2c
ffmpeg -v error -y -i foley.wav -i $A/t0.wav -i $A/t1.wav -i $B/t0.wav -i $A/t3.wav -i $A/t4.wav -filter_complex "[1:a]adelay=100|100[v0];[2:a]adelay=3640|3640[v1];[3:a]adelay=7730|7730[v2];[4:a]adelay=13050|13050[v3];[5:a]adelay=18840|18840[v4];[v0][v1][v2][v3][v4]amix=5:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i ~/ep2/silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
