import json
S=["AI gave our taco truck|a side dish|we don't sell.","A customer asks|for the broth.|There is none.","We asked for|a week of posts.|5 of 7|made things up.","Then we added|one line.","“Only use facts|I give you.|Mark anything else|[CHECK].”","0 of 7.|Over three nights,|13 down to 1.","Send this to the friend|who posts|whatever AI writes.","Tuesday:|our robot|runs a shop."]
PAUSE=[.25,.25,.3,.1,.35,.35,.25,.5]
W=json.load(open('words.json'));N=len(S);V=.1;CH=[0];CAP=[]
for i,s in enumerate(S):
  k=0;assert len(W[i]['w'])==len(s.replace('|',' ').split()),i
  for c in s.split('|'):
    n=len(c.split());CAP.append([i,[[round(CH[i]+V+W[i]['w'][k+j][0],2),w] for j,w in enumerate(c.split())]]);k+=n
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
def at(i,j):return round(CH[i]+V+W[i]['w'][j][0],2)
H=dict(side=at(0,6),sell=at(0,10),broth=at(1,5),none=at(1,8),five=at(2,7),made=at(2,10),mark=at(4,6),chk=at(4,9),n13=at(5,6),three=at(5,4),who=at(6,5),robot=at(7,2))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"stamp"],[r(H['side']),"pop"],[r(H['side']+.9),"stamp"]]+[w(CH[i]-.2) for i in range(1,8)]
c+=[[r(H['broth']-.6),"pop"],[r(H['none']),"stamp"]]+[[r(H['five']-.3+.12*k),"tick"] for k in range(7)]+[[r(H['five']+.6),"stamp"],[r(CH[4]+.2),"pop_hi"],[r(H['chk']),"pop_hi"],[r(CH[5]+.1),"chime"],[r(H['n13']),"pop"],[r(H['who']),"pop"],[r(H['robot']),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
