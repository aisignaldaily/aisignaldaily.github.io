import sys,asyncio,os,json
from playwright.async_api import async_playwright
k,n=int(sys.argv[1]),int(sys.argv[2])
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(**({'executable_path':__import__('os').environ['CHROME']} if 'CHROME' in __import__('os').environ else {}));g=await b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e))
    await g.goto('http://localhost:8766/media/2026-12-25-explainer/reel.html');await g.wait_for_function('window.READY===true',timeout=60000)
    tot=round(await g.evaluate('TIMING.END')*30);os.makedirs('fr',exist_ok=True)
    for i in range(tot*k//n,tot*(k+1)//n):
      await g.evaluate(f'seek({i/30})');await g.screenshot(path=f'fr/f{i:04d}.jpg',type='jpeg',quality=93)
    print('done',k);await b.close()
asyncio.run(m())
