const {chromium}=require('playwright');(async()=>{const a=process.argv.slice(2).map(Number);const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/anim.html'+(process.env.CLEAR?'?clear=1':''));await p.waitForTimeout(800);require('fs').mkdirSync(__dirname+'/fr',{recursive:true});
if(a.length>2){for(const t of a){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+`/s${t}.png`});}}
else for(let i=a[0];i<a[1];i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({omitBackground:!!process.env.CLEAR,path:__dirname+`/fr/${String(i).padStart(4,'0')}.png`});}await br.close();})();
