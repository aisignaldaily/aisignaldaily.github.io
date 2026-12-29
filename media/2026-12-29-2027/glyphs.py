import json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
f=TTFont('../../tools/fonts/Anton-Regular.ttf');gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm;o={}
for ch in "0123456789%<$?":
    p=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(p);o[ch]={"w":gs[cm[ord(ch)]].width/U,"c":[[k,[[x/U,y/U] for x,y in a]] for k,a in p.value]}
open('glyphs.js','w').write('export default '+json.dumps(o,separators=(',',':'))+';')
