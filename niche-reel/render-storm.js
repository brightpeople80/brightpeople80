const {chromium}=require('playwright');
(async()=>{const [mode]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'storm.html'));await p.waitForTimeout(800);
if(mode==='stills'){for(const t of [0,1,5,10,13.5,16,20,24,28]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`sframes/still-${t}.png`});}}
else{const n=Math.round(30*30);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`sframes/${String(i).padStart(4,'0')}.png`});}}
await b.close();})();
