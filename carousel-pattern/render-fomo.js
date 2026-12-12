const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let k=1;k<=4;k++){await p.goto('file://'+__dirname+'/fomo.html?s='+k);await p.waitForTimeout(500);await p.screenshot({path:`fomo/slide-${k}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
