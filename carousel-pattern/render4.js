const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const pick=[1,2,5,7];for(let k=0;k<4;k++){await p.goto('file://'+__dirname+'/slides4.html?s='+pick[k]);await p.waitForTimeout(400);await p.screenshot({path:`out4/slide-${k+1}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
