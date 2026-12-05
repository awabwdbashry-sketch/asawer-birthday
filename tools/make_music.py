import numpy as np,wave
sr=44100;beat=60/84;T=(6+112)*beat+10
out=np.zeros((int(T*sr),2))
hz=lambda m:440*2**((m-69)/12)
def add(s,t0,p=.5):
 i=int(t0*sr);n=min(len(s),len(out)-i)
 if n>0:out[i:i+n,0]+=s[:n]*(1-p);out[i:i+n,1]+=s[:n]*p
tt=lambda d:np.arange(int(d*sr))/sr
def piano(m,d,v=.2):
 t=tt(d);f=hz(m);s=sum(a*np.sin(6.2832*f*k*t)*np.exp(-t*(1.6+k*1.3)) for k,a in((1,1),(2,.45),(3,.22),(4,.12),(5,.06)));return s*np.minimum(1,t*300)*v
def box(m,d=2.5,v=.08):
 t=tt(d);f=hz(m);return sum(a*np.sin(6.2832*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,2),(2.76,.3,4.5),(5.4,.12,8)))*v
def pad(ms,d,v=.06):
 t=tt(d);s=0
 for m in ms:
  for dt in(-.3,0,.3):s=s+np.sin(6.2832*(hz(m)+dt)*t)
 return s*np.minimum(1,np.minimum(t/1.2,(d-t)/1.2).clip(0))*v/3
def strg(m,d,v=.08):
 t=tt(d);s=0
 for dt in(-.25,0,.25):
  f=hz(m)+dt;vib=1+.003*np.sin(6.2832*5.2*t)
  s=s+sum(np.sin(6.2832*f*k*t*vib)/k for k in range(1,6))
 return s*np.minimum(1,t/.25)*np.minimum(1,(d-t).clip(0)/.3)*v/3
CH={'D':(38,[50,54,57,62]),'A7':(33,[52,55,57,61]),'D7':(38,[50,54,57,60]),'G':(43,[55,59,62,67])}
LC=[('D','A7','D'),('D','A7','D'),('D','D7','G'),('G','G','D')]
P=[(0,.75),(.75,.25)]
LN=[[(0,.75,57),(.75,.25,57),(1,1,59),(2,1,57),(3,1,62),(4,3,61)],
[(0,.75,57),(.75,.25,57),(1,1,59),(2,1,57),(3,1,64),(4,3,62)],
[(0,.75,57),(.75,.25,57),(1,1,69),(2,1,66),(3,1,62),(4,1,61),(5,2,59)],
[(0,.75,67),(.75,.25,67),(1,1,66),(2,1,62),(3,1,64),(4,3,62)]]
SEQ=[m for L in LN for _,_,m in L]
KNOWN=[-5,-5,-3,-5,0,-1,-5,-5,-3,-5,2,0,-5,-5,7,4,0,-1,-3,5,5,4,0,2,0]
assert SEQ==[62+k for k in KNOWN],"melody mismatch"
# intro
pdD=CH['D'][1];add(pad(pdD,6*beat+1,.04),0)
for k,i in enumerate([0,1,2,3,2,1]):add(piano(pdD[i],2.5,.14),k*beat,.4)
for v in range(4):
 sh=2 if v==3 else 0;V0=(6+28*v)*beat
 for L in range(4):
  L0=V0+7*L*beat
  for si,(off,ln) in enumerate(((0,1),(1,3),(4,3))):
   bs,pd=CH[LC[L][si]];t0=L0+off*beat
   add(pad([x+sh for x in pd],ln*beat+.8,[.04,.06,.07,.08][v]),t0)
   if si>0:
    add(piano(bs+sh+12,2,.2),t0,.4)
    for k in(1,2):add(piano(pd[(k+1)%4]+sh,1.5,.11),t0+k*beat,.45)
    if v>=2:add(box(pd[3]+24+sh,2,.04),t0+2*beat,.7)
  for rb,d,m in LN[L]:
   t=L0+rb*beat;m+=sh
   add(piano(m,max(d*beat+.6,1.2),.26 if v==0 else .2),t,.5)
   if v>=1:add(box(m+12,2.5,.07),t,.62)
   if v>=2:add(strg(m,d*beat+.4,.08),t,.5)
   if v==3 and d>=2:add(strg(m-12,d*beat+.4,.06),t,.45)
tF=(6+112)*beat
add(pad([52,56,59,64],9,.11),tF)
for m in(52,56,59,64):add(strg(m,7,.06),tF,.5)
add(piano(40,6,.25),tF,.4)
for k,m in enumerate((76,80,83,88,92)):add(box(m,4,.06),tF+.4+k*.38,.3+.1*k)
o=out.copy()
for d,g in((.37,.35),(.61,.25),(.89,.18),(1.3,.12)):
 n=int(d*sr);out[n:]+=o[:-n][:,::-1]*g
out/=np.abs(out).max()/.85
n=sr*2;out[:n]*=np.linspace(0,1,n)[:,None];n=sr*4;out[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('music/asawer.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
# verify synth pitch of piano() against the intended melody
bad=0
for m in SEQ[:12]+[69,66]:
 x=piano(m,1.0,1);x=x[:sr//2]*np.hanning(sr//2);F=np.abs(np.fft.rfft(x,sr*4));f=np.argmax(F)/4
 if round(69+12*np.log2(f/440))!=m:bad+=1
print('melody OK:',len(SEQ),'notes; pitch mismatches:',bad,'; dur',round(T,1))
