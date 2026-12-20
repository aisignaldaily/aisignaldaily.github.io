# Kokoro-82M (Apache-2.0) via kokoro-onnx, 0 credits. 70/30 am_michael + am_fenrir ("shop narrator" blend, STYLE item 59).
import sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
M=sys.argv[1]; k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
v=0.7*k.get_voice_style('am_michael')+0.3*k.get_voice_style('am_fenrir')
for i,l in enumerate(open('voice_script.txt').read().strip().split('\n')):
    a,sr=k.create(l.split(' ',1)[1],voice=v,speed=1.0,lang='en-us')
    # trim lead/trail silence
    e=np.abs(a)>0.01; idx=np.where(e)[0]; a=a[max(0,idx[0]-int(.02*sr)):idx[-1]+int(.05*sr)]
    sf.write(f'voice/{i}.wav',a,sr); print(i,round(len(a)/sr,2))
