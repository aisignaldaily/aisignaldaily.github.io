# cloud shell, from this folder (needs: python3 -m http.server 8766 at the repo root)
rm -rf /tmp/fr; N=$(python3 -c "import json;print(round(json.load(open('voice.json'))['end']*30))")
node render.js 0 2 $N & node render.js 1 2 $N & wait
ffmpeg -v error -y -framerate 30 -i /tmp/fr/f%04d.jpg -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -movflags +faststart silent.mp4; ls -la silent.mp4
python3 ../../tools/motion_score.py silent.mp4; python3 ../../tools/word_budget.py reel.html --secs $(python3 -c "import json;print(json.load(open('voice.json'))['end'])")
