# frames of the Commons clip (assets.txt); run where bucket.webm is
mkdir -p bg; x(){ ffmpeg -v error -y -ss $2 -t $3 -i bucket.webm -vf "fps=30,scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.05" -q:v 3 bg/$1%03d.jpg; }
x A 0.05 2.6; x B 15.5 3.3; x C 11.95 2.9; x D 5.45 2.67; ls bg | cut -c1 | sort | uniq -c
