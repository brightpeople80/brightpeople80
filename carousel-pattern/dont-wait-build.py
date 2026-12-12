src=open('fomo.html').read()
head=src[:src.index('const S={')]
tail="document.getElementById('r').innerHTML=S[new URLSearchParams(location.search).get('s')];\n</script></body></html>"
# slide1: calendar Dec with Jan 1 crossed "waiting"
days=''
for i in range(31):
    r,c=divmod(i,7); x=150+c*112; y=150+r*90
    hl=i>=6
    op=".3" if i<6 else "1"
    fill="#fdc202" if i in (6,30) else "#f4eddc"
    days+=f'<g opacity="{op}"><rect x="{x}" y="{y}" width="96" height="74" rx="10" fill="{fill}"/><text x="{x+48}" y="{y+48}" text-anchor="middle" font-family="M" font-weight="800" font-size="30" fill="#0a223c">{i+1}</text></g>'
svg1=f'''<svg style="position:absolute;left:0;top:560px" width="1080" height="640" viewBox="0 0 1080 640">
<rect x="120" y="40" width="840" height="560" rx="24" fill="#123257" stroke="#fdc202" stroke-width="4"/>
<text x="540" y="115" text-anchor="middle" font-family="M" font-weight="900" font-size="40" letter-spacing="6" fill="#fdc202">DECEMBER</text>{days}<text x="870" y="130" text-anchor="middle" font-family="M" font-weight="900" font-size="22" fill="#fdc202">TODAY ↓</text><text x="500" y="558" text-anchor="start" font-family="M" font-weight="900" font-size="30" fill="#fdc202">← YOUR FINISH LINE</text></svg>'''
s1=f'''1:`<div class="navy" style="position:absolute;inset:0">
 <div class="top" style="right:420px">THE LIFE YOU <b>KEEP PLANNING</b></div>
 <div style="position:absolute;right:80px;top:52px;background:var(--y);color:var(--navy);font-weight:900;font-size:26px;letter-spacing:.06em;padding:12px 20px;border-radius:10px;transform:rotate(2deg)">47 DAYS TO LAUNCH</div>
 <h1 style="top:190px;font-size:124px">Don’t wait for <i>January.</i></h1>
 <div style="position:absolute;left:90px;right:90px;top:470px;font-family:S;font-size:46px;line-height:1.2;color:#f4eddc">December has <span style="color:var(--y);font-style:italic">24 days left.</span> That’s enough.</div>
 {svg1}
 <div class="foot">BELINDA BRIGHT N.<span>| AUTHOR</span></div><div class="swipe">SWIPE →</div><div class="num">1/4</div></div>`,'''
svg2='''<svg style="position:absolute;left:0;top:600px" width="1080" height="500" viewBox="0 0 1080 500">
<g transform="translate(170,40)"><rect width="300" height="380" rx="14" fill="#fffdf7" stroke="#0a223c" stroke-width="5"/>
<text x="150" y="70" text-anchor="middle" font-family="M" font-weight="900" font-size="34" fill="#0a223c">2027 PLAN</text>
<path d="M40 120h220M40 170h220M40 220h220M40 270h220M40 320h160" stroke="#0a223c" stroke-width="6" opacity=".35"/>
<text x="150" y="455" text-anchor="middle" font-family="S" font-weight="700" font-size="34" fill="#0a223c">another one…</text></g>
<g transform="translate(610,40)"><rect width="300" height="380" rx="14" fill="#fdc202"/>
<path d="M90 200l45 45 85-95" fill="none" stroke="#0a223c" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
<text x="150" y="330" text-anchor="middle" font-family="M" font-weight="900" font-size="34" fill="#0a223c">1 FINISHED</text>
<text x="150" y="455" text-anchor="middle" font-family="S" font-weight="700" font-size="34" fill="#0a223c">this is the one</text></g>
<text x="540" y="250" text-anchor="middle" font-family="M" font-weight="900" font-size="60" fill="#b8902a">vs</text></svg>'''
s2=f'''2:`<div class="cream" style="position:absolute;inset:0">
 <div class="top">THE LIFE YOU <b>KEEP PLANNING</b></div>
 <h1 style="top:170px;font-size:84px">You don’t need a new plan for 2027. You need to <i>finish</i> one thing from 2026.</h1>
 {svg2}
 <div class="num">2/4</div></div>`,'''
step=lambda n,t:f'<div style="display:flex;gap:34px;align-items:center"><div style="flex:none;width:110px;height:110px;border-radius:50%;background:var(--y);color:var(--navy);font-family:M;font-weight:900;font-size:60px;display:flex;align-items:center;justify-content:center">{n}</div><div style="font-family:S;font-size:50px;line-height:1.15">{t}</div></div>'
s3=f'''3:`<div class="navy" style="position:absolute;inset:0">
 <div class="top">THE LIFE YOU <b>KEEP PLANNING</b></div>
 <h1 style="top:170px;font-size:100px">Your December <i>finish line</i></h1>
 <div style="position:absolute;left:90px;right:90px;top:500px;display:flex;flex-direction:column;gap:44px">
 {step(1,'Pick <span style="color:var(--y);font-style:italic">one</span> unfinished thing.')}
 {step(2,'Shrink it to what can be done by <span style="color:var(--y);font-style:italic">31 December.</span>')}
 {step(3,'Give it <span style="color:var(--y);font-style:italic">15 minutes</span> a day.')}
 </div>
 <div style="position:absolute;left:90px;right:90px;top:1170px;text-align:center;font-family:M;font-weight:700;font-size:32px;opacity:.85">Save this and start today.</div>
 <div class="num">3/4</div></div>`,'''
s4=src[src.index('4:`'):src.index('`};')+1]
s4=s4.replace('Know someone who can’t <i>pick just one?</i>','Know someone waiting for <i>January?</i>')
open('dont-wait.html','w').write(head+'const S={\n'+s1+s2+s3+s4+'};\n'+tail)
