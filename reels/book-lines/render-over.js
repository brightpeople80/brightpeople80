// transparent text overlay: node render-over.js <outdir> <line> <gold> <chapter> <dur>
const {chromium}=require('playwright');
(async()=>{const [out,line,gold,ch,dur,times,att]=process.argv.slice(2);const D=+dur;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/reel.html?'+new URLSearchParams({line,gold,ch,dur:D,clear:1,times:times||'',att:att||'',hook:process.env.HOOK||''}));await p.waitForTimeout(800);
require('fs').mkdirSync(out,{recursive:true});
for(let i=0;i<D*30;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${out}/${String(i).padStart(3,'0')}.png`,omitBackground:true});}
await b.close();})();
