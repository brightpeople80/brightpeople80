const {chromium}=require('playwright');const fs=require('fs');
// WARP=beats.json: map real song time to the design beat grid (beat k at k*0.585 s), so every designed beat lands on a measured beat
const B=0.585;let warp=t=>t;
if(process.env.WARP){const bt=JSON.parse(fs.readFileSync(process.env.WARP)).beatTimes;const pts=[[0,0]].concat(bt.map((b,i)=>[b,(i+1)*B]));
 warp=t=>{for(let i=1;i<pts.length;i++){if(t<=pts[i][0]){const[a0,d0]=pts[i-1],[a1,d1]=pts[i];return d0+(t-a0)*(d1-d0)/(a1-a0)}}const[a0,d0]=pts[pts.length-2],[a1,d1]=pts[pts.length-1];return d1+(t-a1)*(d1-d0)/(a1-a0)}}
(async()=>{const [mode]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'storm.html'));await p.waitForTimeout(800);
if(mode==='stills'){for(const t of (process.env.STILLS||'0,1,5,10,13.5,16,20,24,28').split(',').map(Number)){await p.evaluate(t=>render(t),warp(t));await p.screenshot({path:`sframes/still-${t}.png`});}}
else{const n=Math.round(30*30);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),warp(i/30));await p.screenshot({path:`sframes/${String(i).padStart(4,'0')}.png`});}}
await b.close();})();
