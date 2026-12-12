const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/scenes.html');await p.waitForTimeout(1000);
for(let i=+process.argv[2];i<=+process.argv[3];i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/frames/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
