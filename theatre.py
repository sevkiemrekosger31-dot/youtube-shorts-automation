"""Render from the actual word clock. No browser, image APIs or fetched assets."""
from studio import *
import sys,bisect,json,re
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def face(px):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',px)

def type_line(frame,word,y,size,color,cap=.8):
    scale=frame.width/720
    px=round(size*scale)
    font=face(px)
    if font.getlength(word)>frame.width*cap:
        px=int(px*frame.width*cap/font.getlength(word))
        font=face(max(8,px))
    x=frame.width*.486
    y=frame.height*y
    draw=ImageDraw.Draw(frame)
    for offset,ink,line in [(5,'#080d13',5),(0,color,4)]:
        draw.text((x,y+scale*offset),word,anchor='mm',font=font,fill=ink,
                  stroke_width=max(1,round(line*scale)),stroke_fill='#10141b')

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
            construct(s,self.d,t,j,p)
        frame=Image.frombytes('RGBA',(s.w,s.h),s.render(t),'raw','RGBA',0,-1)
        if overlay:
            k=min(len(words)-1,max(0,bisect.bisect_right(starts,t+.025)-1))
            word=words[k].strip('.,;:!')
            if t-starts[k]<max(.72,min(starts[k+1]-starts[k],.93)):
                zoom=1+.055*sin(pi*sat((t-starts[k])/.126))
                type_line(frame,word,.731,56*zoom,'#fffcf3')
            if j==13 and .05<p<.95:
                type_line(frame,'CONGRATULATIONS!',.166,43,'#ffc341',.82)
                type_line(frame,self.d['theme'].split(' (')[0].upper(),.214,44,'#fff6dc',.81)
            elif s.label:type_line(frame,s.label,.204,45,'#ffc341',.78)
        return frame
if __name__=='__main__':
    m=Movie(json.load(open('episode.json')),json.load(open('clock.json')),1080)
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        sys.stdout.buffer.write(m.frame(i/24).tobytes())
