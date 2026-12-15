const {chromium}=require('playwright');const L=require('./covers.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const c of L){await p.goto('file://'+__dirname+'/cover.html?'+new URLSearchParams({t:c.t,s:c.s,fs:c.fs||''}));await p.waitForTimeout(500);await p.screenshot({path:__dirname+'/covers/'+c.f+'-cover.jpg',type:'jpeg',quality:92});}
await b.close();})();
