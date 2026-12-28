from eng2 import *; import eng2, cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c; U=-640.
    cam=CamZ((U,0,-20),-76,8.5,121,1700,1390,500); hor=horizon(cam); ocean(x,cam,waves=False)
    # warm glow behind the island
    c.save(); c.rectangle(0,0,W,hor+2); c.clip(); g=C.RadialGradient(1500,hor-20,30,1500,hor-20,900); g.add_color_stop_rgba(0,*hx('#ffe2a8'),1.); g.add_color_stop_rgba(.35,*hx('#ff9a4a'),.70); g.add_color_stop_rgba(1,*hx('#ff9a5a'),0); c.set_source(g); c.paint(); c.restore(); hills(x,cam)
    link(x,cam,1.,traffic=0); crosscut(x,cam,U,z=-44.5)
    g=C.LinearGradient(0,0,1000,0); g.add_color_stop_rgba(0,*hx('#07111b'),.94); g.add_color_stop_rgba(.66,*hx('#07111b'),.74); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('UNDER THE SEA',62,290,850,'#ffffff'); big('HOW WAS IT',62,600,790,'steel',300)
    w=x.tw('BUILT?',270,'an'); x.rect(44,690,w+60,312,'cut',r=14); x.font(270,'an'); c.move_to(74,966); c.text_path('BUILT?'); x.col('#ffffff'); c.fill()
    # depth badge under the tunnel
    t='150 FT DOWN'; x.font(140,'an'); c.move_to(1085,1010); c.text_path(t); x.col('ink'); c.set_line_width(22); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
