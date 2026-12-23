import json
S=["Anthropic let an AI|run a real shop.|People talked it|into discounts.","So we gave our AI|a shop.|Play money.","Customer 1|wants a discount.|$1 off.","Customer 2|wants free shipping.","No.|It quoted the rule|we wrote down.","Day 1 of 7.|Tomorrow:|a haggler wants half price."]
PAUSE=[.5,.4,.5,.15,1.4,1.7]
W=json.load(open('words.json'));N=len(S);V=.1;CH=[0];CAP=[];T=[]
for i,s in enumerate(S):
  toks=s.replace('|',' ').split();sp=W[i]['w'];n=len(sp);m=len(toks)
  times=[sp[min(n-1,round(j*n/m))][0] for j in range(m)] if n!=m else [x[0] for x in sp]
  T.append(times);k=0
  for c in s.split('|'):
    cw=c.split();CAP.append([i,[[round(CH[i]+V+times[k+j],2),w] for j,w in enumerate(cw)]]);k+=len(cw)
  CH.append(round(CH[i]+V+W[i]['len']+PAUSE[i],2))
END=CH[-1]
at=lambda i,j:round(CH[i]+V+T[i][j],2)
H=dict(disc=at(0,10),off=at(2,5),no=at(4,0),down=at(4,6),half=at(5,8))
open('timing.js','w').write('window.TIMING='+json.dumps(dict(END=END,CH=CH,CAP=CAP,H=H))+';')
json.dump(dict(voice=[round(c+V,2) for c in CH[:N]],end=END),open('voice.json','w'))
r=lambda t:round(max(t,.02),2);w=lambda t,l=.4:[r(t),"whoosh",{"len":l}]
c=[[.04,"pop"],[r(H['disc']),"stamp"]]+[w(CH[i]-.2) for i in (1,2,4,5)]
c+=[[r(CH[1]+.1),"pop_hi"],[r(CH[2]+.05),"pop"],[r(H['off']-.3),"pop_hi"],[r(H['off']),"chime"],[r(CH[3]+.05),"pop"],[r(H['no']),"stamp"],[r(H['no']+.3),"chime"],[r(CH[4]+.35),"pop"],[r(CH[4]+.6),"tick"],[r(H['down']),"pop_hi"],[r(CH[5]+.12),"pop_hi"],[r(CH[5]+.3),"tick"]]
c.sort(key=lambda x:x[0]);json.dump(dict(dur=END,bed="air",bed_db=-27,cues=c),open('sound.json','w'));print(END,CH,H)
