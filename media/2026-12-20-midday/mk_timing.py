# Writes timing.js, voice.json, sound.json. '|' = caption chunk. words.json = [{len, w:[[start,word]...]}] per line once voiced.
# token "a~N" shows a and consumes N spoken (whisper) words
import json,os,re
S=["This AI never used|the product.|So “It worked for me”|can break a U.S. rule.",
"A business can't invent|happy customers.|If it knows, the fine|is up to $53,000|per violation.",
"That viral $12,800|a month claim?|We couldn't verify it.",
"One famous AI model's|agency says up to €10,000,|but about €3,000|on average.",
"So is it legal?|The rule doesn't ban|AI influencers.|It bans fake customers.",
"So let the AI show it,|with a label.|Let real customers|review it.",
"Send this to whoever|runs your business's|Instagram.",
"Tomorrow: does one|ChatGPT question drink|a bottle of water?"]
PAUSE=[.2,.22,.4,.5,.3,.45,.2,.4]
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
H=dict(rule=at(0,'break'),it=at(0,'it'),cust=at(1,'customers'),fine=at(1,'if'),n53=at(1,'$53'),each=at(1,'per'),n12=at(2,'$12'),ver=at(2,"couldn't"),best=at(3,'up'),avg=at(3,'€3'),ok=at(4,'the'),ban=at(4,'it',1),lab=at(5,'label'),real=at(5,'real'),who=at(6,'whoever'),q=at(7,'chatgpt'),bot=at(7,'bottle'))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[w(.02,.4),[.32,"stamp"],[r(H['it']),"pop_hi"],[r(H['it']+.87),"stamp"]]
for i in range(1,8): c.append(w(CH[i]-.2))
c+=[[r(CH[1]+.5),"pop"],[r(H['cust']+.3),"pop"],w(H['fine']-.1),[r(H['n53']),"stamp"],[r(H['each']+.1),"pop"]]+[[r(CH[2]+.3+.09*k),"tick"] for k in range(12)]+[[r(H['ver']+.1),"stamp"],[r(H['best']),"chime"],[r(H['avg']),"pop"],[r(H['ok']),"pop_hi"],[r(H['ban']+.1),"stamp"],[r(H['lab']),"click"],[r(H['real']),"chime"],[r(H['who']),"pop"],[r(H['bot']),"pop_hi"],w(END-.25)]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
