from eng2 import *
import cv2
def draw(path):
    s=surf(); x=Cx(s); c=x.c; cam=Cam((0,-70,112),60,13,610,1700,1310,560); scene3(x,cam,2.,cut=0.,up=ZLK)
    # the pour glows from the inside
    zs=np.linspace(0,HD,40); face=[cam.p1(0,float(ydn(0,z)),float(z)) for z in zs]+[cam.p1(0,float(yup(0,z)),float(z)) for z in zs[::-1]]; m=np.array(cam.p1(0,-56,66))
    for i,co in enumerate(('#ff7a3c','#ff9440','#ffb04a','#ffcb66','#ffe79a','#fff6cf')): k=.93-i*.155; x.poly([tuple(p) for p in m+(np.array(face)-m)*k],co,.85)
    x.poly(face,None,stroke='#ffffff',w=6)
    g=C.RadialGradient(*m,40,*m,760); g.add_color_stop_rgba(0,*hx('#ffd98a'),.42); g.add_color_stop_rgba(1,*hx('#ff7a35'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    g=C.LinearGradient(0,0,1180,0); g.add_color_stop_rgba(0,*hx('#07111b'),.94); g.add_color_stop_rgba(.62,*hx('#07111b'),.74); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    def big(t,X,Y,mw,col,mx=400):
        z=mx
        while x.tw(t,z,'an')>mw: z-=2
        c.move_to(X+8,Y+10); x.font(z,'an'); c.text_path(t); x.col('#000000',.55); c.fill(); c.move_to(X,Y); c.text_path(t); x.col('ink',1); c.set_line_width(z*.07); c.stroke_preserve(); x.col(col); c.fill(); return z
    big('HOOVER DAM',62,300,1000,'#ffffff'); big('HOW WAS IT',62,600,900,'steel',300)
    w=x.tw('BUILT?',300,'an'); x.rect(44,676,w+60,334,'cut',r=14); x.font(300,'an'); c.move_to(74,972); c.text_path('BUILT?'); x.col('#ffffff'); c.fill()
    A,B=cam.p1(0,float(yup(0,HD)),HD),None; X0=1500; x.line(A[0]+44,A[1]-6,X0-14,112,'#ffffff',7); c.move_to(X0,152); x.font(104,'an'); c.text_path('726 FT'); x.col('ink'); c.set_line_width(16); c.stroke_preserve(); x.col('#ffffff'); c.fill()
    s.flush(); im=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]; cv2.imwrite(path,im,[cv2.IMWRITE_JPEG_QUALITY,93])
draw('cover.jpg')
