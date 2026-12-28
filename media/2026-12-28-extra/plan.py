# Higgsfield sandbox: trims Qwen3 lines (~/qtts/e28_0..8.wav), lays them out, writes plan.json (T for reel.html) + vo.wav + sound.json timings.
import subprocess, json, soundfile as sf, numpy as np
SR=44100; L=[]
for i in range(9):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/user/qtts/e28_{i}.wav','-af','atempo=1.07,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=44100','-ac','1',f'l{i}.wav'],check=True)
    w,_=sf.read(f'l{i}.wav'); L.append(w)
d=[len(w)/SR for w in L]; s=[0]*9; T={}
s[0]=0.1; T['a1']=s[1]=s[0]+d[0]+0.65; T['a2']=s[2]=s[1]+d[1]+0.25; T['a3']=s[3]=s[2]+d[2]+1.0
T['st']=s[3]+d[3]*0.62; T['b1']=s[3]+d[3]+0.4; s[4]=T['b1']+0.2; T['b2']=s[4]+d[4]+0.25; s[5]=T['b2']+0.2
T['b3']=s[5]+d[5]+0.25; s[6]=T['b3']+0.2; T['les']=s[6]+d[6]+0.25; s[7]=T['les']+0.2; T['end']=s[7]+d[7]+0.25; s[8]=T['end']+0.3; T['dur']=round(s[8]+d[8]+2.3,2)
out=np.zeros(int(SR*T['dur'])+SR)
for i in range(9): a=int(s[i]*SR); out[a:a+len(L[i])]+=L[i]
sf.write('vo.wav',out[:int(SR*T['dur'])],SR)
T={k:round(v,2) for k,v in T.items()}; json.dump(T,open('plan.json','w')); print(T, [round(x,2) for x in d])
sj=json.load(open('sound.json')); sj['dur']=T['dur']
cues=[[0.05,"pop_hi"],[T['a1'],"whoosh",{"len":0.4}],[T['a2'],"whoosh",{"len":0.4}],[T['a3'],"whoosh",{"len":0.4}],[T['a3']+.25,"pop"],[T['a3']+.6,"pop"],[T['st'],"stamp"],
 [T['b1'],"whoosh",{"len":0.4}],[T['b1']+.3,"pop"],[T['b2'],"whoosh",{"len":0.4}],[T['b2']+.3,"pop"],[T['b3'],"whoosh",{"len":0.4}],[T['b3']+.3,"pop"],[T['b3']+.8,"pop_hi"],
 [T['les'],"whoosh",{"len":0.4}],[T['les']+.3,"pop"],[T['end'],"whoosh",{"len":0.4}],[T['end']+.2,"stamp"]]
sj['cues']=[[round(c[0],2)]+c[1:] for c in cues]; json.dump(sj,open('sound.json','w'))
