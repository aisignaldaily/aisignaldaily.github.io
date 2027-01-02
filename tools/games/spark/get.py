import json,urllib.request as u,os,sys
H={'User-Agent':'aisignaldaily'};g=lambda x:json.load(u.urlopen(u.Request(x,headers=H)))
def get(url,p):
    if os.path.exists(p):return
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(u.urlopen(u.Request(url,headers=H)).read())
for a in sys.argv[2:]:
    b=g('https://api.polyhaven.com/files/'+a)['gltf'];r=sys.argv[1] if sys.argv[1] in b else '1k';b=b[r]['gltf'];t=b['size']+sum(v['size'] for v in b['include'].values());print(a,r,round(t/1e6,1),'MB',flush=True)
    if t>160e6:print('skip');continue
    get(b['url'],f'a/{a}/{a}.gltf')
    for k,v in b['include'].items():get(v['url'],f'a/{a}/{k}')
