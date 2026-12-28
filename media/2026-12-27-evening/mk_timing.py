# Writes timing.js, voice.json, sound.json from dur.json (real line durations, s) or estimates.
import json,os
S=["These AIs caught|the saboteur.|Still no deal.",
"Five AIs. One deal.|One was secretly|told to wreck it.",
"By game five,|they had caught it|in 82 to 100|percent of checks.",
"But up to 65 percent|of talks still|ended with no deal.",
"And a deal every|honest AI could accept|was there every time.",
"Deals only rose|when they got rules|for using that trust:|up to 23 points.",
"Using an AI agent?|Give it rules for what|to do with what it knows.",
"AI versus AI,|number three, tomorrow:|can one bad AI|corrupt a team?"]
PAUSE=[.15,.15,.15,.15,.15,.15,1.55,.6]
D=json.load(open('dur.json')) if os.path.exists('dur.json') else [None]*len(S)
V=.1;CH=[0];CAP=[];WT=[]
for i,s in enumerate(S):
  words=s.replace('|',' | ').split()
  ws=[w for w in words if w!='|']
  est=sum(.2+.045*len(w) for w in ws)+.12*s.count('|')
  d=D[i] or est; k=(d-.15)/est
  t=0;l=[]
  for w in words:
    if w=='|': t+=.12*k;continue
    l.append([round(CH[i]+V+t,2),w]);t+=(.2+.045*len(w))*k
  WT.append(l);j=0
  for c in s.split('|'):
    n=len(c.split());CAP.append(l[j:j+n]);j+=n
  CH.append(round(CH[i]+V+d+PAUSE[i],2))
END=round(CH[-1]+.2,2)
def at(i,word,n=0):return [a for a,w in WT[i] if w.lower().strip(',.:?').startswith(word)][n]
HIT=dict(sab=at(0,'saboteur'),nodeal=at(0,'still'),secret=at(1,'secretly'),wreck=at(1,'wreck'),game=at(2,'game'),caught=at(2,'caught'),pct=at(2,'82'),up65=at(3,'65'),nod=at(3,'no'),every=at(4,'every',1),rules=at(5,'rules'),pts=at(5,'23'),agent=at(6,'agent'),do=at(6,'do'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.4,"pop"],[r(H['sab']),"pop_hi"],[r(H['nodeal']-.05),"stamp"],w(CH[1]-.2),[r(CH[1]+.2),"pop"],[r(H['secret']),"tick"],[r(H['wreck']),"pop_hi"],w(CH[2]-.2),[r(H['caught']),"stamp"],[r(H['pct']),"chime"],w(CH[3]-.2),[r(H['nod']-.1),"stamp"],[r(H['up65']),"pop"],w(CH[4]-.2),[r(H['every']),"chime"],w(CH[5]-.2),[r(H['rules']),"pop"],[r(H['pts']),"stamp"],w(CH[6]-.2),[r(H['agent']),"pop"],[r(H['do']),"chime"],[r(CH[7]-1.45),"pop"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
