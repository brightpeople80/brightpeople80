const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/overlay.html');await p.waitForTimeout(800);
if(mode==='stills'){fs.mkdirSync(__dirname+'/stills',{recursive:true});for(const t of [1,3.5,7.9,9.2,11.5,14.8,19.5,23,25.5]){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+`/stills/o-${t}.png`,omitBackground:true});}}
else{fs.mkdirSync(__dirname+'/frames',{recursive:true});const N=810;for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/frames/${String(i).padStart(4,'0')}.png`,omitBackground:true});}}
await b.close();})();
