# Higgsfield sandbox, in this folder (vo/ and daniel.wav linked from ~/daniel). -> final.mp4
set -e
python3 ../../tools/sound.py sound.json foley.wav
D=35.0
ffmpeg -v error -y -i foley.wav -i vo/0.wav -i vo/1bs.wav -i vo/2d.wav -i vo/4bs.wav -i vo/5.wav -i daniel.wav -filter_complex "[1:a]adelay=100|100[v0];[2:a]adelay=9350|9350[v1];[3:a]adelay=13050|13050[v2];[4:a]adelay=23000|23000[v4];[5:a]adelay=30100|30100[v5];[6:a]atrim=0:6.45,afade=t=out:st=6.25:d=0.2,loudnorm=I=-15:TP=-2,adelay=2800|2800[d];[v0][v1][v2][v4][v5][d]amix=6:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
