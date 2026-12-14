const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const src=fs.readFileSync('../../builds/invoice-tracker/index.html','utf8').replace(/&/g,'&amp;').replace(/</g,'&lt;');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:780,height:800}});
await p.setContent(`<html><body style="margin:0;background:#16191d"><pre style="margin:0;padding:70px 26px;font:17px/1.45 'DejaVu Sans Mono',monospace;color:#cfe9df;white-space:pre-wrap;word-break:break-all">${src}</pre></body></html>`);
await p.screenshot({path:'code.png',fullPage:true});await b.close();})();
