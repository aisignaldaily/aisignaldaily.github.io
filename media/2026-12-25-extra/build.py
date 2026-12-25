# Higgsfield sandbox, in ~/repo/media/2026-12-25-extra. Reads ~/qtts/ep3/line0..5.wav (Qwen3 briefing narrator),
# trims silences, computes the timeline T, writes plan.json, sound.json and mix.wav (narrator + chick's own MAGI-2 audio + foley).
import json, subprocess, os, sys
import numpy as np, soundfile as sf
H = os.path.expanduser('~'); Q = H + '/qtts/ep3'; SR = 44100
def load(p):
    w, sr = sf.read(p)
    if w.ndim > 1: w = w.mean(1)
    if sr != SR:
        import math
        x = np.arange(0, len(w), sr / SR); w = np.interp(x, np.arange(len(w)), w)
    a = np.abs(w); thr = 0.02 * a.max(); idx = np.where(a > thr)[0]
    return w[max(0, idx[0] - 800): idx[-1] + 2000]
L = [load(f'{Q}/line{i}.wav') for i in range(6)]
L[3] = load(H + '/qtts/ep3b/line0.wav'); L[4] = load(H + '/qtts/ep3b/line1.wav')  # try 2: shorter beat lines
d = [len(x) / SR for x in L]
T = {'s1': 1.1}
S = [1.2]; T['rv'] = round(S[0] + d[0] + 0.15, 2); S.append(T['rv'] + 0.05)
T['b1'] = round(S[1] + d[1] + 0.25, 2); S.append(T['b1'] + 0.1)
T['b2'] = round(S[2] + d[2] + 0.25, 2); S.append(T['b2'] + 0.1)
T['b3'] = round(S[3] + d[3] + 0.25, 2); S.append(T['b3'] + 0.1)
T['yell'] = round(S[4] + d[4] + 0.2, 2)
T['end'] = round(T['yell'] + 1.3, 2); S.append(T['end'] + 0.15)
T['dur'] = round(S[5] + d[5] + 1.0, 2)
json.dump({'T': T, 'S': S, 'd': d}, open('plan.json', 'w'), indent=1); print(json.dumps(T), [round(x, 2) for x in d])
D = T['dur']; n = int(D * SR)
vo = np.zeros(n)
for x, s in zip(L, S):
    i = int(s * SR); vo[i:i + len(x)] += x[:n - i]
# chick's own audio from the MAGI-2 clip: the line (2.32-3.45 s, matching frames 70+) at 0 and at T.yell
ch, sr = sf.read('chick_full.wav'); ch = ch.mean(1) if ch.ndim > 1 else ch
def seg(a, b): return ch[int(a * sr): int(b * sr)]
fx = np.zeros(n)
for s, (a, b), g in [(0.0, (2.32, 3.45), 1.0), (T['yell'], (2.32, 3.45), 1.0)]:
    x = seg(a, b) * g; x[:200] *= np.linspace(0, 1, 200); x[-600:] *= np.linspace(1, 0, 600)
    i = int(s * SR); fx[i:i + len(x)] += x[:n - i]
sf.write('vo.wav', vo, SR); sf.write('chick.wav', fx, SR)
cues = [[T['rv'] + 0.15, 'stamp'], [T['b1'] - 0.3, 'whoosh', {'len': 0.4}], [T['b1'] + 0.15, 'pop'],
        [T['b2'] - 0.3, 'whoosh', {'len': 0.4}], [T['b2'] + 0.2, 'pop'], [T['b2'] + 0.8, 'pop_hi'], [T['b2'] + 1.35, 'tick'],
        [T['b3'] - 0.3, 'whoosh', {'len': 0.4}], [T['b3'] + 0.15, 'pop'], [T['end'] - 0.3, 'whoosh', {'len': 0.4}], [T['end'] + 0.2, 'stamp']]
json.dump({'dur': D, 'bed': 'air', 'bed_db': -32, 'cues': [[round(c[0], 2)] + c[1:] for c in cues]}, open('sound.json', 'w'))
