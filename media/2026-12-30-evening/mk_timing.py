import json
S=json.load(open('lines.json'))
PAUSE=[.15,.1,.12,.12,.12,.15,.2,.35]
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
END=round(CH[-1]+1.0,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(fixed=at(0,'fixed'),last=at(0,'last'),twelve=at(1,'twelve'),rogue1=at(1,'rogue'),nice=at(1,'nice'),mild=at(2,'mild'),p100=at(2,'100'),committed=at(2,'committed'),p91=at(2,'91'),wipe=at(3,'wipe'),stayed=at(3,'stayed'),back=at(3,'back'),sure=at(4,'sure'),never=at(4,'never'),nearly=at(5,'nearly'),chat=at(6,'chat'),save=at(6,'save'),six=at(7,'six'),cheat=at(7,'cheat'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.3,"stamp"],[r(H['fixed']),"chime"],[r(H['last']),"pop"],w(CH[1]-.2),[r(H['twelve']),"pop"],[r(H['nice']),"tick"],w(CH[2]-.2),[r(H['p100']),"chime"],[r(H['p91']),"stamp"],w(CH[3]-.2),[r(H['wipe']),"stamp"],[r(H['stayed']),"pop_hi"],[r(H['back']),"stamp"],w(CH[4]-.2),[r(H['never']),"stamp"],w(CH[5]-.2),[r(H['nearly']),"tick"],w(CH[6]-.2),[r(H['save']),"pop_hi"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END);print(HIT)
