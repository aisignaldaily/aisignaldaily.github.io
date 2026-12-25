import json,sys
# trimmed voice lengths (s) per line; words per line with offsets from faster-whisper (words.json) if present
L=json.load(open('lens.json')) if len(sys.argv)<2 else [float(x) for x in sys.argv[1:]]
PAD=[.9,.45,.45,.45,.5,.45,.45,.45]
D=[round(L[i]+PAD[i],2) for i in range(8)]
D[0]=max(D[0],5.0)
V=.15;CH=[0]
for d in D: CH.append(round(CH[-1]+d,2))
END=round(CH[8]+1.2,2)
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
HIT=dict(blow=at(0,'blowout',1.6),nine=at(0,'nine',3.2),mult=at(1,'five',2.0),s2=at(2,'never',1.6),resp=at(3,'full',1.4),ref=at(3,'another',2.6),s3=round(D[3]-1.0,2),
 r=[at(4,'no',1.5),at(4,'injury',3.2),at(4,'not',4.6)],new=at(5,'every',3.0),zero=at(5,'zero',1.6))
json.dump(dict(voice=[round(CH[i]+V,2) for i in range(8)]),open('voice.json','w'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
w=lambda t,l=.4:[round(t,2),"whoosh",{"len":l}]
c=[w(.02,.5),[round(HIT['blow'],2),"pop_hi"],[round(HIT['nine'],2),"stamp"],w(CH[1]-.2)]+[[round(CH[1]+.25+k*.3,2),"pop"] for k in range(5)]+[[round(CH[1]+HIT['mult'],2),"stamp"]]
c+=[w(CH[2]-.1),[round(CH[2]+.15,2),"pop"],[round(CH[2]+HIT['s2'],2),"stamp"],w(CH[3]-.1),[round(CH[3]+.1,2),"pop"],[round(CH[3]+HIT['resp'],2),"pop_hi"],[round(CH[3]+HIT['ref'],2),"pop_hi"],[round(CH[3]+HIT['s3'],2),"stamp"],w(CH[4]-.2)]+[[round(CH[4]+x,2),"tick"] for x in HIT['r']]
c+=[w(CH[5]-.1),[round(CH[5]+.1,2),"pop"],[round(CH[5]+.6,2),"chime"],[round(CH[5]+HIT['zero'],2),"stamp"],w(CH[6]-.2),[round(CH[6]+.15,2),"pop"],w(CH[7]-.1),[round(CH[7]+.15,2),"pop_hi"],w(CH[8]-.2)]
json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END,HIT)
