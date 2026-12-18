# builds timing.js (caption words + chapters) and sound.json. words.json = whisper word times per voice line; before voicing: estimates
import json,os
L=[l.split(' ',1)[1].strip() for l in open('voice_script.txt') if l.strip()]
BR={0:[5],1:[3,3,5],2:[4,5],3:[4,3],4:[3,4,3],5:[3,4,5,5],6:[4,3,3],7:[1,3,5]}
W=json.load(open('words.json')) if os.path.exists('words.json') else None
GAP=[.18,.12,.22,.18,.18,.22,.22,.2]; t=.12; AT=[];CAP=[];EN=[]
for i,l in enumerate(L):
    w=l.split(); tm=W[i]['t'] if W else [k*.31 for k in range(len(w))]; d=W[i]['d'] if W else len(w)*.31+.1
    assert len(tm)==len(w)==sum(BR[i]),(i,len(tm),len(w),sum(BR[i])); AT.append(round(t,2)); k=0
    for n in BR[i]: CAP.append([[round(t+tm[j],2),w[j]] for j in range(k,k+n)]); k+=n
    EN.append(round(t+d,2)); t+=d+GAP[i]
CH=[0]+[round(AT[i]-.12,2) for i in range(1,8)]; E0=round(EN[7]+.7,2); END=round(E0+.4,2)
T=dict(END=END,LOOP=E0,CH=CH,CAP=CAP,AT=AT,EN=EN); open('timing.js','w').write('window.TIMING='+json.dumps(T)+';')
w=lambda i,n:CAPW[i][n]; CAPW=[];k=0
for i in range(8):
    f=[]
    for _ in BR[i]: f+= [x[0] for x in CAP[k]]; k+=1
    CAPW.append(f)
c=[[.02,"pop"],[.5,"tick"],[.85,"tick"],[1.15,"pop_hi"],[CH[2]-.15,"whoosh",{"len":.5}]]
c+=[[CH[2]+.1,"pop"],[CAPW[2][4],"pop"],[CAPW[2][7],"pop"],[CH[3]-.1,"whoosh",{"len":.5}],[CAPW[3][3],"stamp"],[CH[4]-.1,"whoosh",{"len":.4}],[CAPW[4][0]+.1,"click"],[CAPW[4][3],"pop_hi"],[CH[5]-.1,"whoosh",{"len":.4}],[CAPW[5][3],"pop"],[CAPW[5][10],"stamp"],[CAPW[5][13],"pop"],[CH[6]-.1,"whoosh",{"len":.4}],[CAPW[6][4],"pop"],[CH[7]-.1,"whoosh",{"len":.7}],[CAPW[7][1],"pop_hi"],[E0,"chime"]]
json.dump(dict(dur=END,bed="air",bed_db=-26,cues=c),open('sound.json','w')); print(CH,END,[round(CAPW[5][9],2)])
T['W']=CAPW; open('timing.js','w').write('window.TIMING='+json.dumps(T)+';')
