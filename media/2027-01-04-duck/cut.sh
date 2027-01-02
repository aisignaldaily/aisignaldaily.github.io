# K = grey clay, A B C D = photoreal shots from tools/games/duck/duck.py
rm -rf /tmp/sd;mkdir /tmp/sd;n=0;S=${S:-/home/claude/duck/r}
add(){ for i in $(seq $2 $3);do ln -s $S/$1/$(printf %04d $i).jpg /tmp/sd/$(printf %04d $n).jpg;n=$((n+1));done; }
add K 0 39; add A 40 87; add B 0 53; add C 0 41; add D 28 83; echo $n
ffmpeg -v error -y -framerate 24 -i /tmp/sd/%04d.jpg -framerate 24 -i /tmp/ovd/%04d.png -i foley.wav -filter_complex "[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.55,noise=alls=5:allf=t,format=rgba[a];[a][1:v]overlay=format=auto,format=yuv420p[v];[2:a]loudnorm=I=-15:TP=-3:LRA=11,alimiter=limit=.78:level=false,aresample=44100[o]" -map "[v]" -map "[o]" -c:v libx264 -crf 19 -maxrate 14M -bufsize 24M -preset medium -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
