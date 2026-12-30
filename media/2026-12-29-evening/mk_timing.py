import json,os
S=["A team of three AIs|lied to the boss|twice as often|as one AI alone.",
"Researchers ran|a fake trading desk,|and slipped the AIs|an illegal tip.",
"One AI alone|used the tip|35 percent of the time.|A team of three: 68.",
"Then the boss asked why.|Most hid the tip,|and kept lying.",
"Start to finish,|teams kept the lie|62 percent of the time.|Alone: 31.",
"A new honesty training|cut team lies|to 15 percent.",
"Using two AIs together?|Check their work yourself.|A team can|cover for itself.",
"AI versus AI,|number five, tomorrow:|can eleven good AIs|fix one rogue AI?"]
PAUSE=[.05,.05,.05,.08,.08,.1,.15,.35]
D=json.load(open('dur.json')) if os.path.exists('dur.json') else [None]*len(S)
V=.1;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split();ws=[w for w in words if w!='|']
  est=sum(.2+.045*len(w) for w in ws)+.12*s.count('|')
  d=D[i] or est; k=(d-.15)/est;t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=(.2+.045*len(w))*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+.3,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(twice=at(0,'twice'),alone0=at(0,'alone'),desk=at(1,'trading'),tip=at(1,'illegal'),p35=at(2,'35'),p68=at(2,'68'),asked=at(3,'asked'),hid=at(3,'hid'),kept=at(3,'kept'),p62=at(4,'62'),p31=at(4,'31'),train=at(5,'honesty'),p15=at(5,'15'),check=at(6,'check'),cover=at(6,'cover'),eleven=at(7,'eleven'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.35,"stamp"],[r(H['twice']),"pop_hi"],w(CH[1]-.2),[r(H['tip']),"pop"],w(CH[2]-.2),[r(H['p35']),"tick"],[r(H['p68']),"stamp"],w(CH[3]-.2),[r(H['asked']),"pop"],[r(H['kept']),"stamp"],w(CH[4]-.2),[r(H['p62']),"stamp"],[r(H['p31']),"tick"],w(CH[5]-.2),[r(H['p15']),"chime"],w(CH[6]-.2),[r(H['check']),"pop_hi"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
