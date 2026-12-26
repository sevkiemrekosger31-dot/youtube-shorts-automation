import numpy as np, cv2, subprocess, time
from eng2 import *
jobs=[]
def mk(name,NX,NY,cx,poly,px,warm,every,nf,u=.1,re=150,D=24):
    m=np.zeros((NY,NX),np.uint8); q=np.array(poly)*px; q[:,1]*=-1; cv2.fillPoly(m,[np.round((q+[cx,NY/2])*16).astype(np.int32)],1,shift=4); m[0]=m[-1]=0; m.tofile(f'sim/{name}.m')
    np.save(f'sim/{name}.npy',np.array([NX,NY,cx,px,0,nf])); jobs.append(['sim/lbm',str(NX),str(NY),str(u),str(u*D/re),str(warm),str(every),str(nf),f'sim/{name}.m',f'sim/{name}.raw',f'sim/{name}.l'])
mk('sq',480,216,110,np.array([[-12,-12],[12,-12],[12,12],[-12,12]],float),1,16000,22,700)
for n,z in (('p1',110),('p2',300),('p3',500)): mk(n,320,111,80,outline(z,60),.30,11000,24,420,D=22)
t=time.time(); run=[]
while jobs or run:
    run=[r for r in run if r.poll() is None]
    while jobs and len(run)<2: run.append(subprocess.Popen(jobs.pop(0)))
    time.sleep(.3)
print(time.time()-t)
