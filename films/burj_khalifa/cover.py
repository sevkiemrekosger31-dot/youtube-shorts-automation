from eng import *; import eng, cv2
def draw(path,ver):
    s=surf(); x=Cx(s); c=x.c
    P['inner']=hx('#4a1d14'); cam=Cam((0,0,250),-24,-24,420,690,1420,640)
    world(x,cam,'dusk',front=0,city=True)
    # sicak isik halesi
    g=C.RadialGradient(1440,520,40,1440,520,950); g.add_color_stop_rgba(0,*hx('#ffe2a8'),1.); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.75); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.rectangle(0,0,W,horizon(cam)+4); c.fill()
    tower(x,cam,cut=0)
    found(x,cam,1.)
    g=C.LinearGradient(0,0,1250,0); g.add_color_stop_rgba(0,*hx('#07111b'),.93); g.add_color_stop_rgba(.72,*hx('#07111b'),.72); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    x.rect(0,0,0,0)
    big('BURJ KHALIFA',62,300,1080,'#ffffff')
    z=big('NASIL',62,628,700,'steel',330)
    # vurgu kutusu
    w=x.tw('YAPILDI?',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('YAPILDI?'); x.col('#ffffff'); c.fill()
    x.rect(0,0,W,H,None,stroke='cut',lw=0.01)
    # yukseklik rozeti
    b=cam.p1(0,0,828); x.line(b[0]+14,b[1]+6,b[0]+92,b[1]+6,'#ffffff',7); x.c.move_to(b[0]+108,b[1]+62); x.font(128,'an'); c.text_path('828 M'); x.col('ink'); c.set_line_width(16); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93]); return im
im=draw('out/kapak.jpg',1); cv2.imwrite('frames/k_small.png',cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA))
