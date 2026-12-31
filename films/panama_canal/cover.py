from eng2 import *; import eng2, cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c
    cam=Cam((0,40,44),9,8.5,395,1700,1340,500); hor=horizon(cam); backdrop(x,cam)
    # warm glow behind the hills
    c.save(); c.rectangle(0,0,W,hor+6); c.clip(); g=C.RadialGradient(1420,hor-10,30,1420,hor-10,900); g.add_color_stop_rgba(0,*hx('#ffe2a8'),1.); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.70); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.paint(); c.restore()
    P['clay']=hx('#b0522c'); culebra(x,cam,0,274,BOT,.8,LV,ships=((-2,150,dict(d=-1)),),back=False)
    g=C.LinearGradient(0,0,1080,0); g.add_color_stop_rgba(0,*hx('#07111b'),.94); g.add_color_stop_rgba(.60,*hx('#07111b'),.74); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('PANAMA CANAL',62,270,850,'#ffffff'); big('HOW WAS IT',62,580,800,'steel',300)
    w=x.tw('BUILT?',270,'an'); x.rect(44,680,w+60,312,'cut',r=14); x.font(270,'an'); c.move_to(74,956); c.text_path('BUILT?'); x.col('#ffffff'); c.fill()
    # height above the sea
    l3(x,cam,(-64,0,0),(230,0,0),'#ffffff',7,1,[26,18]); A,B=cam.p1(96,0,0),cam.p1(96,0,LV); x.arrow(A[0],A[1],B[0],B[1]+6,'#ffffff',12); x.arrow(B[0],B[1]+6,A[0],A[1],'#ffffff',12)
    t='85 FT UP'; x.font(150,'an'); c.move_to(1090,1012); c.text_path(t); x.col('ink'); c.set_line_width(22); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
