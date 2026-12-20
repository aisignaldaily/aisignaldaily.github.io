rm -rf /tmp/fr; N=$(python3 -c "import json;print(round(json.load(open('voice.json'))['end']*30))")
node render.js 0 3 $N & node render.js 1 3 $N & node render.js 2 3 $N & wait
ffmpeg -v error -y -framerate 30 -i /tmp/fr/f%04d.jpg -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -movflags +faststart silent.mp4; ls -la silent.mp4
python3 ../../tools/motion_score.py silent.mp4; python3 ../../tools/word_budget.py reel.html --secs $(python3 -c "import json;print(json.load(open('voice.json'))['end'])")
