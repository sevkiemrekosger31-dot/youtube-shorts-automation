from eng2 import *; import eng2, cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c; P['inner']=hx('#3a1a14')
    cam=Cam((-640,0,99),-43,3,500,1700,1345,480); hor=horizon(cam); ocean(x,cam,front=0)
    # warm glow behind the tower
    c.save(); c.rectangle(0,0,W,hor+2); c.clip(); g=C.RadialGradient(1470,430,30,1470,430,900); g.add_color_stop_rgba(0,*hx('#ffe2a8'),.95); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.65); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.paint(); c.restore(); hills(x,cam)
    bridge(x,cam,cut=True,traffic=1)
    g=C.LinearGradient(0,0,1300,0); g.add_color_stop_rgba(0,*hx('#07111b'),.94); g.add_color_stop_rgba(.70,*hx('#07111b'),.74); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('GOLDEN GATE',62,300,1090,'#ffffff'); big('HOW WAS IT',62,600,960,'steel',300)
    w=x.tw('BUILT?',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('BUILT?'); x.col('#ffffff'); c.fill()
    # depth badge at the foundation
    a=cam.p1(-640+25.9,YC,-30.5); x.line(a[0]+12,a[1],a[0]+66,a[1],'#ffffff',8); x.font(84,'an'); t='100 FT DOWN'; c.move_to(a[0]+82,a[1]+36); c.text_path(t); x.col('ink'); c.set_line_width(18); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
