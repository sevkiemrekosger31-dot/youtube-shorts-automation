"""Render from the actual word clock. No browser, image APIs or fetched assets."""
from studio import *
import sys,bisect,json,re
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
from director import speech_phase
@lru_cache(None)
def face(px):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',px)

@lru_cache(256)
def phrases(words):
    """Partition a shot into short clauses. Prefer punctuation over arbitrary cuts."""
    n=len(words)
    costs=[0.]*(n+1)
    ends=[0]*n
    for start in range(n-1,-1,-1):
        best=float('inf')
        for end in range(start+1,min(n,start+6)+1):
            chars=len(' '.join(words[start:end]))
            if chars>34 and end>start+1:break
            pause=words[end-1].rstrip('”"’')[-1:]
            hard=pause in '.?!'
            score=(end-start-4)**2+costs[end]
            if end==start+1:score+=12
            if end!=n and not hard and pause not in ',:;—':
                score+=3
                if words[end-1].lower() in {'a','an','of','the','to','and','for','in','with','your','this','do','does','can','it','he','she','they','you','but','through','from'}:score+=7
            if end-start<3 and not hard and end!=n:score+=4
            if score<best:
                best=score
                ends[start]=end
            if hard:break
        costs[start]=best
    groups=[]
    i=0
    while i<n:
        groups.append((i,ends[i]))
        i=ends[i]
    return tuple(groups)


@lru_cache(512)
def lines_for(words,width):
    """Choose one or two lines, retaining the same geometry during each cue."""
    px=round(width*.063)
    limit=width*.778
    while px>1:
        font=face(px)
        lens=[font.getlength(x) for x in words]
        gap=font.getlength(' ')
        def size(a,b):
            return sum(lens[a:b])+gap*(b-a-1)
        if size(0,len(words))<=limit:
            return px,((0,len(words),size(0,len(words))),)
        options=[]
        for k in range(1,len(words)):
            a,b=size(0,k),size(k,len(words))
            if max(a,b)<=limit:
                options.append((abs(a-b),k,a,b))
        if options:
            _,k,a,b=min(options)
            return px,((0,k,a),(k,len(words),b))
        px-=1
    raise ValueError('Caption too wide')


def overlay_process(frame,d,clock,j,p,t):
    w,h=frame.size
    lo,hi=clock['idx'][j:j+2]
    if hi<=lo or t>clock['starts'][-1]+.22:return
    k=max(lo,min(hi-1,bisect.bisect_right(clock['starts'],t+.025)-1))-lo
    words=tuple(clock['words'][lo:hi])
    a,b=next((a,b) for a,b in phrases(words) if a<=k<b)
    row=words[a:b]
    px,lines=lines_for(row,w)
    f=face(px)
    draw=ImageDraw.Draw(frame)
    gap=f.getlength(' ')
    edge=max(1,round(px*.083))
    for l,(first,end,length) in enumerate(lines):
        x=w*.46-length/2
        y=h*.704+(l-(len(lines)-1)/2)*px*1.21
        for i in range(first,end):
            draw.text((round(x),round(y)),row[i],font=f,anchor='lm',
                      stroke_width=edge,stroke_fill='#12171D',
                      fill='#FFDA8B' if i+a==k else '#FFFFF9')
            x+=gap+f.getlength(row[i])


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

