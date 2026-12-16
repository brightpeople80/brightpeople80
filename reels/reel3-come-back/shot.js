const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let n=1;n<=5;n++){await p.goto('file://'+__dirname+'/board.html?n='+n);await p.waitForTimeout(600);await p.screenshot({path:__dirname+`/scene${n}.jpg`,type:'jpeg',quality:88});}await b.close();})();
