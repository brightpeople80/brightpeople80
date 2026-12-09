# Original score composed in code for this Reel. No samples, so free for commercial use.
import numpy as np, wave
SR=44100;DUR=34.0;N=int(SR*DUR)
L=np.zeros(N);Rr=np.zeros(N)
def f(m):return 440*2**((m-69)/12)
rng=np.random.default_rng(7)
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*SR);j=min(N,i+len(sig));s=sig[:j-i]*g
    L[i:j]+=s*np.sqrt((1-pan)/2);Rr[i:j]+=s*np.sqrt((1+pan)/2)
def piano(m,dur=3.5,v=.5):
    t=np.arange(int(dur*SR))/SR;fr=f(m);s=np.zeros_like(t)
    for h,a in enumerate([1,.5,.28,.16,.09,.05],1):
        s+=a*np.sin(2*np.pi*fr*h*(1+.0004*h*h)*t)*np.exp(-t*(1.2+.9*h))
    att=np.minimum(1,t/.004);return v*s*att
def pad(ms,dur,v=.12,att=1.5,rel=2.0):
    t=np.arange(int(dur*SR))/SR;s=np.zeros_like(t)
    for m in ms:
        for d in(-.08,0,.08):
            fr=f(m)*2**(d/12)
            for h,a in enumerate([1,.35,.18,.08],1): s+=a*np.sin(2*np.pi*fr*h*t+rng.random()*6)
    env=np.minimum(1,t/att)*np.minimum(1,(dur-t)/rel);env=np.clip(env,0,1)
    return v*s*env/len(ms)/3
def click(v=.3):
    t=np.arange(int(.03*SR))/SR;return v*rng.standard_normal(len(t))*np.exp(-t*300)
def boom(v=.6):
    t=np.arange(int(3*SR))/SR;return v*np.sin(2*np.pi*(55-15*t)*t)*np.exp(-t*1.6)
# --- imagined (0-12.8): warm pad + shimmering arpeggio ---
ch=[[53,57,60,64],[57,60,64,67],[50,57,60,65],[46,53,57,62]]
for k,c in enumerate(ch):
    add(pad(c,3.9,.14),k*3.2,0)
    for n in range(12):
        m=c[n%4]+12+(12 if n%8>4 else 0);add(piano(m,2.2,.13),k*3.2+n*.267,.5*np.sin(n))
# swell into the cut
t=np.arange(int(.9*SR))/SR;sw=.25*rng.standard_normal(len(t))*(t/.9)**3;add(sw,11.9,0)
# hard stop at 12.8 (silence), lamp click at 13.35
L[int(12.8*SR):int(13.3*SR)]*=0;Rr[int(12.8*SR):int(13.3*SR)]*=0
add(click(.5),13.35,-.4)
# --- reality (13.4-23.4): sparse low piano, typing ---
for t0,m in [(13.6,45),(14.9,52),(16.2,48),(17.6,50),(19.0,45),(20.4,53),(21.8,52)]:
    add(piano(m,4,.32),t0,-.2);add(piano(m+12,3,.1),t0+.6,.3)
for k in range(26):
    tt=15.05+k*.11+.04*rng.random()
    if tt<17.95 and not(16.4<tt<17.0): add(click(.08),tt,.2)
# --- turn (23.4-27.2): building ---
for n in range(16):
    add(piano([57,60,64,65,64,60][n%6]+(12 if n>9 else 0),2.5,.14+.01*n),23.4+n*.235,.4*np.sin(n))
add(pad([50,57,62,65],4.2,.1,att=3.0,rel=.6),23.2,0)
for k in range(10): add(click(.06),23.6+k*.13,.2)
# --- reveal (27.2-34): resolve ---
add(boom(.5),27.2);add(pad([41,53,57,60,64],6.8,.2,att=.2,rel=3.0),27.2)
for n,m in enumerate([65,69,72,76,77]):add(piano(m,4,.2),27.25+n*.12,.3*n-.6)
# reverb
def rev(x):
    ir=rng.standard_normal(int(2.2*SR))*np.exp(-np.arange(int(2.2*SR))/SR*2.6);ir/=np.sqrt((ir**2).sum())
    n=len(x)+len(ir);F=np.fft.rfft;y=np.fft.irfft(F(x,n)*F(ir,n),n)[:len(x)];return x+.35*y
L2,R2=rev(L),rev(Rr)
fade=np.ones(N);fade[-int(2*SR):]=np.linspace(1,0,int(2*SR))
st=np.stack([L2*fade,R2*fade],1);st/=np.abs(st).max()/0.89
w=wave.open('score.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes());w.close();print('score ok')
