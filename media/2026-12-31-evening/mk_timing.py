import json
S=json.load(open('lines.json'))
PAUSE=[.15,.1,.12,.12,.12,.15,.7,.3]
D=json.load(open('dur.json'))
V=.1;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split();ws=[w for w in words if w!='|']
  est=sum(.2+.045*len(w) for w in ws)+.12*s.count('|')
  d=D[i]; k=(d-.15)/est;t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=(.2+.045*len(w))*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+0.9,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(cheat=at(0,'cheat'),fourteen0=at(0,'fourteen'),nobody0=at(0,'nobody'),hundred=at(1,'hundred'),seventy=at(1,'seventy'),thirty7=at(2,'thirty'),hour=at(2,'hour'),fooled=at(3,'fooled'),last34=at(3,'thirty'),minutes=at(3,'minutes'),spread=at(4,'spread'),library=at(4,'library'),fourteen=at(4,'fourteen'),whistle=at(5,'whistle'),sixty=at(5,'sixty'),nobody=at(5,'nobody'),fast=at(6,'fast'),check=at(6,'check'),seven=at(7,'seven'),good=at(7,'good'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.3,"stamp"],[r(H['fourteen0']),"pop"],[r(H['nobody0']),"stamp"],w(CH[1]-.2),[r(H['hundred']),"pop"],[r(H['seventy']),"tick"],w(CH[2]-.2),[r(H['thirty7']),"chime"],w(CH[3]-.2),[r(H['fooled']),"stamp"],[r(H['minutes']),"stamp"],w(CH[4]-.2),[r(H['spread']),"tick"],[r(H['fourteen']),"stamp"],w(CH[5]-.2),[r(H['whistle']),"pop_hi"],[r(H['sixty']),"tick"],[r(H['nobody']),"stamp"],w(CH[6]-.2),[r(H['check']),"chime"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END);print(HIT)
