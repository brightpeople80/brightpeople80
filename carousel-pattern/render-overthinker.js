const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let k=1;k<=7;k++){await p.goto('file://'+__dirname+'/overthinker.html?s='+k);await p.waitForTimeout(600);await p.screenshot({path:`overthinker/slide-${k}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
