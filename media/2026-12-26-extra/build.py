# Higgsfield sandbox, in ~/repo/media/2026-12-26-extra (How we made it No. 3 RETRY, Sat Dec 26). Extracts frames
# (fa = MAGI-2 take 2 talking ~/fridge/ai2.mp4, fb = take 1 silent ~/fridge/ai.mp4, fr = real clip), reads Qwen3 lines,
# computes the timeline T -> plan.json, vo.wav, chick.wav (chick's OWN audio from take 2), sound.json.
import json, subprocess, os
import numpy as np, soundfile as sf
H = os.path.expanduser('~'); SR = 44100
for d, src in [('fa', 'ai2.mp4'), ('fb', 'ai.mp4'), ('fr', 'real_crop.mp4')]:
    if not os.path.exists(d + '/0001.jpg'):
        os.makedirs(d, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/fridge/{src}', '-vf', 'fps=30', '-q:v', '3', f'{d}/%04d.jpg'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{H}/fridge/ai2.mp4', '-vn', '-ar', '44100', 'chick_full.wav'], check=True)
def load(p):
    w, sr = sf.read(p)
    if w.ndim > 1: w = w.mean(1)
    if sr != SR: x = np.arange(0, len(w), sr / SR); w = np.interp(x, np.arange(len(w)), w)
    a = np.abs(w); thr = 0.02 * a.max(); idx = np.where(a > thr)[0]
    return w[max(0, idx[0] - 800): idx[-1] + 2000]
P = [H + '/qtts/ep3/line0.wav', H + '/qtts/ep3/line1.wav', H + '/qtts/ep3c/line0.wav', H + '/qtts/ep3c/line1.wav', H + '/qtts/ep3c/line2.wav', H + '/qtts/ep3/line5.wav']
L = [load(p) for p in P]; d = [len(x) / SR for x in L]
T = {'s1': 1.1}; S = [1.2]
T['rv'] = round(S[0] + d[0] + 0.15, 2); S.append(T['rv'] + 0.05)
T['tw'] = round(S[1] + d[1] + 0.2, 2); S.append(T['tw'] + 0.1)
T['why'] = round(S[2] + d[2] + 0.2, 2); S.append(T['why'] + 0.1)
T['fix'] = round(S[3] + d[3] + 0.2, 2); S.append(T['fix'] + 0.1)
T['yell'] = round(S[4] + d[4] + 0.25, 2)
T['end'] = round(T['yell'] + 1.3, 2); S.append(T['end'] + 0.15)
T['dur'] = round(S[5] + d[5] + 0.9, 2)
json.dump({'T': T, 'S': S, 'd': d}, open('plan.json', 'w'), indent=1); print(json.dumps(T), [round(x, 2) for x in d])
D = T['dur']; n = int(D * SR); vo = np.zeros(n)
for x, s in zip(L, S):
    i = int(s * SR); vo[i:i + len(x)] += x[:n - i]
ch, sr = sf.read('chick_full.wav'); ch = ch.mean(1) if ch.ndim > 1 else ch
fx = np.zeros(n)
for s in (0.0, T['yell']):
    x = ch[int(2.52 * sr): int(3.55 * sr)].copy()  # try 2: video starts at frame 76 (open beak); x[:200] *= np.linspace(0, 1, 200); x[-600:] *= np.linspace(1, 0, 600)
    i = int(s * SR); fx[i:i + len(x)] += x[:n - i]
sf.write('vo.wav', vo, SR); sf.write('chick.wav', fx, SR)
cues = [[T['s1'], 'whoosh', {'len': 0.3}], [T['rv'] + 0.15, 'stamp'], [T['tw'] - 0.3, 'whoosh', {'len': 0.4}], [T['tw'] + 0.2, 'tick'],
        [T['why'] - 0.3, 'whoosh', {'len': 0.4}], [T['why'] + 0.3, 'pop'], [T['why'] + 1.2, 'pop'], [T['tw'] + 0.45, 'pop'], [T['fix'] - 0.3, 'whoosh', {'len': 0.4}], [T['fix'] + 0.3, 'pop_hi'],
        [T['fix'] + 1.0, 'pop'], [T['fix'] + 2.0, 'chime'], [T['yell'] - 0.25, 'whoosh', {'len': 0.3}], [T['end'] - 0.3, 'whoosh', {'len': 0.4}], [T['end'] + 0.2, 'stamp']]
json.dump({'dur': D, 'bed': 'air', 'bed_db': -32, 'cues': [[round(c[0], 2)] + c[1:] for c in cues]}, open('sound.json', 'w'))
