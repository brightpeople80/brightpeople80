const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/scenes.html');await p.waitForTimeout(1000);
if(mode==='stills'){fs.mkdirSync(__dirname+'/stills',{recursive:true});const T=[0.5,4.2,5.6,6.9,8.6,10.6,12.6,14.6,17.2,19.5,21.8,23.9,26,30,33,38,41];
 for(const t of T){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+`/stills/${String(t).padStart(5,'0')}.png`});}}
else{fs.mkdirSync(__dirname+'/frames',{recursive:true});const N=Math.round(42.72*30);for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/frames/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}}
await b.close();})();
