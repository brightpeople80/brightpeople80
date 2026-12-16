const {chromium}=require('playwright');(async()=>{const [a,b]=process.argv.slice(2).map(Number);const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/anim.html');await p.waitForTimeout(700);require('fs').mkdirSync(__dirname+'/fr',{recursive:true});
for(let i=a;i<b;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/fr/${String(i).padStart(4,'0')}.png`,omitBackground:true});}await br.close();})();
