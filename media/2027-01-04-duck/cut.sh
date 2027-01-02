# K = grey clay, A B C D = photoreal shots from tools/games/duck/duck.py
rm -rf /tmp/sd;mkdir /tmp/sd;n=0;S=${S:-/home/claude/duck/r}
add(){ for i in $(seq $2 $3);do ln -s $S/$1/$(printf %04d $i).jpg /tmp/sd/$(printf %04d $n).jpg;n=$((n+1));done; }
for i in $(seq 0 39);do convert $S/K/$(printf %04d $i).jpg -evaluate multiply 1.45 -gravity North -crop 482x857+0+0 +repage -resize 540x960! -quality 96 /tmp/sd/$(printf %04d $n).jpg;n=$((n+1));done   # slightly closer, duck sits under the words
for i in $(seq 40 87);do convert $S/A/$(printf %04d $i).jpg -gravity North -crop 482x857+0+0 +repage -resize 540x960! -quality 96 /tmp/sd/$(printf %04d $n).jpg;n=$((n+1));done
for i in $(seq 1 53);do ln -s /home/claude/duck/r/A/0040.jpg /tmp/sd/$(printf %04d $n).jpg;n=$((n+1));done   # covered by the code page
add S1 0 25; add S2 26 51; add S3 52 75; add S4 76 119
for i in $(seq 0 83);do x=$(python3 -c "u=$i/24;print(0 if u<1.8 else int(540*min(1,(30+1020*min(1,(u-1.8)/.74))/1080+(1 if u>=2.55 else 0))))");o=/tmp/sd/$(printf %04d $n).jpg;B=/tmp/dkb_$i.jpg;[ -f $S/DK/$(printf %04d $i).jpg ] && convert $S/DK/$(printf %04d $i).jpg -evaluate multiply 1.45 -quality 96 $B;F=$S/DR/$(printf %04d $i).jpg
 if [ $x -le 0 ];then ln -s $B $o;elif [ $x -ge 540 ];then ln -s $F $o;else convert $B \( $F -crop ${x}x960+0+0 +repage \) -gravity NorthWest -composite -quality 95 $o;fi;n=$((n+1));done
add C 0 33; add B 6 53; echo $n
ffmpeg -v error -y -framerate 24 -i /tmp/sd/%04d.jpg -framerate 24 -i /tmp/ovd/%04d.png -i foley.wav -filter_complex "[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.55,noise=alls=5:allf=t,format=rgba[a];[a][1:v]overlay=format=auto,format=yuv420p[v];[2:a]loudnorm=I=-15:TP=-3:LRA=11,alimiter=limit=.60:level=false,aresample=44100[o]" -map "[v]" -map "[o]" -c:v libx264 -crf 19 -maxrate 14M -bufsize 24M -preset medium -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
