# 鼓点：分带正谱差找起音，按低频、鼓腔、高频分类
import numpy as np, soundfile as sf, json
from scipy.signal import stft, find_peaks
x,sr=sf.read('drums.wav'); x=x.mean(1) if x.ndim > 1 else x; H=88; W=1024
f,t,Z=stft(x,sr,nperseg=W,noverlap=W-H,window='hann',boundary='zeros'); A=np.abs(Z)
def band(a,b): return A[(f>=a)&(f<b)]
def flux(B):
    L=np.log1p(200*B); d=L-np.roll(L,5,1); d[:,:5]=0; return np.maximum(d,0).mean(0)
F=dict(lo=flux(band(30,130)),mid=flux(band(160,420)),sn=flux(band(1500,5000)),hi=flux(band(7000,16000)))
E=dict(lo=np.sqrt((band(30,130)**2).sum(0)),mid=np.sqrt((band(160,420)**2).sum(0)),sn=np.sqrt((band(1500,5000)**2).sum(0)),hi=np.sqrt((band(7000,16000)**2).sum(0)))
def pk(v,th,d=.07): p,_=find_peaks(v,height=th*np.percentile(v,99.7),distance=int(d*sr/H)); return p
def near(p,q,w=.03): return np.abs(t[p]-t[q][:,None]).min(1)<w if len(p) else np.zeros(len(q),bool)
dt=H/sr; ah=int(.03/dt)
def energy(k,p): return np.array([E[k][q:q+ah].max() for q in p])
K=pk(F['lo'],.35); S=pk(F['sn'],.35); Hh=pk(F['hi'],.25)
ek=energy('lo',K); es=energy('sn',S); em=energy('mid',S)
sna=(es>.35*np.percentile(es,90))&(em>.25*np.percentile(em,90)); kic=ek>.35*np.percentile(ek,90)
o=lambda p,e:[[round(float(t[a])-.006,3),round(float(min(1,b)),2)] for a,b in zip(p,e/np.percentile(e,95))]
R=dict(kick=o(K[kic],ek[kic]),snare=o(S[sna],es[sna]),hat=o(Hh,energy('hi',Hh)))
json.dump(R,open('drums.json','w'))
for k,v in R.items(): print(k,len(v),[a for a,b in v if a<17][:60])
for k,v in R.items(): print(k,[a for a,b in v if 177<a<184])
