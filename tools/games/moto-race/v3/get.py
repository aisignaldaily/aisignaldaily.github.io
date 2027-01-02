import json,urllib.request as u,os,sys
H={'User-Agent':'aisignaldaily'}
def g(x):return u.urlopen(u.Request(x,headers=H),timeout=300).read()
def tex(n,res='1k',maps=('Diffuse','nor_gl','Rough')):
    f=json.loads(g('https://api.polyhaven.com/files/'+n))
    for m in maps:
        k=m if m in f else {'Diffuse':'diff','Rough':'rough'}.get(m,m)
        if k not in f: print('no',n,m,list(f)); continue
        p=f'a/{n}_{m}.jpg'
        if not os.path.exists(p): open(p,'wb').write(g(f[k][res]['jpg']['url']))
def model(n,res='1k'):
    f=json.loads(g('https://api.polyhaven.com/files/'+n))['gltf'][res]['gltf']; d=f'a/{n}'; os.makedirs(d,exist_ok=True)
    def sv(p,url):
        p=os.path.join(d,p); os.makedirs(os.path.dirname(p),exist_ok=True)
        if not os.path.exists(p): open(p,'wb').write(g(url))
    sv(n+'.gltf',f['url'])
    for k,v in f['include'].items(): sv(k,v['url'])
    print(n,sum(v['size'] for v in f['include'].values())//1000,'KB')
for t in ['asphalt_02','rock_face_03','cliff_side','rock_wall_02','aerial_grass_rock','aerial_rocks_02','rocky_terrain_02','coast_sand_rocks_02','dry_riverbed_rock','seaside_rock']: tex(t)
for m in ['namaqualand_boulder_04','namaqualand_boulder_05','searsia_lucida','searsia_burchellii','wild_rooibos_bush','shrub_04','grass_medium_01','island_tree_02','quiver_tree_02','concrete_road_barrier_02']:
    try: model(m)
    except Exception as e: print(m,e)
