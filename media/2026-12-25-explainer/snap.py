import sys,asyncio
from playwright.async_api import async_playwright
from PIL import Image
T=[float(x) for x in sys.argv[2:]];out=sys.argv[1]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(**({'executable_path':__import__('os').environ['CHROME']} if 'CHROME' in __import__('os').environ else {}));g=await b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e))
    await g.goto('http://localhost:8766/media/2026-12-25-explainer/reel.html');await g.wait_for_function('window.READY===true',timeout=60000)
    n=min(6,len(T));S=Image.new('RGB',(n*364,((len(T)+n-1)//n)*648))
    for i,t in enumerate(T):
      await g.evaluate(f'seek({t})');await g.screenshot(path='/tmp/s.jpg',type='jpeg',quality=85);S.paste(Image.open('/tmp/s.jpg').resize((360,640)),((i%n)*364,i//n*648))
    S.save(out,quality=80);await b.close()
asyncio.run(m())
