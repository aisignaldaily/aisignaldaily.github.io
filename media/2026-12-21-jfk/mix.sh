# Higgsfield sandbox, in this folder (film/ and vo/ linked in). -> final.mp4
set -e
python3 ../../tools/sound.py sound.json foley.wav
D=34.0
ffmpeg -v error -y -i foley.wav -i vo/0.wav -i vo/1.wav -i vo/2.wav -i vo/3.wav -i vo/4.wav -i vo/5.wav -i jfk_voice.wav -filter_complex "[1:a]adelay=150|150[v0];[2:a]adelay=3450|3450[v1];[3:a]adelay=7000|7000[v2];[4:a]adelay=13000|13000[v3];[5:a]adelay=23500|23500[v4];[6:a]adelay=27700|27700[v5];[7:a]highpass=f=90,lowpass=f=7000,afftdn=nf=-25,loudnorm=I=-15:TP=-2,afade=t=in:d=0.08,afade=t=out:st=5.0:d=0.2,adelay=18000|18000[j];[v0][v1][v2][v3][v4][v5][j]amix=7:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
