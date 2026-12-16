// node render.js <outdir> <line> <gold> <chapter> [stills]
const {chromium}=require('playwright');
(async()=>{const [out,line,gold,ch,mode]=process.argv.slice(2);const HOOK=process.env.HOOK||'';const DUR=HOOK?11.8:10;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const q=new URLSearchParams({line,gold,ch,dur:DUR,hook:HOOK});
await p.goto('file://'+__dirname+'/reel.html?'+q);await p.waitForTimeout(800);
const fs=require('fs');fs.mkdirSync(out,{recursive:true});
if(mode==='stills'){for(const t of [0.3,2,4,7,9.8]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}/still-${t}.png`});}}
else{for(let i=0;i<DUR*30;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${out}/${String(i).padStart(3,'0')}.png`});}}
await b.close();})();
