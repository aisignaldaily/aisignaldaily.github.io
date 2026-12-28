# Writes timing.js, voice.json, sound.json from dur.json (real line durations, s) or estimates.
import json,os
S=["Five AIs knew|who the saboteur was.|It still won.",
"One AI was|secretly told to|block every deal.",
"The others spotted it|by game five.",
"Still, up to 65 percent|of talks failed.|A fair deal|was always there.",
"Same risk with|your AI agent:|it can spot a bad seller,|and still buy.",
"The fix is a rule.|If a quote is 20 percent|above the others,|don't accept. Flag it.",
"In the study,|rules lifted deals|from 46 to 69 percent,|in the best case.",
"AI versus AI,|number three, tomorrow:|can one bad AI|corrupt a team?"]
PAUSE=[.1,.1,.1,.12,.12,.12,.25,.6]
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
HIT=dict(sab=at(0,'saboteur'),won=at(0,'won'),secret=at(1,'secretly'),block=at(1,'block'),spot=at(2,'spotted'),game=at(2,'game'),up65=at(3,'65'),fair=at(3,'fair'),agent=at(4,'agent'),buy=at(4,'buy'),rule=at(5,'rule'),flag=at(5,'flag'),lift=at(6,'lifted'),p69=at(6,'69'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.35,"stamp"],[r(H['sab']),"pop_hi"],[r(H['won']),"stamp"],w(CH[1]-.2),[r(H['secret']),"tick"],[r(H['block']),"pop_hi"],w(CH[2]-.2),[r(H['spot']),"stamp"],w(CH[3]-.2),[r(H['up65']),"pop"],[r(H['fair']),"chime"],w(CH[4]-.2),[r(H['agent']),"pop"],[r(H['buy']),"pop_hi"],w(CH[5]-.2),[r(H['rule']),"pop"],[r(H['flag']),"chime"],w(CH[6]-.2),[r(H['p69']),"stamp"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
