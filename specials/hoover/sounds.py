"""Quiet foley synced to this recording. Run once on the clean aligned narration."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
R,data=wavfile.read('mix.wav')
assert R==24000 and len(data)==1431000
seed=np.random.default_rng(2009)
mix=data.astype(float)/32768
track=np.zeros_like(mix)
def accent(t,d,v,f0,f1,tone=0,fade=.08):
 i=round(t*R)
 n=min(len(track)-i,round(d*R)); x=np.arange(n)/R
 if tone:
  a=np.sin(2*np.pi*x*(f0+(f1-f0)*x/(2*d)))*np.exp(-tone*x/d)
 else:
  a=sosfilt(butter(3,[f0,f1],btype='bandpass',fs=R,output='sos'),seed.normal(size=n))
  a=a/(np.std(a)+1.e-8)
 track[i:i+n]+=v*a*np.minimum(1,x/fade)*np.minimum(1,(d-x)/(.22*d))
accent(1.81,1.92,.008,210,980,fade=.51)
for j,f in enumerate([330,392,493,659]):
 accent(6.49+j*.37,.42,.017, f,f,5,.01)
accent(10.45,10.66,.006,780,3900,fade=.42)
for j in range(4):
 accent(14.96+j*.29,.45,.018,85,388,fade=.02)
 accent(14.98+j*.29,.40,.046,129,45,4,.01)
for t in (21.99,23.79,30.71,32.18,32.93,33.64,34.42,50.96):
 accent(t,.17,.019,1620,5940,fade=.01)
 accent(t,.32,.043,203,71,5,.008)
accent(25.93,1.48,.023,220,380,2,.13)
accent(27.41,1.4,.005,450,1100)
accent(30.88,1.20,.014,140,2170)
accent(33.07,2.98,.008,135,2240)
accent(40.77,4.61,.007,1020,2920,fade=.28)
for f in (803,1205,1608):
 accent(43.78,.69,.012,f,f,5,.01)
accent(48.93,1.91,.009,260,1130)
for j,f in enumerate([392,494,587,784,988]):
 accent(52.33+.138*j,1.22,.026,f,f,3,.016)
accent(55.62,3.88,.006,785,3100,fade=.44)
wavfile.write('mix.wav',R,np.int16(np.clip(mix+track,-.966,.966)*32767))
