const {chromium}=require('playwright');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel.html');await p.waitForTimeout(800);
const fs=require('fs');fs.mkdirSync(__dirname+'/frames',{recursive:true});
if(mode==='stills'){for(const t of [2.45,4.95,7.45,9.9]){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+`/still-${t}.png`});}}
else{for(let i=0;i<300;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/frames/${String(i).padStart(3,'0')}.png`});}}
await b.close();})();
