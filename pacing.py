"""Remove excess silence while preserving natural intonation and breath onsets."""
import numpy as np

def edit(y,rate):
    step=rate//100
    quiet=np.max(abs(y[:len(y)//step*step].reshape(-1,step)),axis=1)<.009
    edges=np.flatnonzero(np.diff(np.r_[0,quiet.astype(int),0])).reshape(-1,2)
    cuts=[]
    for a,b in edges[::-1]:
        if b-a<49:continue
        i=(a+18)*step;j=(b-16)*step
        y[i-100:i]*=np.linspace(1,0,100)
        y[j:j+100]*=np.linspace(0,1,100)
        y=np.r_[y[:i],y[j:]]
        cuts.append((i/rate,j/rate))
    return y,cuts
