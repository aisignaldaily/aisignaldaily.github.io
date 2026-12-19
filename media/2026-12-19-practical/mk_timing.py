# builds timing.js and sound.json. words.json = whisper word times per voice line; before voicing: estimates
import json,os
L=[l.split(' ',1)[1].strip() for l in open('voice_script.txt') if l.strip()]
BR={0:[7],1:[3,3,3,3],2:[2,4],3:[3,3,2,2],4:[3,3,2,3],5:[5,5,3,3],6:[1,4]}
W=json.load(open('words.json')) if os.path.exists('words.json') else None
GAP=[.2,.12,.55,.35,1.0,.5,.2]; t=.12; AT=[];CAP=[];EN=[];CW=[]
for i,l in enumerate(L):
    w=l.split(); tm=W[i]['t'] if W else [k*.31 for k in range(len(w))]; d=W[i]['d'] if W else len(w)*.31+.1
    assert len(tm)==len(w)==sum(BR[i]),(i,len(tm),len(w),sum(BR[i])); AT.append(round(t,2)); k=0
    for n in BR[i]: CAP.append([[round(t+tm[j],2),w[j]] for j in range(k,k+n)]); k+=n
    CW.append([round(t+x,2) for x in tm]); EN.append(round(t+d,2)); t+=d+GAP[i]
CH=[0]+[round(AT[i]-.1,2) for i in range(1,7)]; E0=round(EN[6]+1.1,2); END=round(E0+.4,2)
T=dict(END=END,LOOP=E0,CH=CH,CAP=CAP,AT=AT,EN=EN,W=CW); open('timing.js','w').write('window.TIMING='+json.dumps(T)+';')
c=[[.02,"pop"],[.45,"tick"],[.8,"tick"],[1.2,"pop_hi"],[CW[1][3]-.4,"pop"],[CH[2]-.1,"whoosh",{"len":.4}],[CW[2][0]+.1,"pop_hi"],[CH[3]-.1,"whoosh",{"len":.3}],[CW[3][2],"click"],[CW[3][3],"stamp"],[CW[3][7],"click"],[CW[3][8],"stamp"],[CH[4]-.1,"whoosh",{"len":.5}],[CW[4][3],"click"],[CW[4][3]+.12,"pop_hi"],[CH[5]-.1,"whoosh",{"len":.4}],[CH[5]+.2,"pop"],[CH[5]+.7,"pop"],[CH[5]+1.2,"pop"],[CH[6]-.1,"whoosh",{"len":.6}],[CW[6][1]+.15,"click"],[CW[6][4],"pop_hi"],[E0,"chime"]]
json.dump(dict(dur=END,bed="air",bed_db=-26,cues=sorted(c,key=lambda x:x[0])),open('sound.json','w')); json.dump(dict(voice=AT,end=END),open('voice.json','w')); print(CH,END)
