const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/about-v2.html?img=seated-34.png&pos=88%25');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const g=s=>{const e=document.querySelector(s).getBoundingClientRect();return [Math.round(e.top),Math.round(e.bottom)]};
const ps=[...document.querySelectorAll('.txt p')];const last=ps[ps.length-1].getBoundingClientRect();
const h=document.querySelector('.h');const rg=document.createRange();rg.selectNodeContents(h);const hb=rg.getBoundingClientRect();
return {frame:g('.frame'),hText:[Math.round(hb.top),Math.round(hb.bottom)],txtEnd:Math.round(last.bottom)}});
console.log(JSON.stringify(r));await b.close();})();
