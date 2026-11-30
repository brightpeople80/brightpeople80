const {chromium}=require('playwright');
const EP=[
 {n:2,hook:"TOO MANY<br><i>IDEAS?</i>",cards:['NEW IDEA','FOLDERS','PLANS','NOTEBOOK','NEW MONDAY','SAVED IDEAS','ANOTHER PLAN'],l1:"New plans<br><i>every day.</i>",l2:"One thing<br><i>at a time.</i>"},
 {n:3,fs:100,hook:"WHY CAN'T I<br><i>FINISH ANYTHING?</i>",cards:['NEW IDEA','HALF-DONE','DRAFT 1','NOTEBOOK','NEXT WEEK','ONLINE COURSE','SIDE PROJECT'],l1:"I wasn't finishing<br><i>any of it.</i>",l2:"This time<br><i>I finished it.</i>"},
 {n:4,fs:100,hook:"WAITING FOR<br><i>THE PERFECT TIME?</i>",cards:['NEW IDEA','NEXT YEAR','WHEN I HAVE TIME','NOTEBOOK','AFTER THE HOLIDAYS','NEW MONDAY','ONE DAY'],l1:"You don't need<br><i>perfect circumstances</i>",l2:"…to <i>begin.</i>"},
 {n:5,fs:112,hook:"OVERTHINKING<br><i>EVERY DECISION?</i>",cards:['NEW IDEA','WHAT IF?','OPTION B','NOTEBOOK','10 TABS OPEN','PROS & CONS','MAYBE LATER'],l1:"Many possibilities.",l2:"Struggling to<br><i>choose just one.</i>"}];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/../storm4.html');await p.waitForTimeout(800);
for(const e of EP){
 const set=async(t,mode)=>{await p.evaluate(([t,e,mode])=>{render(t);
  const h0=document.getElementById('t0');h0.innerHTML=e.hook;h0.style.fontSize=(e.fs||132)+'px';
  document.querySelectorAll('.card b').forEach((x,i)=>x.textContent=e.cards[i]);
  const t1=document.getElementById('t1');if(mode){t1.innerHTML=mode===1?e.l1:e.l2;t1.style.opacity=1}
 },[t,e,mode]);};
 await set(1,0);await p.screenshot({path:`episodes/ep${e.n}-a.png`});
 await set(13.6,1);await p.screenshot({path:`episodes/ep${e.n}-b.png`});
 await set(17.5,2);await p.evaluate(()=>{document.getElementById('t2').style.opacity=0});await p.screenshot({path:`episodes/ep${e.n}-c.png`});}
await b.close();})();
