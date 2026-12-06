const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=4;i++){await p.goto('file://'+__dirname+'/idea-filter.html?s='+i);await p.waitForTimeout(500);await p.screenshot({path:`idea-filter/slide-${i}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
