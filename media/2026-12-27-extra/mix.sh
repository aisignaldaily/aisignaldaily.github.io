# Higgsfield sandbox: voice = ~/qtts/e27/vo.wav (Qwen3 lines t0..t6 at 0.1/1.75/4.45/8.3/12.5/16.1/21.05 s, silences trimmed, L1 inner pause cut to 0.35 s). foley.wav from sound.json via tools/sound.py.
set -e
D=25.3
ffmpeg -v error -y -i foley.wav -i vo.wav -filter_complex "[1:a]aformat=channel_layouts=stereo:sample_rates=44100,apad,atrim=0:$D,asplit[vo][sc];[0:a]aformat=channel_layouts=stereo:sample_rates=44100,volume=0.55[f];[f][sc]sidechaincompress=threshold=0.03:ratio=5:attack=10:release=250[fd];[vo][fd]amix=2:normalize=0,acompressor=threshold=-16dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" -t $D mix.wav
ffmpeg -v error -y -i silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -3; ffmpeg -hide_banner -i final.mp4 -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep silence_ | head
