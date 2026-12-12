# Original score composed in code for this Reel. No samples, so free for commercial use.
import numpy as np, wave
SR=44100;DUR=29.0;N=int(SR*DUR)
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
# --- imagined dreams (0-10.6): warm pad + shimmering arpeggio, a lift on every cut ---
ch=[[53,57,60,64],[57,60,64,67],[50,57,60,65],[46,53,57,62]]
starts=[0,2.6,5.4,7.4]
for k,c in enumerate(ch):
    d=(starts[k+1] if k<3 else 10.6)-starts[k]
    add(pad(c,d+1.0,.16),starts[k],0)
    n_notes=int(d/.25)
    for n in range(n_notes):
        m=c[n%4]+12+(12 if n%8>4 else 0);add(piano(m,2.0,.15),starts[k]+n*.25,.5*np.sin(n))
for c0 in [2.6,5.4,7.4,8.4,9.5]: add(piano(84,1.5,.12),c0,.3)
t=np.arange(int(.8*SR))/SR;sw=.28*rng.standard_normal(len(t))*(t/.8)**3;add(sw,9.85,0)
# silence 10.65-11.1, lamp click at 11.15
L[int(10.65*SR):int(11.12*SR)]*=0;Rr[int(10.65*SR):int(11.12*SR)]*=0
add(click(.55),11.15,-.4);add(click(.25),11.25,-.4)
# --- reality (11.2-20.2): sparse low piano, typing ---
for t0,m in [(11.4,45),(12.7,52),(14.0,48),(15.4,50),(16.8,45),(18.2,53),(19.5,52)]:
    add(piano(m,4,.36),t0,-.2);add(piano(m+12,3,.12),t0+.6,.3)
def typing(a,b,v=.09):
    tt=a
    while tt<b:
        add(click(v),tt,.2);tt+=.09+.06*rng.random()
typing(12.95,13.3);typing(13.3,14.1);typing(14.6,15.35)
# --- turn (20.2-23.6): building ---
for n in range(14):
    add(piano([57,60,64,65,64,60][n%6]+(12 if n>8 else 0),2.5,.15+.012*n),20.2+n*.24,.4*np.sin(n))
add(pad([50,57,62,65],3.8,.12,att=2.6,rel=.5),20.0,0)
typing(20.4,22.4,.08)
# --- reveal (23.6-29): resolve ---
add(boom(.55),23.6);add(pad([41,53,57,60,64],5.4,.22,att=.2,rel=2.4),23.6)
for n,m in enumerate([65,69,72,76,77]):add(piano(m,4,.22),23.65+n*.12,.3*n-.6)
typing(25.1,26.2,.07)
# reverb
def rev(x):
    ir=rng.standard_normal(int(2.2*SR))*np.exp(-np.arange(int(2.2*SR))/SR*2.6);ir/=np.sqrt((ir**2).sum())
    n=len(x)+len(ir);F=np.fft.rfft;y=np.fft.irfft(F(x,n)*F(ir,n),n)[:len(x)];return x+.35*y
L2,R2=rev(L),rev(Rr)
fade=np.ones(N);fade[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
st=np.stack([L2*fade,R2*fade],1);st/=np.abs(st).max()/0.94
w=wave.open('score.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes());w.close();print('score ok')
