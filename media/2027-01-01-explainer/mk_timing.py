import json,sys
# trimmed voice lengths (s) per line; words per line with offsets from faster-whisper (words.json) if present
L=json.load(open('lens.json')) if len(sys.argv)<2 else [float(x) for x in sys.argv[1:]]
PAD=[.75,.35,.35,.6,.4,2.0,.35,.35]
D=[round(L[i]+PAD[i],2) for i in range(8)]
D[0]=max(D[0],4.2)
V=.15;CH=[0]
for d in D: CH.append(round(CH[-1]+d,2))
END=round(CH[8]+.8,2)
try: W=json.load(open('words.json'))   # [[ [t,word],... ] per line]
except Exception: W=None
LINES=json.load(open('lines.json'))
CAP=[]
for i,line in enumerate(LINES):
  if W: ws=W[i]
  else:
    toks=line.split();ws=[[round(L[i]*k/len(toks),2),w] for k,w in enumerate(toks)]
  grp=[]
  for t,w in ws:
    grp.append([round(t+CH[i]+V,2),w])
    if len(grp)==3 or w[-1] in '.?:,': CAP.append(grp);grp=[]
  if grp: CAP.append(grp)
def at(i,word,dflt):
  for g in CAP:
    for t,w in g:
      if CH[i]<=t<CH[i+1] and w.lower().strip('.,?:!').startswith(word): return round(t-CH[i],2)
  return dflt
HIT=dict(foot=2.0,avail=at(0,'available',2.4),bell=at(0,'bell',3.6),see=at(1,'see',1.6),mult=at(2,'twenty',1.6),cnt=at(3,"of",1.0),full=at(4,'full',3.4),thir=at(4,'thirteen',1.6),fri=at(4,'offered',2.4),dana=at(1,'dana',3.0),link=at(5,'link',2.6),zero=at(5,'seven',3.8))
json.dump(dict(voice=[round(CH[i]+V,2) for i in range(8)]),open('voice.json','w'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
w=lambda t,l=.4:[round(t,2),"whoosh",{"len":l}]
c=[w(.02,.5),[round(HIT['avail'],2),"pop_hi"],[round(HIT['bell'],2),"stamp"],[1.95,"whoosh",{"len":.3}],w(CH[1]-.1),[round(CH[1]+.1,2),"pop"],[round(CH[1]+HIT['see']+.3,2),"pop_hi"],[round(CH[1]+HIT['dana']+.2,2),"stamp"],w(CH[2]-.2),[round(CH[2]+.1,2),"tick"],[round(CH[2]+HIT['mult'],2),"stamp"]]
c+=[w(CH[3]-.1),[round(CH[3]+.1,2),"pop"],[round(CH[3]+HIT['cnt'],2),"stamp"],w(CH[4]-.2),[round(CH[4]+HIT["thir"],2),"stamp"],[round(CH[4]+HIT["fri"],2),"pop"],[round(CH[4]+HIT['full'],2),"stamp"]]
c+=[w(CH[5]-.1),[round(CH[5]+.1,2),"pop"],[round(CH[5]+.5,2),"chime"],[round(CH[5]+HIT['link'],2),"pop_hi"],[round(CH[5]+HIT['zero'],2),"stamp"],w(CH[6]-.2),[round(CH[6]+.15,2),"pop"],w(CH[7]-.1),[round(CH[7]+.15,2),"pop_hi"],w(CH[8]-.2)]
json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END,HIT)
