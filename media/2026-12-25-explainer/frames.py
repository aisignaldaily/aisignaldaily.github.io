import sys,asyncio,os
from playwright.async_api import async_playwright
out=sys.argv[1];T=[float(x) for x in sys.argv[2:]]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();g=await b.new_page(viewport={'width':1080,'height':1920})
    await g.goto('http://localhost:8766/media/2026-12-25-explainer/reel.html');await g.wait_for_function('window.READY===true',timeout=60000)
    os.makedirs(out,exist_ok=True)
    for t in T:
      await g.evaluate(f'seek({t})');await g.screenshot(path=f'{out}/t{t:05.2f}.jpg',type='jpeg',quality=85)
    await b.close()
asyncio.run(m())
