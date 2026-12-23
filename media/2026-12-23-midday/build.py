import json,sys
vo=json.load(open('vo.json'))
cfg=open('cfg.part').read().replace('__VO__',json.dumps(vo))
h=open('helpers.part').read().replace('__CFG__',cfg)
open('reel.html','w').write(open('head.part').read()+h+open('seek.part').read())
