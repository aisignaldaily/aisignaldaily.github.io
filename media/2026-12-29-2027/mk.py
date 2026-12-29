# one place for words and timing: writes v/lines.json (run voice first), plan.js, timing.js, voice.json
import json,sys,os
L=[("title","AI predicts [2027|twenty twenty seven]. The last one's for your family.",1.18),
("robot","A cheap robot folds laundry, no human help? [5%|Five]. Sorry.",1.16),
("heat","Hottest year ever recorded? [86%|Eighty six percent].",1.12),
("hack","One hack that hits [100|a hundred] million people? [43%|Forty three].",1.14),
("phone","A pricier iPhone Pro? Only [31%|thirty one].",1.12),
("eclipse","August [2|second], Luxor, Egypt goes dark. That one's certain.",1.14),
("aliens","Aliens, confirmed? [1%|One percent].",1.08),
("family","The warning? Fake calls in your family's voice. Pick a secret word tonight.",1.08),
("end","Follow. First update, February [1|first].",1.1)]
import re
def tok(s):
    o=[]
    for m in re.finditer(r"\[([^|]+)\|([^\]]+)\](\S*)|(\S+)",s):
        o.append((m[1]+m[3],m[2]+m[3]) if m[1] else (m[4],m[4]))
    return o
if len(sys.argv)>1: json.dump([[" ".join(b for _,b in tok(s)),v] for _,s,v in L],open('v/lines.json','w')); sys.exit()
import soundfile as sf
d=[sf.info(f'v/k{i}.wav').duration for i in range(9)];S=[];W=[];T=[];c=0.05
for i,(k,s,_) in enumerate(L):
    t0=0 if i==0 else round(c-.02,3); T.append(t0); a=c if i in(0,8) else c+.12; S.append(round(a,3)); w=tok(s); n=[len(b)+1.5*len(b.split())+(5 if b[-1] in '.,?' else 0) for _,b in w]; q=a; line=[]
    for (x,_),z in zip(w,n): line.append([x,round(q,3)]); q+=d[i]*z/sum(n)
    W.append({"a":round(a,3),"b":round(a+d[i],3),"w":line}); c=a+d[i]+(.42 if k in('eclipse','aliens') else .24)
end=round(S[-1]+d[-1]+.45,2); num={L[i][0]:next((x[1] for x in W[i]['w'] if '%' in x[0]),None) for i in range(9)}
wd=lambda i,t:next(x[1] for x in W[i]['w'] if x[0].startswith(t))
CAM={'title':"cam:{a0:-.42,a1:.22,d0:19.5,d1:23,y:3.4,ty:3.15}",'heat':"col:'#ff3d2e',ny:6.4,h:2.5,nz:-2.5,cam:{ty:4.3}",'phone':"col:'#5a22ff',ny:6.3,h:2.35",'hack':"col:'#ff3355',ny:5.95,nz:2.6,nx:.35,h:2.2",'robot':"col:'#ff6a4a',ny:4.35,h:1.95,cam:{d0:17.5,d1:14.6,ty:2.9,y:5.6}",'crew':"col:'#2a1cff',ny:6.1,nz:2.6,nx:.35,h:2.3",'eclipse':"cam:{a0:-.10,a1:.08,d0:22,d1:19.5,y:3.6,ty:5.0}",'aliens':"ny:6.55,h:2.0,nz:-2",'family':f"F1:{wd(7,'Pick')-T[7]-.25:.3f},F2:{S[8]-T[7]-.2:.3f},cam:{{a0:-.38,a1:.36,d0:20,d1:16.8,y:5.5,ty:4.3}}"}
P=[]
for i in range(8):
    k=L[i][0]; e=T[i+1] if i<7 else end; P.append(f"{{k:'{k}',t0:{T[i]},t1:{e},"+(f"n:'{[x[0] for x in W[i]['w'] if '%' in x[0]][0].rstrip('.')}',nt:{num[k]-T[i]-.05:.3f}," if num[k] else '')+CAM[k]+"},")
open('plan.js','w').write('export const PLAN=[\n'+'\n'.join(P)+'\n];\n')
H=[['h0',-1,wd(0,'The')-.05],['h0b',wd(0,'The'),T[1]-.2]]+[['h_'+L[i][0],round(T[i]+.12,2),round(T[i+1]-.2,2)] for i in range(1,7)]+[['h8a',T[7]+.2,wd(7,'Pick')-.05],['h8',wd(7,'Pick'),S[8]-.15],['h9',S[8],99]]
json.dump({"voice":S,"end":end,"T":T,"K":{L[i][0]:T[i] for i in range(9)},"num":[v for v in num.values() if v],"flip":[wd(7,'Pick')-.25,S[8]-.2]},open('voice.json','w'))
open('timing.js','w').write('window.T='+json.dumps({"s":S,"d":d,"dur":end,"W":W,"H":H})+';');open('voice.txt','w').write('\n'.join(" ".join(b for _,b in tok(s)) for _,s,_ in L));print(T,end,num)
