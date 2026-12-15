rm -rf fr; for r in "0 146" "146 292" "292 438" "438 611"; do set -- $r; node render.js reel.html 20.35 $1 $2 fr & done; wait
ffmpeg -v error -y -framerate 30 -i fr/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium -movflags +faststart silent.mp4; ls -la silent.mp4
