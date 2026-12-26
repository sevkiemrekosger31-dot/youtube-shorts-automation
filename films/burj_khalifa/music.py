"""Muzik yatagi (tamamen hesaplanmis, telifsiz), efektler, anlatim karisimi"""
import json,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
R=48000; TL=json.load(open('timeline.json')); N=int(TL['total']*R)+R//2; SC={s['id']:s for s in TL['scenes']}
rng=np.random.default_rng(7); t_=lambda d:np.arange(int(d*R))/R
def bp(a,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],fs=R,btype='band',output='sos'),a)
def lp(a,f,o=2): return sosfilt(butter(o,f,fs=R,output='sos'),a)
M=np.zeros((N,2),np.float32)
def put(B,a,t,g=1.,pan=0.):
    i=int(t*R)
    if i<0 or i>=N: return
    a=a[:N-i]; B[i:i+len(a),0]+=a*g*np.sqrt((1-pan)/2)*1.41; B[i:i+len(a),1]+=a*g*np.sqrt((1+pan)/2)*1.41
f=lambda m:440*2**((m-69)/12)
# akorlar: re minor merkezli, sahneye gore ruh hali
CH={'a':[(38,57,62,65,69),(34,58,62,65,70),(41,57,60,65,69),(36,55,60,64,67)],'b':[(38,57,62,64,69),(43,58,62,67,70),(34,58,62,65,69),(36,55,60,64,69)],'s':[(38,57,62,65,69),(38,58,62,65,70)],'z':[(41,57,60,65,69),(36,55,60,64,67),(38,57,62,65,69),(34,58,62,65,70)]}
MOOD=dict(acilis='a',fikir='b',zemin='s',kazik='b',radye='b',plan='a',ruzgar='a',kalip='b',beton='z',kisalma='b',insan='s',uc='z',cephe='b',icerisi='z',takvim='a',kapanis='z')
PULSE=dict(acilis=.5,fikir=.5,zemin=.15,kazik=.8,radye=.5,plan=.6,ruzgar=.9,kalip=1.,beton=1.,kisalma=.4,insan=0,uc=.9,cephe=.8,icerisi=.8,takvim=1.,kapanis=.5)
BAR=60/84*4
def pad(notes,d):
    t=t_(d+2.2); a=np.zeros((len(t),2))
    env=np.minimum(1,t/1.4)*np.clip((d+2.2-t)/2.4,0,1)
    for j,m in enumerate(notes):
        for det,pan in((-.06,-.6),(.05,.6),(0,0)):
            ff=f(m+det); w=sum(np.sin(2*np.pi*ff*k*t+rng.random()*6.3)/k**(1.9 if m>50 else 1.5) for k in range(1,6 if m>50 else 5)); w*=1+.12*np.sin(2*np.pi*(.11+.03*j)*t+j); a[:,0]+=w*(1-pan)/2; a[:,1]+=w*(1+pan)/2
    return a*env[:,None]*.05
def pluck(m,d=1.6): t=t_(d); ff=f(m); return (np.sin(2*np.pi*ff*t)+.45*np.sin(4*np.pi*ff*t)*np.exp(-t*5)+.18*np.sin(2*np.pi*ff*3.01*t)*np.exp(-t*9))*np.exp(-t*3.4)*np.minimum(1,t/.004)*.16
def kick(): t=t_(.5); return np.sin(2*np.pi*(46*t+38*(1-np.exp(-t*24))/24))*np.exp(-t*8.5)*.5
def tick(): t=t_(.06); return bp(rng.normal(size=len(t)),4000,9000)*np.exp(-t*80)*.16
for s in TL['scenes']:
    i=s['id']; t0=s['off']; d=s['n']/30; ch=CH[MOOD[i]]; p=PULSE[i]; nb=int(np.ceil(d/BAR)); 
    for b in range(nb):
        T=t0+b*BAR; dd=min(BAR,t0+d-T)
        if dd<.6: continue
        c=ch[b%len(ch)]; a=pad(c,dd); k=int(T*R); e=min(N,k+len(a)); M[k:e]+=a[:e-k]
        if p>0:
            pat=[1,3,2,4,3,2,4,3]
            for q in range(8):
                if q*BAR/8<dd: put(M,pluck(c[pat[q]]+12),T+q*BAR/8,.5*p*(1 if q%2==0 else .7),.5*(-1)**q)
        if p>=.6:
            for q in range(4):
                if q*BAR/4<dd: put(M,kick(),T+q*BAR/4,.55*p*(1 if q%2==0 else .55))
            for q in range(16):
                if q*BAR/16<dd: put(M,tick(),T+q*BAR/16,.5*p*(1 if q%4==2 else .4),.3)
# hafif yanki
ir=rng.normal(size=(int(2.2*R),2))*np.exp(-np.arange(int(2.2*R))/R*2.6)[:,None]; ir=np.stack([lp(ir[:,0],3500),lp(ir[:,1],3500)],1); ir/=np.sqrt((ir**2).sum(0)); 
wet=np.stack([fftconvolve(M[:,c],ir[:,c])[:N] for c in(0,1)],1); M=(M*.8+wet*.5).astype(np.float32)
M/=np.sqrt((M**2).mean())/.09
# ---- efektler
F=np.zeros((N,2),np.float32)
def whoosh(d=.9,lo=300,hi=3500):
    t=t_(d); n=rng.normal(size=len(t)); a=np.zeros(len(t)); K=12
    for k in range(K):
        c=lo*(hi/lo)**(np.sin(np.pi*(k+.5)/K)); w=np.clip(1-abs(t/d*K-k-.5),0,1); a+=bp(n,c*.7,min(c*1.4,20000))*w
    return a*np.sin(np.pi*t/d)**1.5*.5
def boom(d=2.): t=t_(d); return (np.sin(2*np.pi*(38*t+30*(1-np.exp(-t*12))/12))*np.exp(-t*2.6)+lp(rng.normal(size=len(t)),180)*np.exp(-t*6)*.8)*.6
def clank(m=0): t=t_(.9); return sum(np.sin(2*np.pi*q*t+m)*np.exp(-t*z) for q,z in((820+m*60,9),(1390,12),(2210,16),(3480,22)))*.09
def rumble(d,lo=35,hi=220): t=t_(d); return bp(rng.normal(size=len(t)),lo,hi)*np.minimum(1,t/.4)*np.clip((d-t)/.5,0,1)*(1+.4*np.sin(2*np.pi*7*t))*.8
def wind(d): t=t_(d); n=rng.normal(size=len(t)); return (bp(n,250,700)*(1+.6*np.sin(2*np.pi*.23*t))+bp(n,900,1500)*.5*(1+.8*np.sin(2*np.pi*.41*t+1)))*np.minimum(1,t/1.)*np.clip((d-t)/1.,0,1)*.7
def pop(m=76): t=t_(.18); return np.sin(2*np.pi*f(m)*t)*np.exp(-t*26)*.2
def fire(): t=t_(1.6); return (bp(rng.normal(size=len(t)),60,900)*np.exp(-t*4)+bp(rng.normal(size=len(t)),2500,8000)*np.exp(-t*3)*(rng.random(len(t))>.93)*1.2)*.9
q=lambda i,k:SC[i]['off']+SC[i]['q'][k][0]
e=lambda i,k:SC[i]['off']+SC[i]['q'][k][1]
for s in TL['scenes'][1:]: put(F,whoosh(),s['off']-.45,.8); put(F,boom(1.6),s['off']+.1,.45)
put(F,boom(2.6),.15,.7); a=q('acilis',5); put(F,whoosh(3.,200,5000),a+.5,.9); put(F,boom(3.),e('acilis',5)+.3,1.); put(F,wind(q('acilis',4)-q('acilis',3)+2),q('acilis',3)-.4,.45)
put(F,rumble(2.6),q('zemin',0)+.2,.6); put(F,rumble(3.6,60,400),q('zemin',4)+.4,.45)
for k in range(17): put(F,boom(.5),q('kazik',0)+1.4+k*.05,.10)
for k in range(24): put(F,pop(72+k%5*2),q('kazik',1)+k*.075,.35,(k%3-1)*.5)
put(F,rumble(e('kazik',3)-q('kazik',3)-.3,60,420),q('kazik',3)+.25,.5); put(F,clank(),q('kazik',4)+.2,.8); put(F,rumble(4,40,160),q('kazik',5),.55); put(F,boom(1.4),q('kazik',9)+1.2,.8)
put(F,rumble(2.2,40,160),q('radye',0)+.3,.6)
for k in range(4): put(F,boom(.7),q('radye',1)+(e('radye',1)-q('radye',1))*.42+k*.45,.45)
put(F,whoosh(1.2,500,6000),q('plan',0)+.3,.9); put(F,wind(4),q('plan',4)+1.4,.5)
put(F,wind(e('ruzgar',3)-SC['ruzgar']['off']),SC['ruzgar']['off'],.55); put(F,wind(e('ruzgar',7)-q('ruzgar',4)),q('ruzgar',4),.4)
put(F,clank(),q('kalip',2)+2.5,1.); put(F,clank(2),q('kalip',3)+1.3,1.); put(F,rumble(2.4,40,170),q('kalip',4)+.3,.6); put(F,clank(1),q('kalip',5)+1.4,.8); put(F,rumble(2.4,90,300),q('kalip',5)+3.,.4)
for k in range(3): put(F,pop(84),q('kalip',8)+.6+k*.5,.7,k-1.)
put(F,rumble(q('beton',2)-q('beton',1),35,150),q('beton',1),.5)
for k in range(9): put(F,clank(k%4)*.5,q('beton',2)+3.4+k*.22,.5,(k%3-1)*.4)
L4=e('beton',4)-q('beton',4)
for T,g in((q('beton',3)+1.4,.5),(q('beton',4)+.3,.55),(q('beton',4)+L4*.6,.6),(q('beton',5)+.5,1.1)): put(F,boom(1.8),T,g)
put(F,clank(1),q('uc',3)+1.2,.6); 
for k in range(7): put(F,clank(k%3),q('uc',3)+.9+k*.6,.35,(k%3-1)*.3)
P=(q('uc',6)-q('uc',4)-2.)/8
for k in range(8): put(F,rumble(P*.8,50,190),q('uc',4)+1.6+k*P,.6); put(F,clank(2),q('uc',4)+1.6+(k+.8)*P,.3)
put(F,boom(3.),q('uc',7)+2.,1.)
for k in range(3): put(F,clank(k),q('cephe',4)+1.4+k*.55,.6)
for k in range(40): put(F,pop(80+k%4*3),q('cephe',7)+(e('cephe',7)-q('cephe',7))*.5+k*.04,.2,(k%5-2)*.3)
for k in range(5): put(F,rumble(.7,150,900),q('icerisi',4)+.4+k*.95,.25)
put(F,boom(1.5),q('takvim',3)+1.6,.6)
for k in range(12): put(F,fire(),q('takvim',5)+.35+k*.42,.30,((k*7)%5-2)*.35)
put(F,boom(2.4),q('kapanis',3)+.1,.6)
# ---- anlatim
v,r=sf.read('out/narration.wav'); assert r==R; v=np.pad(v,(0,max(0,N-len(v))))[:N]
sf.write('out/v48.wav',v.astype(np.float32),R)
subprocess.run(['ffmpeg','-v','error','-y','-i','out/v48.wav','-af','highpass=f=76,equalizer=f=220:t=q:w=1.1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,treble=g=2:f=7000,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000','-ar','48000','out/v_isl.wav'],check=True)
v,_=sf.read('out/v_isl.wav',dtype='float32'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
fr=np.sqrt((np.pad(v,(0,-len(v)%800)).reshape(-1,800)**2).mean(1)); act=np.clip(fr/.04,0,1); env=gaussian_filter1d(maximum_filter1d(act,21),6); duck=np.interp(np.arange(N)/800,np.arange(len(env)),1-.62*env)
fade=np.minimum(1,np.arange(N)/R/1.2)*np.clip((TL['total']-np.arange(N)/R)/2.5,0,1)
bed=(M*.62+0)*(duck*fade)[:,None]; fx=F*(1-.45*np.interp(np.arange(N)/800,np.arange(len(env)),env))[:,None]*fade[:,None]*.85
ld=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); sp=act.max() and np.interp(np.arange(N)/800,np.arange(len(act)),act)>.5
print('ses',ld(v[sp]),'muzik konusurken',ld(bed[sp]),'efekt',ld(fx[sp]))
sf.write('out/fon.wav',(bed+fx).astype(np.float32),R); sf.write('out/mix.wav',(bed+fx+v[:,None]).astype(np.float32),R)
import re
for n,I in(('mix',-14),):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f'out/{n}.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{n}.wav','-af',f'volume={I-L:.2f}dB,alimiter=limit=0.82:attack=4:release=60:level=0,aresample=48000','-ar','48000','-c:a','aac','-b:a','192k',f'out/{n}.m4a'],check=True); print(n,L)
