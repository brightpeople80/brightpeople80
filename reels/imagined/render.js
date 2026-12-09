const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [mode,a,b]=process.argv.slice(2);const br=await chromium.launch({args:['--allow-file-access-from-files','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('file://'+__dirname+'/'+(process.env.SCENE||'scene.html'));await p.waitForFunction(()=>window.ready&&window.ready(),null,{timeout:30000});await p.waitForTimeout(500);
if(mode==='stills'){fs.mkdirSync(__dirname+'/stills',{recursive:true});const T=(process.env.TS||'2,5.5,7.5,9.2,10.6,12.0,13.9,16.8,18.6,21,22.9,25.5,29,33').split(',').map(Number);
 for(const t of T){await p.evaluate(t=>render(t),t);await p.screenshot({path:__dirname+`/stills/${String(t.toFixed(1)).padStart(4,'0')}.jpg`,type:'jpeg',quality:85});}}
else{fs.mkdirSync(__dirname+'/frames',{recursive:true});for(let i=+a;i<+b;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:__dirname+`/frames/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}}
await br.close();})();
