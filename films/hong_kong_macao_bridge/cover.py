from eng2 import *; import eng2, cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c; P['inner']=hx('#3a1a14')
    cam=CamZ((-560,0,-30),24,15,980,1700,1270,545); cam.vz=2.6; hor=horizon(cam); ocean(x,cam,front=0)
    c.save(); c.rectangle(0,0,W,hor+2); c.clip(); g=C.RadialGradient(1480,hor-20,30,1480,hor-20,900); g.add_color_stop_rgba(0,*hx('#ffe2a8'),.95); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.65); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.paint(); c.restore(); hills(x,cam)
    link(x,cam,1.,cut=True)
    g=C.LinearGradient(0,0,1150,0); g.add_color_stop_rgba(0,*hx('#07111b'),.94); g.add_color_stop_rgba(.66,*hx('#07111b'),.70); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('THE BRIDGE',62,290,960,'#ffffff',300); big('THAT DIVES',62,600,960,'steel',300)
    w=x.tw('UNDER',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('UNDER'); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
