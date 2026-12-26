"""Small pieces shared by the films."""
from eng import *
def grid(x,a=.10,gap=60):
    c=x.c; x.col('glass',a); c.set_line_width(1)
    for i in range(0,W,gap): c.move_to(i+.5,0); c.line_to(i+.5,H)
    for i in range(0,H,gap): c.move_to(0,i+.5); c.line_to(W,i+.5)
    c.stroke()
def panel(x,X,Y,w,h,a=.8,k=1.): x.rect(X,Y,w,h,'#0b1722',a*k,r=10); x.rect(X,Y,w,h,None,stroke='mut',lw=1.5,sa=.35*k,r=10)
def streaks(x,t,a=1.,y0=60,y1=860,n=34,sp=900,seed=2,col='txt'):
    r=np.random.default_rng(seed)
    for i in range(n):
        y=mix(y0,y1,r.random()); L=120+260*r.random(); s=sp*(.7+.6*r.random()); X=(r.random()*2600+t*s)%2600-400
        g=C.LinearGradient(X,0,X+L,0); g.add_color_stop_rgba(0,*P[col],0); g.add_color_stop_rgba(1,*P[col],.42*a); x.c.set_source(g); x.c.set_line_width(2+1.5*r.random()); x.c.move_to(X,y)
        x.c.curve_to(X+L*.3,y+7*math.sin(t*2+i),X+L*.7,y-7*math.sin(t*2+i),X+L,y); x.c.stroke()
