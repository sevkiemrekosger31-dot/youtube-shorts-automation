from eng2 import *; import cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c
    cam=Cam((60,-66,96),50,7,392,1050,1370,590); scene3(x,cam,1.3,cut=40,spill=1.)
    # warm light behind the dam, dark side for the words
    g=C.RadialGradient(1560,40,10,1560,40,560); g.add_color_stop_rgba(0,*hx('#ffc078'),.85); g.add_color_stop_rgba(.5,*hx('#ff9a5a'),.35); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    g=C.LinearGradient(0,0,1230,0); g.add_color_stop_rgba(0,*hx('#07111b'),.93); g.add_color_stop_rgba(.66,*hx('#07111b'),.70); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('THREE GORGES',62,300,1000,'#ffffff'); big('WHY DOESN\'T IT',62,590,960,'steel',300)
    w=x.tw('SLIDE?',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('SLIDE?'); x.col('#ffffff'); c.fill()
    p=cam.p1(40,-9,186); x.line(p[0]+4,p[1]-14,p[0]+4,p[1]-92,'#ffffff',8); c.move_to(p[0]-14,p[1]-112); x.font(128,'an'); c.text_path('594 FT TALL'); x.col('ink'); c.set_line_width(18); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
