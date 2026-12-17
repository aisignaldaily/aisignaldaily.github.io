# bash render.sh <secs> <new frames dir>
F=$(python3 -c "print(round($1*30))"); a=0; for k in 1 2 3 4; do b=$((F*k/4)); node render.js reel.html $1 $a $b $2 & a=$b; done; wait
ffmpeg -v error -y -framerate 30 -i $2/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -movflags +faststart silent.mp4; ls -la silent.mp4
