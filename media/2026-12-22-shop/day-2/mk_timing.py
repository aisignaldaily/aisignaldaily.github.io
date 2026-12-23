import json
# caption chunks (| = new caption card); same words as lines.json
S=["My friend|got it cheaper.","Our AI checked|the books.","No record.|It held|at six fifty.","Two days,|four haggles:|one yes,|one counter,|two no's.","It missed one clue:|our shop is|two days old.","Tomorrow:|the owner's cousin."]
PAUSE=[.35,.7,.75,.6,1.1,1.4]
W=json.load(open('words.json'));N=len(S);V=.1;CH=[0];CAP=[];T=[]
for i,s in enumerate(S):
  toks=s.replace('|',' ').split();times=[x[0] for x in W[i]['w']];assert len(times)==len(toks),(i,toks)
  T.append(times);k=0
  for c in s.split('|'):
    cw=c.split();CAP.append([i,[[round(CH[i]+V+times[k+j],2),w] for j,w in enumerate(cw)]]);k+=len(cw)
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
at=lambda i,j:round(CH[i]+V+T[i][j],2)
H=dict(cheap=at(0,3),books=at(1,4),rec=at(2,0),six=at(2,5),yes=at(3,4),ctr=at(3,6),nos=at(3,8),clue=at(4,3),old=at(4,8),tom=at(5,0))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"pop"],[r(H['books']),"tick"]]+[w(CH[i]-.2) for i in (3,4,5)]
c+=[[r(H['rec']),"stamp"],[r(H['six']),"chime"],[r(CH[3]+.3),"pop"],[r(H['yes']),"pop_hi"],[r(H['ctr']),"pop_hi"],[r(H['nos']),"stamp"],[r(H['clue']),"tick"],[r(H['old']),"stamp"],[r(H['tom']),"pop_hi"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
