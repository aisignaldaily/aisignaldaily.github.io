import json,sys
L1=float(sys.argv[1]); L5=float(sys.argv[2])
d=[2.075,L1,4.713,4.509,1.707,L5]; st=[0.15,3.1,7.1,11.9,16.7,19.65]
L=["Nobody brings four pies this year.","One prompt. Claude built this dinner list.","Tap a dish, add your name. Already taken? It tells you who.","Red means still missing. Share puts the whole list in one link.","Send this to whoever's hosting dinner.","Tonight at five forty-five, we start another one with AI."]
vo=[[a,b,c] for a,b,c in zip(st,d,L)]
cfg=open('cfg.part').read().replace('__VO__',json.dumps(vo)).replace('__L1__',str(L1)).replace('__L5__',str(L5))
h=open('helpers.part').read().replace('__CFG__',cfg)
open('reel.html','w').write(open('head.part').read()+h+open('seek.part').read())
json.dump(vo,open('vo.json','w'))
print('END',19.65+L5+0.7-0.05)
