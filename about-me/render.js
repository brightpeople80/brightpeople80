const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/about.html');await p.waitForTimeout(500);
await p.screenshot({path:'about-me-4x5.png'});await b.close();})();
