"""Soundtrack: soft bell chime + pad under the hook card, her trimmed audio from 2.0 s, a resolving chord under the end card."""
import numpy as np, soundfile as sf, subprocess, io
SR=48000; A=2.0
mid,_=sf.read(io.BytesIO(subprocess.run(['ffmpeg','-v','error','-i','tmp/middle.mov','-f','wav','-ac','2','-ar','48000','-'],capture_output=True).stdout))
N=int(SR*(A+len(mid)/SR+2.6)); out=np.zeros((N,2)); i0=int(A*SR); out[i0:i0+len(mid)]+=mid
t=lambda d:np.arange(int(d*SR))/SR
def bell(f,d=2.2):
    x=t(d); return sum(a*np.sin(2*np.pi*f*h*x)*np.exp(-x/(d*dd)) for h,a,dd in ((1,1,.35),(2.76,.4,.15),(5.4,.2,.08)))
def pad(fs,d):
    x=t(d); env=np.minimum(1,x/.4)*np.minimum(1,(d-x)/.5); return sum(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x) for f in fs)*env
def add(x,at,g):
    i=int(at*SR); n=min(len(x),N-i); out[i:i+n]+=(x[:n]*g)[:,None]
for j,(f,at) in enumerate(((1318.5,.05),(1568,.35),(1975.5,.65),(2637,.95))): add(bell(f),at,.09)
add(pad([293.7,370,440,554.4],2.4),0,.03)
B=A+len(mid)/SR
add(pad([293.7,370,440,587.3],2.6),B,.035)
for j,f in enumerate((1174.7,1480,1760,2349.3)): add(bell(f,2.0),B+.3+j*.12,.07)
out=out/np.abs(out).max()*.89; sf.write('tmp/soundtrack.wav',out,SR); print('dur',N/SR)
