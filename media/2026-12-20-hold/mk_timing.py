# builds timing.js, sound.json, voice.json from voice_script.txt + words.json (align.py)
import json
L=[l.split(' ',1)[1].strip() for l in open('voice_script.txt') if l.strip()]
BR={0:[5,5,2,5],1:[4,2,4,2],2:[2,4,3,2],3:[3,2,3,3,4]}
W=json.load(open('words.json'))
GAP=[.5,.5,.5,.2]; t=.1; AT=[];CAP=[];EN=[];CW=[]
for i,l in enumerate(L):
    w=l.split(); tm=W[i]['t']; d=W[i]['d']
    assert len(tm)==len(w)==sum(BR[i]),(i,len(tm),len(w),sum(BR[i])); AT.append(round(t,2)); k=0
    for n in BR[i]: CAP.append([[round(t+tm[j],2),w[j]] for j in range(k,k+n)]); k+=n
    CW.append([round(t+x,2) for x in tm]); EN.append(round(t+d,2)); t+=d+GAP[i]
CH=[0]+[round(AT[i]-.12,2) for i in range(1,4)]; E0=round(EN[3]+.3,2); END=round(E0+3.0,2)
T=dict(END=END,LOOP=E0,CH=CH,CAP=CAP,AT=AT,EN=EN,W=CW); open('timing.js','w').write('window.TIMING='+json.dumps(T)+';')
c=[[.03,"pop"],[.35,"tick"],[.7,"tick"],[CW[0][5]-.1,"whoosh",{"len":.4}],[CW[0][12],"stamp"],
   [CH[1]-.1,"whoosh",{"len":.45}],[CW[1][5],"click"],[CW[1][6]-.25,"whoosh",{"len":.3}],[CW[1][9],"stamp"],
   [CH[2]-.1,"whoosh",{"len":.35}],[CW[2][4],"click"],[CW[2][9],"pop_hi"],
   [CH[3]-.1,"whoosh",{"len":.35}],[CW[3][0],"tick"],[CW[3][1],"tick"],[CW[3][2],"tick"],[CW[3][3],"stamp"],[CW[3][13],"click"],[E0,"pop"],[E0+.3,"chime"]]
json.dump(dict(dur=END,bed="air",bed_db=-26,cues=sorted(c,key=lambda x:x[0])),open('sound.json','w')); json.dump(dict(voice=AT,end=END),open('voice.json','w')); print(CH,E0,END)
