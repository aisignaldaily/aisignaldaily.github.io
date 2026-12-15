node snap.js reel.html "$@" && python3 - "$@" <<'P'
import sys
from PIL import Image
T=sys.argv[1:];n=6;S=Image.new('RGB',(n*330,((len(T)+n-1)//n)*588))
for i,t in enumerate(T): S.paste(Image.open(f'snap_{t}.jpg').resize((328,583)),((i%n)*330,i//n*588))
S.save('/tmp/s.jpg',quality=85)
P
rm -f snap_*.jpg
