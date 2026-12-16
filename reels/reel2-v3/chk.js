const {chromium}=require('playwright');(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/anim.html');await p.waitForTimeout(700);
for(const t of [3,7.5,13.2,17.5,18.2,26]){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+'/t'+t+'.png'});}await br.close();})();
