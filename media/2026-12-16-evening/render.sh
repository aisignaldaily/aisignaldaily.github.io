F=$((2560*30/100)); rm -rf /tmp/fr; a=0; for k in 1 2 3 4; do b=$((F*k/4)); node render.js reel.html 25.6 $a $b /tmp/fr & a=$b; done; wait
ffmpeg -v error -y -framerate 30 -i /tmp/fr/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -movflags +faststart silent.mp4; ls /tmp/fr | wc -l; ls -la silent.mp4
