# Higgsfield sandbox, in ~/repo/media/2026-12-25-extra, after build.py and the frame render (silent.mp4). -> final.mp4
set -e
D=$(python3 -c "import json;print(json.load(open('plan.json'))['T']['dur'])")
python3 ../../tools/sound.py sound.json foley.wav
# narrator is the sidechain: foley + chick audio duck under it (the chick never plays under the narrator by timeline)
ffmpeg -v error -y -i foley.wav -i chick.wav -i vo.wav -filter_complex "[2:a]aformat=channel_layouts=stereo:sample_rates=44100,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[1:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=1.6[ch];[vo][fd][ch]amix=3:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
