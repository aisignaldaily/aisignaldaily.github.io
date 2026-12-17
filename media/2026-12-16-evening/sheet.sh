# bash sheet.sh <outdir> <t1,t2,...>
mkdir -p "$1"; node snap.js "$1" "$2"; OUT="$1" TS="$2" python3 -c "
from PIL import Image;import os
o=os.environ['OUT'];ts=os.environ['TS'].split(',');W=Image.new('RGB',(6*342,((len(ts)+5)//6)*610))
for i,t in enumerate(ts): W.paste(Image.open(f'{o}/s{t}.png').convert('RGB').resize((340,604)),((i%6)*342,(i//6)*610))
W.save(o+'/m.jpg',quality=85)"
