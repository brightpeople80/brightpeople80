const {chromium}=require('playwright');
(async()=>{const [img,pos,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/about-v2.html?img='+encodeURIComponent(img)+'&pos='+encodeURIComponent(pos));await p.waitForTimeout(600);
await p.screenshot({path:out});await b.close();})();
