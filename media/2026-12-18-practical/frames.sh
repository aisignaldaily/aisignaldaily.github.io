rm -rf /tmp/look; mkdir /tmp/look; cd /tmp/look; n=$(ls /tmp/fr | wc -l); for i in $(seq 0 $(((n-1)/30))); do cp /tmp/fr/f$(printf %04d $((i*30))).jpg s$(printf %02d $i).jpg; done
python3 -c "
from PIL import Image;import glob
F=sorted(glob.glob('s*.jpg'));S=Image.new('RGB',(8*250,4*440))
for i,f in enumerate(F):S.paste(Image.open(f).resize((246,437)),(i%8*250,i//8*440))
S.save('sheet.jpg')"
