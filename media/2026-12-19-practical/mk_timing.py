# builds timing.js and sound.json. words.json = whisper word times per voice line; before voicing: estimates
import json,os
L=[l.split(' ',1)[1].strip() for l in open('voice_script.txt') if l.strip()]
BR={0:[7],1:[3,3,3,3],2:[2,4],3:[5,4],4:[3,3,2,2],5:[3,3,2,3],6:[5,5],7:[1,4,4]}
W=json.load(open('words.json')) if os.path.exists('words.json') else None
GAP=[.2,.12,.6,.75,.35,.45,.35,.2]; t=.12; AT=[];CAP=[];EN=[];CW=[]
for i,l in enumerate(L):
    w=l.split(); tm=W[i]['t'] if W else [k*.31 for k in range(len(w))]; d=W[i]['d'] if W else len(w)*.31+.1
    assert len(tm)==len(w)==sum(BR[i]),(i,len(tm),len(w),sum(BR[i])); AT.append(round(t,2)); k=0
    for n in BR[i]: CAP.append([[round(t+tm[j],2),w[j]] for j in range(k,k+n)]); k+=n
    CW.append([round(t+x,2) for x in tm]); EN.append(round(t+d,2)); t+=d+GAP[i]
CH=[0]+[round(AT[i]-.1,2) for i in range(1,8)]; E0=round(EN[7]+.8,2); END=round(E0+.4,2)
T=dict(END=END,LOOP=E0,CH=CH,CAP=CAP,AT=AT,EN=EN,W=CW); open('timing.js','w').write('window.TIMING='+json.dumps(T)+';')
c=[[.02,"pop"],[.45,"tick"],[.8,"tick"],[1.2,"pop_hi"],[CH[2]-.1,"whoosh",{"len":.4}],[CW[2][0]+.1,"pop_hi"],[CH[3]-.1,"whoosh",{"len":.4}],[CH[3]+.1,"pop"],[CH[3]+.9,"pop"],[CH[4]-.1,"whoosh",{"len":.3}],[CW[4][2],"click"],[CW[4][3],"stamp"],[CW[4][7],"click"],[CW[4][8],"stamp"],[CH[5]-.1,"whoosh",{"len":.5}],[CW[5][5],"click"],[CW[5][6]+.1,"pop_hi"],[CH[6]-.1,"whoosh",{"len":.4}],[CH[6]+.2,"pop"],[CH[7]-.1,"whoosh",{"len":.6}],[CW[7][1]+.1,"click"],[CW[7][5],"pop_hi"],[E0,"chime"]]
json.dump(dict(dur=END,bed="air",bed_db=-26,cues=sorted(c,key=lambda x:x[0])),open('sound.json','w')); json.dump(dict(voice=AT,end=END),open('voice.json','w')); print(CH,END)
