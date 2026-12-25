# frames of the Mixkit clip 43232 (assets.txt); run where 43232.mp4 is
mkdir -p bg; ffmpeg -v error -y -ss 3.0 -t 3.0 -i 43232.mp4 -vf "fps=30,scale=960:540:flags=lanczos,eq=contrast=1.05:saturation=1.05" -q:v 3 bg/A%03d.jpg
