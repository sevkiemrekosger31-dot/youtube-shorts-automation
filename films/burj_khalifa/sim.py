import numpy as np, cv2, subprocess, time, os
from eng import *
jobs=[]
def mk(name,NX,NY,cx,poly,px,ang,warm,every,nf,u=.1,re=150,D=24):
    m=np.zeros((NY,NX),np.uint8); q=rot2(poly,ang)*px; q[:,1]*=-1; cv2.fillPoly(m,[np.round((q+[cx,NY/2])*16).astype(np.int32)],1,shift=4); m[0]=m[-1]=0; m.tofile(f'sim/{name}.m')
    np.save(f'sim/{name}.npy',np.array([NX,NY,cx,px,ang,nf])); jobs.append(['sim/lbm',str(NX),str(NY),str(u),str(u*D/re),str(warm),str(every),str(nf),f'sim/{name}.m',f'sim/{name}.raw',f'sim/{name}.l'])
sq=np.array([[-12,-12],[12,-12],[12,12],[-12,12]],float)
mk('sq',480,216,110,sq,1,0,16000,22,520)
low,mid,hi=TIERS[2][2],TIERS[12][2],TIERS[22][2]
mk('nose',480,216,120,TIERS[6][2],.62,0,14000,24,300,D=26)
for n,p in (('p1',low),('p2',mid),('p3',hi)): mk(n,320,130,80,p,.42,0,11000,24,360,D=20)
t=time.time(); run=[]
while jobs or run:
    run=[r for r in run if r.poll() is None]
    while jobs and len(run)<2: run.append(subprocess.Popen(jobs.pop(0)))
    time.sleep(.3)
print(time.time()-t)
