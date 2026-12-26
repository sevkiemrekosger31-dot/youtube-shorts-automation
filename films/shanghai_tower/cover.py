from eng2 import *
def draw(path):
    s=surf(); x=Cx(s); c=x.c; P['inner']=hx('#4a1d14')
    cam=Cam((0,0,425),-30,-8,520,1290,1460,580); world(x,cam,'dusk',front=1,city=True)
    g=C.RadialGradient(1500,520,40,1500,520,950); g.add_color_stop_rgba(0,*hx('#ffe2a8'),1.); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.75); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    tower(x,cam,cut=(0,383),hl=1.)
    g=C.LinearGradient(0,0,1250,0); g.add_color_stop_rgba(0,*hx('#07111b'),.93); g.add_color_stop_rgba(.72,*hx('#07111b'),.72); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('SHANGHAI TOWER',62,300,1060,'#ffffff'); big('WHY IS IT',62,600,900,'steel',300)
    w=x.tw('TWISTED?',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('TWISTED?'); x.col('#ffffff'); c.fill()
    b=cam.p1(8,0,HT); x.line(b[0]+26,b[1]+20,b[0]+64,b[1]+20,'#ffffff',7); c.move_to(b[0]+76,b[1]+62); x.font(104,'an'); c.text_path('2,073 FT'); x.col('ink'); c.set_line_width(16); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
