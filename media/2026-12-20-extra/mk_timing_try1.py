# Writes timing.js, voice.json, sound.json. '|' = caption chunk. words.json = [{len, w:[[start,word]...]}] per line once voiced.
# token "a~N" shows a and consumes N spoken (whisper) words
import json,os,re
S=["Rent is due. This AI reminder can't ring.",
"I asked Claude for a|Home Screen widget.|One sentence.|Then it asked|to read my email.",
"I said yes.|Eleven minutes later:|to-dos on top,|inbox below.",
"But Claude warned me|itself: no ring,|no alert.",
"So let a real alarm|make the noise.|The widget keeps|the list.",
"It's in beta,|on paid Claude plans.",
"Send this to a friend|who'd trust it|with rent day.",
"Tonight: AI wrote|our posts.|How many facts|did it make up?"]
PAUSE=[.3,.35,.7,.95,.6,.8,.4,1.0]
N=len(S)
if os.path.exists('words.json'): W=json.load(open('words.json'))
else:
  W=[]
  for s in S:
    t=0;l=[]
    for c in s.split('|'):
      for w in c.split():
        l.append([round(t,2),w]);t+=(.9 if re.search(r'\d,\d',w) else .15+.035*len(w))
      t+=.12
    W.append(dict(len=round(t+.1,2),w=l))
V=.1;CH=[0];CAP=[]
for i,s in enumerate(S):
  k=0;assert len(W[i]['w'])==len(s.replace('|',' ').split()),(i,W[i])
  for c in s.split('|'):
    n=len(c.split());CAP.append([i,[[round(CH[i]+V+W[i]['w'][k+j][0],2),w] for j,w in enumerate(c.split())]]);k+=n
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
def at(i,word,n=0):
  ws=s=S[i].replace('|',' ').split();return round([CH[i]+V+W[i]['w'][k][0] for k,w in enumerate(ws) if w.lower().strip('“”').startswith(word)][n],2)
H=dict(cant=at(0,"can't"),ring=at(0,'ring'),then=at(1,'then'),read=at(1,'read'),yes=at(2,'yes'),el=at(2,'eleven'),todo=at(2,'to-dos'),inb=at(2,'inbox'),cant3=at(3,'itself'),ring3=at(3,'no'),notf=at(3,'no',1),alarm=at(4,'alarm'),noise=at(4,'noise'),wid=at(4,'widget'),lst=at(4,'list'),beta=at(5,'beta'),paid=at(5,'paid'),rent=at(6,'rent'),trust=at(6,'trust'),facts=at(7,'facts'),made=at(7,'make'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02),[.3,"pop"],[r(H['cant']),"stamp"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(CH[1]+.3),"pop"],[r(H['then']),"pop"],[r(H['read']),"pop_hi"],[r(H['yes']),"click"]]
ff0,ff1=H['yes']+.2,H['todo']-.5
c+=[[r(ff0+(ff1-ff0)*k/11),"tick"] for k in range(1,12)]+[[r(H['todo']-.45),"chime"],[r(H['todo']),"pop"],[r(H['inb']),"pop"],[r(H['cant3']-.3),"pop"],[r(H['ring3']),"stamp"],[r(H['notf']),"stamp"]]
c+=[[r(H['alarm']+.12*k),"ring" if k==0 else "tick"] for k in range(0,8)]+[[r(H['wid']),"pop"],[r(H['lst']),"pop_hi"],[r(CH[5]+.1),"pop"],[r(CH[5]+.3),"pop"],[r(CH[5]+.5),"pop"],[r(H['beta']),"pop_hi"],[r(H['paid']),"pop_hi"],[r(H['rent']-.1),"stamp"],[r(H['facts']),"pop"],[r(H['made']),"stamp"],w(END-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
