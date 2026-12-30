"""Original synthesised comedy music and sound effects, plus the final voice mix. No samples, no licences needed."""
import numpy as np, wave, math
from timing import *
SR=44100; N=int(END*SR); M=np.zeros(N); X=np.zeros(N); R=np.random.default_rng(4)   # M=music bus, X=effects bus
def add(B,t,s,g=1):
    i=int(t*SR)
    if i<0 or i>=N: return
    n=min(len(s),N-i); B[i:i+n]+=g*s[:n]
def tt(d): return np.arange(int(d*SR))/SR
def pluck(f,d=.4): x=tt(d); return (np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)+.2*np.sin(6*np.pi*f*x))*np.exp(-x*11)*np.minimum(1,x*400)
def nz(d): return R.normal(0,1,int(d*SR))
def lpf(s,k): return np.convolve(s,np.ones(k)/k,'same')
def sweep(a,b,d,dec=6): x=tt(d); f=a*(b/a)**(x/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*dec)*np.minimum(1,x*300)
def pop(): return sweep(420,980,.11,16)
def whoosh(d=.35): x=tt(d); return lpf(nz(d),14)*np.sin(np.pi*x/d)**2*1.6
def thud(): return sweep(150,45,.35,11)*1.3+np.pad(lpf(nz(.05),8),(0,int(.35*SR)-int(.05*SR)))*.6
def clink(): x=tt(.6); return sum(np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,d in((2350,14),(3720,18),(5210,25)))*.3
def ding(): x=tt(.9); return sum(np.sin(2*np.pi*f*x)*np.exp(-x*6) for f in(1318,1976,2637))*.33
def crunch():
    o=np.zeros(int(.16*SR))
    for _ in range(7): k=R.integers(0,len(o)-500); o[k:k+400]+=R.normal(0,1,400)*np.exp(-np.arange(400)/90)
    return o*.6
def scrape(d=.45): x=tt(d); return lpf(nz(d),5)*(np.sin(2*np.pi*46*x)>.1)*np.sin(np.pi*x/d)*.9+np.sin(2*np.pi*(310+50*x/d)*x)*.15*np.sin(np.pi*x/d)
def cricket(): x=tt(.28); return np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*26*x)>0)*np.sin(np.pi*x/.28)
def honk(f): x=tt(.32); return np.sign(np.sin(2*np.pi*f*x))*.3*np.sin(np.pi*x/.32)*np.minimum(1,x*60)
def tune(on,bpm=126,chords=None,mel=(0,2,1,2,0,1,2,1)):
    """bouncy plucked tune. on=[(start,end)] = when it plays; leave gaps for awkward silences. Change bpm, chords and mel per episode."""
    e=60/bpm/2; ch=chords or [(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]
    for k in range(int(END/e)):
        t=k*e
        if not any(a<=t<b for a,b in on): continue
        c=ch[(k//8)%len(ch)]; b=k%8
        if b in(0,4): add(M,t,pluck(c[0]/2 if b==0 else c[2]/4,.35),.5)
        if b%2: add(M,t,pluck(c[1],.2),.16); add(M,t,pluck(c[2],.2),.16)
        if b in(0,2,3,5,6): add(M,t,pluck(c[mel[b]]*2,.3),.26)
        if b in(2,6): add(M,t,lpf(nz(.04),2)*np.exp(-tt(.04)*90),.12)
def heaven(a,b):
    """angelic chord from a to b"""
    x=tt(b-a); env=np.minimum(1,x/.5)*np.minimum(1,(b-a-x)/.05)
    for f in(261.6,329.6,392,523.3,659.3,784): add(M,a,(np.sin(2*np.pi*f*x+.8*np.sin(2*np.pi*5*x))+.3*np.sin(4*np.pi*f*x))*env,.05)
    for j,f in enumerate((523,659,784,1047,1319,1568)): add(X,a+j*.07,pluck(f,.7),.28)
def sad_trombone(t):
    for j,(q,d) in enumerate(((196,.28),(185,.28),(174.6,.28),(164.8,.75))):
        x=tt(d); add(X,t+j*.28,(np.sin(2*np.pi*q*x+.5*np.sin(2*np.pi*6*x)*(j==3))+.5*np.sin(4*np.pi*q*x)+.3*np.sin(6*np.pi*q*x))*np.minimum(1,x*50)*np.minimum(1,(d-x)*20),.2)
def finish(voice='voice.wav',out='mix.wav',bleep=()):
    """places the voice (44.1k mono wav) with the scripted pauses, ducks music under it, writes the mix"""
    V=np.zeros(N); g=1
    if HAS_VOICE:
        w=wave.open(voice); v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; p=0
        for o,c in zip(OFF,CUT):
            q=min(len(v),int(c*SR)); seg=v[p:q].copy(); f=min(200,len(seg)//2)
            if f: seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
            add(V,p/SR+o,seg); p=q
        V*=.9/abs(V).max(); BL=np.zeros(N)
        for row in WORDS:
            for w,b0,b1 in row:
                if any(k in w.lower() for k in bleep):
                    i0,i1=int((b0-.01)*SR),int(b1*SR); on=np.nonzero(np.convolve(abs(V[i0:i1]),np.ones(400)/400,'same')>.012)[0]; i1=i0+(on[-1] if len(on) else i1-i0); n=i1-i0; x=np.arange(n)/SR
                    keep=int(.035*SR); V[i0+keep:i1]=0; V[i0:i0+keep]*=np.linspace(1,0,keep); BL[i0+keep//2:i1]+=.34*(np.sin(2*np.pi*1000*x)*np.minimum(1,x*200)*np.minimum(1,(x[-1]-x)*200))[keep//2:]
        V=V+BL; g=1-.62*np.clip(np.convolve((abs(V)>.03).astype(float),np.ones(9000)/9000,'same')*2.5,0,1)
    s=np.tanh(V+(M*.42+X*.5)*g); w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s*32000).astype('<i2').tobytes()); w.close()
