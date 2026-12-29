import json,os
S=["One AI|bribed the boss.|The honest ones|paid for it.",
"Five AIs|share one pot.|An AI boss|fines skippers.",
"AIs that paid the boss|got fined up to|81 percent less.",
"Next, they added|one AI that|never chips in,|and bribes the boss|every round.",
"Then everyone|could see the payments.|It got worse.",
"Honest AIs gave|up to 60 percent less.|The group lost|up to 15 percent.",
"Fix we'd try:|tell the boss to|put the group first.|It helps,|but doesn't fix it.",
"AI versus AI,|number four:|do AI teams|lie more than one AI?"]
PAUSE=[.1,.1,.1,.12,.12,.15,.25,.6]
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
HIT=dict(bribe=at(0,'bribed'),honest=at(0,'honest'),pot=at(1,'pot'),fines=at(1,'fines'),paid=at(2,'paid'),p81=at(2,'81'),added=at(3,'added'),never=at(3,'never'),slip=at(3,'bribes'),see=at(4,'see'),worse=at(4,'worse'),p60=at(5,'60'),fell=at(5,'lost'),p15=at(5,'15'),group=at(6,'group'),helped=at(6,'helps'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,HIT=HIT))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:8]],end=END),open('voice.json','w'))
H=HIT;w=lambda t,l=.4:[round(max(t,.02),2),"whoosh",{"len":l}];r=lambda t:round(max(t,.02),2)
c=[w(.02,.5),[.35,"stamp"],[r(H['bribe']),"pop_hi"],[r(H['honest']),"stamp"],w(CH[1]-.2),[r(H['pot']),"tick"],[r(H['fines']),"pop"],w(CH[2]-.2),[r(H['p81']),"stamp"],w(CH[3]-.2),[r(H['never']),"pop"],[r(H['slip']),"pop_hi"],w(CH[4]-.2),[r(H['worse']),"stamp"],w(CH[5]-.2),[r(H['p60']),"pop"],[r(H['p15']),"stamp"],w(CH[6]-.2),[r(H['group']),"chime"],w(CH[7]-.15),[r(CH[7]+.2),"pop_hi"],w(CH[8]-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(CH,END)
