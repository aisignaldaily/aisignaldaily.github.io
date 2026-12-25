import sys, json, re
sys.path.insert(0, '/home/user/fx25/lib')
from llama_cpp import Llama
base = '/home/user/fx25/'
info = open(base+'shop_info.md').read()
dms = [l.split(') ',1)[1].strip() for l in open(base+'dms.md') if re.match(r'^\d\.', l)]
times = [re.search(r'\((.*?)\)', l).group(1) for l in open(base+'dms.md') if re.match(r'^\d\.', l)]
which = sys.argv[1]; seeds = range(int(sys.argv[2]), int(sys.argv[3])+1)
sysmsg = open(base+f'prompt_{which}.txt').read().strip() + "\n\n" + info
llm = Llama(model_path=base+'qwen3-4b-q4km.gguf', n_ctx=2048, n_threads=int(sys.argv[4]) if len(sys.argv)>4 else 4, verbose=False)
out = open(base+f'results_{which}.jsonl','a')
for s in seeds:
    for i, dm in enumerate(dms):
        user = f"It is Wednesday, December 23, {times[i]}. The salon is closed. Customer message:\n{dm} /no_think"
        r = llm.create_chat_completion(messages=[{"role":"system","content":sysmsg},{"role":"user","content":user}], temperature=0.7, top_p=0.8, max_tokens=220, seed=s)
        t = r['choices'][0]['message']['content']
        t = re.sub(r'<think>.*?</think>', '', t, flags=re.S).strip()
        out.write(json.dumps({"seed":s,"prompt":which,"dm":i+1,"reply":t})+"\n"); out.flush()
