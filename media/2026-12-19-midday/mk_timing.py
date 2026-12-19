# voice words: estimated, or words.json (whisper, per line). Writes timing.js, voice.json, sound.json
import json,os
S=["This recruiter is a bot.|It has ten names,|and it wants your passport.",
"And the job isn't what it says.|Anthropic published the script.",
"Tell one:|big money first.",
"Tell two: a rush.|Send your passport this evening.",
"Tell three:|an app that's not on Google Play.|The bot's early rule?|Don't say “app.”",
"The offer?|Driver. Plumber.|Anthropic says|the plan was|the front line in Ukraine.",
"See one of these?|Stop. Look up the company yourself.",
"Send this to someone|who's job hunting.",
"Tomorrow:|can an AI influencer really earn this?"]
PAUSE=[.1,.9,.7,.7,.4,.7,1.0,.15,.35]
N=len(S)
if os.path.exists('words.json'): W=json.load(open('words.json'))
else:
  W=[]
  for s in S:
    t=0;l=[]
    for c in s.split('|'):
      for w in c.split(): l.append([round(t,2),w]);t+=.18+.035*len(w)
      t+=.12
    W.append(dict(len=round(t+.1,2),w=l))
V=.1;CH=[0];CAP=[]
for i,s in enumerate(S):
  k=0
  for c in s.split('|'):
    n=len(c.split());CAP.append([i,[[round(CH[i]+V+W[i]['w'][k+j][0],2),w] for j,w in enumerate(c.split())]]);k+=n
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
def at(i,word,n=0): return round([CH[i]+V+a for a,w in W[i]['w'] if w.lower().startswith(word)][n],2)
H=dict(ten=at(0,'ten'),wants=at(0,'wants'),passp=at(0,'your'),script=at(1,'the',1),anth=at(1,'anthropic'),big=at(2,'big'),rush=at(3,'a'),send=at(3,'send'),eve=at(3,'this'),app=at(4,'an'),notp=at(4,'not') if any(w[1]=='not' for w in W[4]['w']) else at(4,"that's"),rule=at(4,'the'),dont=at(4,"don"),drv=at(5,'driver'),plm=at(5,'plumber'),front=at(5,'front'),stop=at(6,'stop'),job=at(7,"who"),inf=at(8,'ai'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.4)]+[[r(.3+.28*k),"tick"] for k in range(9)]+[[r(H['wants']),"pop"],w(H['passp']-.1),w(CH[1]-.2),[r(CH[1]+.75),'pop'],[r(CH[1]+1.15),'stamp'],w(H['anth']-.35)]+[[r(H['script']-.25+.13*k),"tick"] for k in range(10)]
for i in (2,3,4): c+=[w(CH[i]-.2),[r(CH[i]+.15),"pop_hi"]]
c+=[[r(H['big']),"stamp"],[r(H['send']),"pop"],[r(H['eve']),"stamp"]]+[[r(H['app']-.05+.18*k),"click"] for k in range(6)]+[[r(H['notp']+.5),"stamp"],w(H['dont']-.3),[r(H['dont']),"stamp"]]
c+=[w(CH[5]-.2),[r(H['drv']),"pop"],[r(H['plm']),"pop"],w(H['front']-.45,.6),[r(H['front']),"stamp"],w(CH[6]-.2)]+[[r(CH[6]+.15+.3*k),"pop"] for k in range(3)]+[[r(H['stop']+.5),"stamp"],w(CH[7]-.2),[r(H['job']),"chime"],w(CH[8]-.2),[r(CH[8]+.2),"pop_hi"],w(END-.25)]
c=[x for x in c if x[1] in("tick","pop","pop_hi","whoosh","stamp","chime","click")];c.sort(key=lambda x:x[0])
json.dump(dict(dur=END,bed="night",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
