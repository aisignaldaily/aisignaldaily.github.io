# Higgsfield sandbox, in this folder (film/ and vo2/ linked in). -> final2.mp4
set -e
python3 ../../tools/sound.py sound2.json foley2.wav
D=35.0
ffmpeg -v error -y -i foley2.wav -i vo2/0.wav -i vo2/1.wav -i vo2/2.wav -i vo2/3.wav -i vo2/4.wav -i vo2/5.wav -i jfk_voice.wav -filter_complex "[1:a]adelay=150|150[v0];[2:a]adelay=6600|6600[v1];[3:a]adelay=10100|10100[v2];[4:a]adelay=14600|14600[v3];[5:a]adelay=19100|19100[v4];[6:a]adelay=27750|27750[v5];[7:a]highpass=f=90,lowpass=f=7000,afftdn=nf=-25,loudnorm=I=-15:TP=-2,afade=t=in:d=0.08,afade=t=out:st=5.0:d=0.2,adelay=22300|22300[j];[v0][v1][v2][v3][v4][v5][j]amix=7:normalize=0,apad,atrim=0:$D,aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix2.wav
ffmpeg -v error -y -i silent2.mp4 -i mix2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final2.mp4
ffmpeg -hide_banner -i final2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final2.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
