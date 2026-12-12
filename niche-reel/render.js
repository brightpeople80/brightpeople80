const {chromium}=require('playwright');
(async()=>{const [mode]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel.html');await p.waitForTimeout(800);
const DUR=await p.evaluate(()=>window.DUR);
if(mode==='stills'){for(const t of [1.5,6,8.5,12,15.5,19.5]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`frames/still-${t}.png`});}}
else{const n=Math.round(DUR*30);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`frames/${String(i).padStart(4,'0')}.png`});}}
await b.close();})();
