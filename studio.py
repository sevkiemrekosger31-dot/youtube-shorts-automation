"""Headless, instanced 3-D stage. Y up, right-handed, all lengths in scene units."""
import os
os.environ.setdefault('LP_NUM_THREADS','1')
import moderngl as gl
import numpy as np
from math import pi, sin, cos, radians, sqrt, tan, atan2
from functools import lru_cache
from collections import defaultdict

I = (1,0,0,0,1,0,0,0,1)
def rx(a):
    c,s=cos(a),sin(a)
    return (1,0,0,0,c,-s,0,s,c)
def ry(a):
    c,s=cos(a),sin(a)
    return (c,0,s,0,1,0,-s,0,c)
def rz(a):
    c,s=cos(a),sin(a)
    return (c,-s,0,s,c,0,0,0,1)
def mul(a,b):
    return tuple(a[i]*b[j]+a[i+1]*b[j+3]+a[i+2]*b[j+6] for i in (0,3,6) for j in range(3))
def norm(a):
    return a/np.linalg.norm(a)
def look(eye,target):
    z=norm(np.subtract(eye,target))
    x=norm(np.cross((0,1,0),z))
    m=np.eye(4)
    m[:3,:3]=[x,np.cross(z,x),z]
    m[:3,3]=-m[:3,:3]@eye
    return m
def sat(v): return min(1.,max(0.,v))
def ease(v):
    v=sat(v)
    return v*v*(3-2*v)
def lerp(a,b,u):return a+(b-a)*u
def blend(a,b,u):return tuple(lerp(x,y,u) for x,y in zip(a,b))

@lru_cache(None)
def color(c):
    return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))

def mesh(key):
    out=[]
    def tri(a,b,c,n=None):
        if n is None:n=norm(np.cross(np.subtract(b,a),np.subtract(c,a)))
        for p in (a,b,c):out.append((*p,*n))
    def quad(a,b,c,d,n=None):
        tri(a,b,c,n);tri(a,c,d,n)
    if key=='rushing':
        for u in range(44):
            for v in range(34):
                def pt(x,z):
                    z/=34;x=x/44-.5
                    return (x*(.43+z*.57),0,z-.5)
                quad(pt(u,v),pt(u,v+1),pt(u+1,v+1),pt(u+1,v),(0,1,0))
    elif key=='box':
        for i in range(3):
            for k in [-.5,.5]:
                q=[(k,a,b) for a,b in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]
                quad(*[p[i:]+p[:i] for p in q],np.roll((2*k,0,0),-i))
    elif key=='voussoir':
        # The inner edge of the arch is 3/4 the length of the outer edge.
        for z in (-.5,.5):
            quad((-.375,-.5,z),(.375,-.5,z),(.5,.5,z),(-.5,.5,z),(0,0,2*z))
        for y,w in ((-.5,.375),(.5,.5)):
            quad((-w,y,-.5),(-w,y,.5),(w,y,.5),(w,y,-.5),(0,2*y,0))
        for sign in (-1,1):
            a,b=.375*sign,.5*sign
            quad((a,-.5,-.5),(a,-.5,.5),(b,.5,.5),(b,.5,-.5),norm(np.array([sign,-.125,0])))
    elif key=='hull':
        # Length stations, bottom and deck beams, raked bow.
        stations=[(-.5,.001,.001),(-.466,.09,.23),(-.39,.29,.42),(-.26,.43,.5),(.32,.43,.5),(.45,.32,.47),(.5,.24,.38)]
        for s in [-1,1]:
            for (z,a,b),(w,c,d) in zip(stations,stations[1:]):
                quad((s*a,-.5,z),(s*b,.5,z),(s*d,.5,w),(s*c,-.5,w),(s,.0,(-1 if z<0 else 1)*abs(d-b)/(w-z)))
                quad((0,.5,z),(s*b,.5,z),(s*d,.5,w),(0,.5,w),(0,1,0))
        quad((-.24,-.5,.5),(.24,-.5,.5),(.38,.5,.5),(-.38,.5,.5),(0,0,1))
    elif key.startswith('cyl') or key in ('taper','cone','hip'):
        N=int(key[3:]) if key.startswith('cyl') else (4 if key in ('taper','hip') else 16)
        r={'taper':.41,'cone':.001,'hip':.001}.get(key,.5)
        for i in range(N):
            a,b=[2*pi*j/N+(pi/4 if N==4 else 0) for j in (i,i+1)]
            k=sqrt(2) if N==4 else 1
            def v(t,y,rad):return (k*rad*cos(t),y,k*rad*sin(t))
            A,B,C,D=v(a,-.5,.5),v(a,.5,r),v(b,.5,r),v(b,-.5,.5)
            tri(A,D,(0,-.5,0),(0,-1,0));tri(B,C,(0,.5,0),(0,1,0))
            if N>8:
                for p,t in ((A,a),(B,a),(C,b),(A,a),(C,b),(D,b)):out.append((*p,cos(t),.5-r,sin(t)))
            else:quad(A,B,C,D)
    else:
        N=10 if key=='rock' else 24
        for j in range(N//2):
            for i in range(N):
                def p(u,v):
                    a=u*2*pi/N;b=v*2*pi/N-1.570796
                    return (.5*cos(b)*cos(a),.5*sin(b),.5*cos(b)*sin(a))
                A,B,C,D=p(i,j),p(i,j+1),p(i+1,j+1),p(i+1,j)
                if key=='rock':quad(A,B,C,D)
                else:
                    for v in (A,B,C,A,C,D):out.append((*v,*v))
    return np.array(out,'f4')

VERT="""#version 330
in vec3 vert,normal;
in vec4 m1,m2,m3,albedo;
uniform mat4 vp,sunvp;
uniform float t;
out vec3 pos,n,local,lightCoord;
flat out vec4 pigment;
void main(){
    vec4 p=vec4(vert,1);
    pos=vec3(dot(m1,p),dot(m2,p),dot(m3,p));
    if(albedo.w==7.){
        float w=vert.z+.5;
        pos.y+=.104*sin(pos.x*5.+w*17.+t*12.)+.15*sin(25.*w-11.*t+pos.x)
             -.68*w-1.84*pow(w,10.)+.12*sin(pos.x*9.+t*6.);
    }
    gl_Position=vp*vec4(pos,1);
    mat3 m=transpose(mat3(m1.xyz,m2.xyz,m3.xyz));
    n=m*(normal/vec3(dot(m[0],m[0]),dot(m[1],m[1]),dot(m[2],m[2])));
    local=vert;
    lightCoord=(sunvp*vec4(pos,1)).xyz*.5+.5;
    pigment=albedo;
}"""
FRAG="""#version 330
in vec3 pos,n,local,lightCoord;
flat in vec4 pigment;
uniform vec3 eye,sun;
uniform float t,fog;
uniform sampler2DShadow shadowmap;
uniform sampler2D grain;
out vec4 col;
float tex(vec2 p){return texture(grain,p).r;}
void main(){
    vec3 N=normalize(n),v=normalize(eye-pos), c=pigment.rgb;
    float m=pigment.w;
    vec2 uv=pos.xz+pos.y*vec2(.41,.83);
    float shine=.045, gloss=30.;
    vec3 haze=vec3(.81,.895,.93);
    vec3 h=normalize(v+sun);
    float lum=0.;
    if(m==2. || m==7.){
        float a=tex(uv*vec2(.054,.18)+vec2(-.013,.043)*t);
        float b=tex(uv*vec2(.151,.24)+vec2(.022,-.017)*t);
        float ripple=a+b-1.;
        N=normalize(N+vec3((a-.5)*.56,0.,(b-.5)*.5));
        float fres=pow(clamp(1.-dot(N,v),0.,1.),3.);
        c=mix(c+vec3(.03,.22,.20)*ripple,vec3(.78,.95,.98),.09+fres*.7);
        lum=.08+.7*smoothstep(.985,1.,dot(h,N));
        if(m==7.){
            float foam=tex(pos.xz*vec2(.42,.13)-vec2(0.,t*.52))+.18*b;
            c=mix(c,vec3(.82,.93,.98),smoothstep(.53,.86,foam+.14*local.z));
            lum+=.08;
        }
        shine=.46;gloss=120.;
    }else if(m==1.){
        float coarse=tex(uv*.034);
        float fine=tex(uv*.39);
        c*=.83+.18*coarse+.14*fine+.06*tex(uv*2.35);
        c*=.88+.12*smoothstep(-.46,-.25,local.y);
    }else if(m==3. || m==4.){
        vec3 R=reflect(-v,N);
        float r=R.y+.055*tex(uv*.08);
        c=c*(.66+.58*smoothstep(-.14,.2,r))+.14*vec3(.75,.89,1.)*smoothstep(.46,.5,r);
        if(m==4.)c+=vec3(.25,.47,.57)*pow(1.-max(0.,dot(N,v)),2.);
        shine=.53;gloss=68.;
    }else if(m==5.){col=vec4(c,1.);return;}
    else if(m==6.){c*=.66+.46*tex(uv*.07)+.17*tex(uv*.58);}
    float diff=max(0.,dot(N,sun));
    float sh=1.;
    if(all(lessThan(abs(lightCoord.xy-.5),vec2(.499))) && diff>0.){
        vec3 a=lightCoord-vec3(0.,0.,.00026+.00046*(1.-diff));
        sh=texture(shadowmap,a);
    }
    vec3 amb=mix(vec3(.34,.35,.42),vec3(.67,.765,.86),N.y*.5+.5);
    float edge=pow(1.-clamp(dot(v,N),0.,1.),3.);
    vec3 rgb=c*(amb+diff*sh*vec3(.6,.487,.35))
              +sh*shine*pow(max(dot(N,h),0.),gloss)*vec3(1.,.92,.76)
              +edge*.047+lum*vec3(.84,.94,1.);
    float d=length(eye-pos)*fog;
    rgb=mix(rgb,haze,1.-exp(-.000016*d*d));
    col=vec4(rgb,1.);
}"""
QUAD="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}
"""
POST="""#version 330
uniform sampler2D frame,depth,grain;
uniform vec3 rightDir,upDir,front,sky;
uniform float focal;
in vec2 uv;
out vec4 col;
float z(vec2 p){return .09/(1.000225-texture(depth,p).x);}
void main(){
 vec2 p=uv-.5;
 vec3 c=texture(frame,uv).rgb;
 float d=z(uv);
 if(d>396.){
    vec3 dir=normalize(front+(rightDir*p.x*.5625+upDir*p.y)*focal);
    vec2 q=dir.xz/max(.06,dir.y+.1);
    float cloud=texture(grain,q*.112).r+.36*texture(grain,q*.32).r;
    c=mix(vec3(1.,.928,.78),sky,smoothstep(-.08,.48,dir.y));
    c+=vec3(.29,.25,.2)*smoothstep(.67,1.02,cloud)*smoothstep(.02,.24,dir.y);
 }else{
    float occ=0.;
    for(int i=0;i<5;i++){
        float a=1.257*float(i);
        vec2 off=vec2(cos(a)*1.778,sin(a))*.007;
        float da=(d-z(uv+off))/d,db=(d-z(uv-off))/d;
        occ+=clamp((da+db)*51.,0.,1.)*clamp(1.-max(abs(da),abs(db))*4.,0.,1.);
    }
    c*=1.-.054*occ;
 }
 vec2 texel=1./vec2(textureSize(frame,0));
 if(d<396.){
    vec3 l=texture(frame,uv-vec2(texel.x,0.)).rgb;
    vec3 r=texture(frame,uv+vec2(texel.x,0.)).rgb;
    vec3 u=texture(frame,uv+vec2(0.,texel.y)).rgb;
    vec3 b=texture(frame,uv-vec2(0.,texel.y)).rgb;
    vec3 alt=(u+b+l+r)*.25;
    c=mix(c,alt,min(.36,length(alt-c)*.94));
 }
 c=(c-.42)*1.065+.426;
 c*=1.-.29*dot(p,p);
 c+=.018*(texture(grain,uv*vec2(4.,7.)).r-.5);
 col=vec4(c,1.);
}"""

class Stage:
    def __init__(self,w=720,h=1280):
        self.w,self.h=w,h
        ctx=self.ctx=gl.create_standalone_context(backend='egl')
        self.shader=ctx.program(vertex_shader=VERT,fragment_shader=FRAG)
        self.depth=ctx.program(vertex_shader=VERT,fragment_shader='#version 330\nvoid main(){}')
        self.post=ctx.program(vertex_shader=QUAD,fragment_shader=POST)
        self.screen=ctx.vertex_array(self.post,[])
        self.shadow=ctx.depth_texture((1536,1536))
        self.shadow.repeat_x=self.shadow.repeat_y=False
        self.shadows=ctx.framebuffer(depth_attachment=self.shadow)
        self.picture=ctx.texture((w,h),4)
        self.z=ctx.depth_texture((w,h));self.z.compare_func=''
        self.z.filter=(gl.NEAREST,gl.NEAREST)
        self.raw=ctx.framebuffer([self.picture],self.z)
        self.final=ctx.simple_framebuffer((w,h),components=4)
        from scipy.ndimage import gaussian_filter
        rng=np.random.default_rng(52)
        noise=rng.normal(size=(512,512))
        surface=0
        for scale,weight in ((1,.12),(3,.18),(8,.27),(15,.25),(31,.18)):
            band=gaussian_filter(noise,scale,mode='wrap')
            surface+=band*weight/band.std()
        self.noise=ctx.texture((512,512),1,np.clip(126+surface*85,0,255).astype('u1').tobytes())
        self.noise.build_mipmaps()
        self.shader['shadowmap']=0;self.shader['grain']=1
        self.post['frame']=2;self.post['depth']=3;self.post['grain']=1
        self.vaos={}
        self.reset()
    def reset(self):
        self.objects=defaultdict(list)
        self.sky=(.135,.565,.85);self.fog=1
        self.sun=(-.58,.84,.42)
        self.lightcenter=(0,2,0);self.extent=23
        self.label=None
    def shape(self,kind,p,s,c,m=0,r=I):
        x,y,z=p;a,b,d=s
        if min(a,b,d)<.0001:return
        self.objects[kind].append((r[0]*a,r[1]*b,r[2]*d,x,r[3]*a,r[4]*b,r[5]*d,y,
                                   r[6]*a,r[7]*b,r[8]*d,z,*color(c),m))
    def box(self,p,s,c,m=0,r=I): self.shape('box',p,s,c,m,r)
    def cyl(self,p,r,h,c,m=3,rot=I,N=16): self.shape('cyl'+str(N),p,(2*r,h,2*r),c,m,rot)
    def rod(self,a,b,r,c,m=3,N=8):
        x,y,z=np.subtract(b,a)
        length=sqrt(x*x+y*y+z*z)
        self.cyl(blend(a,b,.5),r,length,c,m,mul(ry(atan2(x,z)),rx(atan2(sqrt(x*x+z*z),y))),N)
    def camera(self,eye,target,degrees=48):
        self.eye=eye;self.target=target;self.degrees=degrees
    def render(self,t):
        near,far=.09,400
        v=look(self.eye,self.target)
        f=1/tan(radians(self.degrees)*.5)
        vp=np.array([[f*self.h/self.w,0,0,0],[0,f,0,0],[0,0,(far+near)/(near-far),2*far*near/(near-far)],[0,0,-1,0]])@v
        sun=norm(np.array(self.sun))
        sv=np.diag([1/self.extent,1/self.extent,-1/90,1])@look(self.lightcenter+sun*35,self.lightcenter)
        ctx=self.ctx
        batches=[]
        for kind,rows in self.objects.items():
            if kind not in self.vaos:
                b=ctx.buffer(mesh(kind).tobytes())
                instances=ctx.buffer(reserve=64*8192,dynamic=True)
                beauty=ctx.vertex_array(self.shader,[(b,'3f 3f','vert','normal'),(instances,'4f 4f 4f 4f /i','m1','m2','m3','albedo')])
                depth=ctx.vertex_array(self.depth,[(b,'3f 12x','vert'),(instances,'4f 4f 4f 4f /i','m1','m2','m3','albedo')])
                self.vaos[kind]=(instances,beauty,depth)
            instances,beauty,depth=self.vaos[kind]
            instances.write(np.asarray(rows,'f4').tobytes())
            batches.append((beauty,depth,len(rows)))
        ctx.enable_only(gl.DEPTH_TEST)
        self.shadows.use();self.shadows.clear()
        self.depth['t']=t
        self.depth['vp'].write(sv.T.astype('f4').tobytes())
        for _,dep,n in batches:dep.render(instances=n)
        self.raw.use();self.raw.clear();self.shadow.use(0);self.noise.use(1)
        self.shader['vp'].write(vp.T.astype('f4').tobytes())
        self.shader['sunvp'].write(sv.T.astype('f4').tobytes())
        self.shader['eye']=tuple(self.eye);self.shader['sun']=tuple(sun)
        self.shader['t']=t;self.shader['fog']=self.fog
        for beauty,_,n in batches:beauty.render(instances=n)
        self.final.use();ctx.disable(gl.DEPTH_TEST)
        self.picture.use(2);self.z.use(3)
        self.post['rightDir']=tuple(v[0,:3]);self.post['upDir']=tuple(v[1,:3])
        self.post['front']=tuple(-v[2,:3]);self.post['focal']=2/f;self.post['sky']=self.sky
        self.screen.render(vertices=3)
        return self.final.read(components=4,alignment=1)
