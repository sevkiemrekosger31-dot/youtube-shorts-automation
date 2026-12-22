"""Render from the actual word clock. No browser, image APIs or fetched assets."""
from studio import *
import sys,bisect,json,re
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
from director import speech_phase, stage_progress
@lru_cache(None)
def face(px):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',px)

def overlay_process(frame,d,clock,j,p,t):
    """Original editorial treatment: compact chapter strip and word-locked captions."""
    w,h=frame.size; scale=w/720
    draw=ImageDraw.Draw(frame)
    def rect(x0,y0,x1,y1,r,fill):
        draw.rounded_rectangle(tuple(round(v*scale) for v in (x0,y0,x1,y1)),radius=round(r*scale),fill=fill)
    def stamp(x,y,text,size,color,anchor='lm'):
        f=face(max(8,round(size*scale)))
        draw.text((x*scale,y*scale),text,font=f,fill=color,anchor=anchor)
    final=len(d['scenes'])-2
    phase,completion,step=stage_progress(j,p,len(d['scenes']))
    label=d['scenes'][j][0].upper()
    if j==final: label=d['theme'].upper()
    # Avoid the top and right Shorts controls. This is step progress, not a claimed engineering statistic.
    rect(35,106,643,210,16,'#142831')
    stamp(54,127,phase,15,'#9ad6c9')
    stamp(625,127,('COMPLETE' if j>=final else '%02d / %02d'%(step,final-3) if step else 'SETUP'),15,'#ffce86','rm')
    fs=min(31,int(31*28/max(28,len(label))))
    stamp(54,163,label,fs,'#fff5df')
    rect(54,188,624,194,3,'#40535a')
    if completion>0:
        rect(54,188,54+570*completion,194,3,'#63d3ba' if j>=final else '#f4a866')
    words=clock['words'];starts=clock['starts']
    lo,hi=clock['idx'][j:j+2]
    k=max(lo,min(hi-1,bisect.bisect_right(starts,t+.025)-1))
    if t>starts[-1]+.22: return
    # One or two spoken words per caption; keep punctuation and actual timing.
    first=lo
    while first<hi:
        end=first+1
        if end<hi and len(words[first])+len(words[end])<=16 and words[first][-1] not in '?!.,;:':end+=1
        if k<end:break
        first=end
    row=words[first:end]
    size=52
    f=face(round(size*scale))
    lengths=[f.getlength(x) for x in row]
    gap=12*scale
    total=sum(lengths)+gap*(len(row)-1)
    if total>w*.78:
        f=face(max(8,round(size*scale*w*.78/total)))
        lengths=[f.getlength(x) for x in row];total=sum(lengths)+gap*(len(row)-1)
    x=w*.46-total/2;y=h*.755
    # Accent colour is reserved for the actual word being spoken.
    rect(x/scale-15,y/scale-39,(x+total)/scale+15,y/scale+39,12,'#172c36')
    for i,(word,width) in enumerate(zip(row,lengths)):
        draw.text((x,y),word,font=f,anchor='lm',fill='#ffc78c' if first+i==k else '#fff9eb')
        x+=width+gap

class Movie:
    def __init__(self,d,clock,width=720):
        self.d=d;self.clock=clock;self.stage=Stage(width,round(width*16/9))
    def frame(self,t,overlay=True):
        s=self.stage;s.reset()
        times=self.clock['times'];starts=self.clock['starts'];words=self.clock['words']
        j=max(0,min(len(times)-2,bisect.bisect_right(times,t)-1))
        a,b=times[j:j+2];p=sat((t-a)/max(.01,b-a))
        def cue(word,default):
            for k in range(*self.clock['idx'][j:j+2]):
                if re.sub('[^a-z]','',words[k].lower())==word:return sat((starts[k]-a)/(b-a))
            return default
        if self.d['section']=='locks':
            from canal import surface,detail
            (detail if 6<=j<=10 else surface)(s,t,j,p,cue)
        else:
            from workshop import construct
            action_phase=p
            if self.d['section']=='sequence' and 3<=j<len(self.d['scenes'])-2:
                action_phase=speech_phase(self.clock,j,t,self.d['shot_plan'][j-3][1])
            construct(s,self.d,t,j,p,action_phase=action_phase)
        frame=Image.frombytes('RGBA',(s.w,s.h),s.render(t),'raw','RGBA',0,-1)
        if overlay:
            overlay_process(frame,self.d,self.clock,j,p,t)
        return frame
if __name__=='__main__':
    m=Movie(json.load(open('episode.json')),json.load(open('clock.json')),1080)
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        sys.stdout.buffer.write(m.frame(i/24).tobytes())

