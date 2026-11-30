const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const l of ['A','B']){await p.goto('file://'+__dirname+'/looks.html?l='+l);await p.waitForTimeout(500);await p.screenshot({path:`look-${l}.png`});}
await b.close();})();
