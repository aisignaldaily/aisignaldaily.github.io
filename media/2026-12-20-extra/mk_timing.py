# Writes timing.js, voice.json, sound.json. '|' = caption chunk. words.json = [{len, w:[[start,word]...]}] per line once voiced.
# token "a~N" shows a and consumes N spoken (whisper) words
import json,os,re
S=["One sentence. Eleven minutes.|Claude built my|phone a widget.|Then it told me|three things it can't do.",
"One: it can't ring.|Use your Clock app.",
"Two: it's not live.|It updates about|every 15 minutes.",
"Three: switch phones,|and your list can vanish.|Keep a copy.",
"Save this. Send it|to whoever runs|your family's to-do list.",
"Tonight: AI wrote|our posts.|How many facts|did it make up?"]
PAUSE=[.5,.5,.5,.6,1.1,.8]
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
H=dict(mins=at(0,'minutes'),wid=at(0,'widget'),three=at(0,'three'),cant=at(0,"can't"),ring=at(1,'ring'),use=at(1,'use'),clk=at(1,'clock'),live=at(2,'live'),upd=at(2,'updates'),m15=at(2,'15'),sw=at(3,'switch'),van=at(3,'vanish'),keep=at(3,'keep'),save=at(4,'save'),send=at(4,'send'),fam=at(4,"family's"),facts=at(5,'facts'),made=at(5,'make'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02),[.05,"pop"]]+[[r(.1+.1*k),"tick"] for k in range(11)]
for i in range(1,6): c.append(w(CH[i]-.2))
c+=[[r(H['mins']+.05),"chime"],[r(H['wid']-.1),"pop_hi"],[r(H['three']),"stamp"],[r(CH[1]+.1),"pop"],[r(H['ring']),"stamp"]]+[[r(H['use']+.12*k),"ring" if k==0 else "tick"] for k in range(6)]
c+=[[r(CH[2]+.1),"pop"],[r(H['live']),"stamp"],[r(H['m15']),"pop_hi"],[r(CH[3]+.1),"pop"],[r(H['van']),"whoosh",{"len":.4}],[r(H['keep']),"stamp"],[r(CH[4]+.1),"pop"],[r(CH[4]+.5),"chime"],[r(CH[4]+.9),"chime"],[r(CH[4]+1.3),"chime"],[r(H['facts']),"pop"],[r(H['made']),"stamp"],w(END-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
