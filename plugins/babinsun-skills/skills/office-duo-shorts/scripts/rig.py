"""Walking, talking 2D characters. Joints are placed in 3D and projected with the same
camera as the office, so planted feet stay on the floor."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
A=Path(__file__).resolve().parent.parent/'assets'
W,H=1080,1920; FPS=24; LOOP=56; SPEED=1.68/(LOOP/FPS); STEP=SPEED*14/FPS
INK=(12,12,14,255); WHITE=(250,250,250,255); SS=2
EYE=np.array([0,-1.35,2.12]); F=34/36*H
_f=np.array([0,3.0,.93])-EYE; _f/=np.linalg.norm(_f)
_r=np.cross(_f,[0,0,1]); _r/=np.linalg.norm(_r); _u=np.cross(_r,_f)
def project(p):
    c=np.array(p)-EYE; d=c@_f
    return np.array([W/2+F*(c@_r)/d, H/2-F*(c@_u)/d]), F/d      # pixel, pixels per metre
CH={'sharma':dict(x=-.43,h=1.52,head=.36,neck=.66,shoulder=.60,hip=.36,thick=.062,anchor=(385,800),mouth=(310,480),phase=0),
    'chhotu':dict(x=.45,h=1.82,head=.32,neck=.66,shoulder=.61,hip=.41,thick=.052,anchor=(450,855),mouth=(510,640),phase=14)}
Y=2.02
for n,c in CH.items(): c['img']=Image.open(A/f'head_{n}.png').convert('RGBA')

def head_sprite(c,mouth):
    if mouth<.12: return c['img']                  # closed: the drawing's own smirk
    im=c['img'].copy(); d=ImageDraw.Draw(im); x,y=c['mouth']
    d.ellipse((x-200,y-62,x+200,y+62),fill=WHITE)
    rx,ry=105-25*mouth,14+52*mouth
    d.ellipse((x-rx,y+8-ry,x+rx,y+8+ry),fill=INK)
    if mouth>.6: d.chord((x-rx*.6,y+8,x+rx*.6,y+8+ry*.92),0,180,fill=(150,150,150,255))
    return im

def foot(n,side):
    """depth offset and lift of one foot at video frame n"""
    p=((n+side*14)%28)/28
    if p<.5: return -STEP/2+STEP*(p/.5), 0.0       # planted: moves back at walking speed
    q=(p-.5)/.5; s=q*q*(3-2*q)
    return STEP/2-STEP*s, .09*math.sin(math.pi*q)

def draw(name,n,mouth=0.0,gesture=0.0,zoom=(1.0,0.0,0.0)):
    """returns (RGBA image, top-left position, shadow points). zoom = (z, x0, y0)"""
    c=CH[name]; h=c['h']; z,x0,y0=zoom
    bob=.022*abs(math.sin(math.pi*(n+c['phase'])/14)); sway=.018*math.sin(2*math.pi*(n+c['phase'])/28)
    X=c['x']+sway
    def P(dx,depth,hz):
        p,s=project((X+dx,Y+depth,hz)); return (p-[x0,y0])*z, s*z
    hip_z=h*c['hip']+bob; sh_z=h*c['shoulder']+bob; neck_z=h*c['neck']+bob; t=c['thick']
    ops=[]; shadows=[]
    def limb(pts,w,edge=True):
        q=[P(*p) for p in pts]; px=[a for a,_ in q]; wd=w*q[0][1]
        if edge: ops.append(('line',px,wd+.022*q[0][1],WHITE))
        ops.append(('line',px,wd,INK))
    def disc(p,rx,rz,fill,edge=None):
        q,s=P(*p); ops.append(('disc',q,rx*s,rz*s,fill,edge,.008*s))
    def poly(pts,fill): ops.append(('poly',[P(*p)[0] for p in pts],fill))
    for side,sgn in ((0,-1),(1,1)):
        d,lift=foot(n+c['phase'],side)
        ankle=(sgn*.11,d,.05+lift); knee=(sgn*(.095+lift*.35),d*.45-lift*.5,(hip_z+ankle[2])/2+lift*.55)
        limb([(sgn*.075,0,hip_z),knee,ankle],t*1.15)
        disc((sgn*.13,d,.035+lift),.085,.036,INK)
        shadows.append((P(sgn*.13,d,0),lift))
    sw=.14 if name=='sharma' else .155
    poly([(-sw,0,sh_z+.02),(sw,0,sh_z+.02),(sw*.82,0,(sh_z+hip_z)/2),(sw*.9,0,hip_z),(-sw*.9,0,hip_z),(-sw*.82,0,(sh_z+hip_z)/2)],INK)
    limb([(0,0,sh_z),(0,0,neck_z+.02)],.035,False)
    poly([(-.085,-.01,sh_z+.03),(0,-.01,sh_z-.045),(-.11,-.01,sh_z-.03)],WHITE)
    poly([(.085,-.01,sh_z+.03),(0,-.01,sh_z-.045),(.11,-.01,sh_z-.03)],WHITE)
    if name=='sharma':
        poly([(-.022,-.01,sh_z-.03),(.022,-.01,sh_z-.03),(.05,-.01,hip_z+.11),(0,-.01,hip_z+.05),(-.05,-.01,hip_z+.11)],WHITE)
    else:
        limb([(-.07,-.01,sh_z-.02),(-.02,-.01,sh_z-.2)],.012,False); ops[-1]=ops[-1][:3]+(WHITE,)
        limb([(.07,-.01,sh_z-.02),(.02,-.01,sh_z-.2)],.012,False); ops[-1]=ops[-1][:3]+(WHITE,)
        poly([(-.055,-.02,sh_z-.2),(.055,-.02,sh_z-.2),(.055,-.02,sh_z-.33),(-.055,-.02,sh_z-.33)],WHITE)
        poly([(-.028,-.02,sh_z-.225),(.028,-.02,sh_z-.225),(.028,-.02,sh_z-.265),(-.028,-.02,sh_z-.265)],INK)
    limb([(-sw*.9,-.02,hip_z),(sw*.9,-.02,hip_z)],.016,False); ops[-1]=ops[-1][:3]+(WHITE,)
    swing=math.sin(2*math.pi*(n+c['phase'])/28)
    L=h*.19
    for sgn in (-1,1):
        s=(sgn*sw*.95,0,sh_z-.015)
        if name=='sharma' and sgn==1:          # this arm holds the chai, so it stays up
            el=(sw+.12,-.04,sh_z-L*.75); ha=(sw+.19,-.12,sh_z-L*.3+.008*swing)
        else:
            el=(sgn*(sw+.07),sgn*.06*swing,sh_z-L*.85)
            ha=(sgn*(sw+.085),sgn*.17*swing,sh_z-L*1.7+.04*abs(swing))
            if sgn==-1 and gesture>0:          # hand comes up while explaining
                e2=(-sw-.13,-.05,sh_z-L*.7); h2=(-sw-.19,-.14,sh_z-L*.25+.025*math.sin(n*.45))
                el=tuple(a+(b-a)*gesture for a,b in zip(el,e2)); ha=tuple(a+(b-a)*gesture for a,b in zip(ha,h2))
        limb([s,el,ha],t*.9)
        disc(ha,.042,.042,INK,WHITE)
        if name=='sharma' and sgn==1:
            x,d,zz=ha
            poly([(x-.02,d-.02,zz+.14),(x+.11,d-.02,zz+.14),(x+.095,d-.02,zz-.01),(x-.005,d-.02,zz-.01)],INK)
            poly([(x-.005,d-.03,zz+.127),(x+.095,d-.03,zz+.127),(x+.082,d-.03,zz+.004),(x+.008,d-.03,zz+.004)],WHITE)
    # head
    neck,s=P(0,0,neck_z-.015)
    head=head_sprite(c,mouth); k=h*c['head']*s/c['img'].height
    hw,hh=max(1,int(head.width*k*SS)),max(1,int(head.height*k*SS))
    tilt=1.4*swing+2.2*mouth*math.sin(n*.3)
    small=head.resize((hw,hh),Image.LANCZOS)
    ax,ay=c['anchor'][0]*k*SS,c['anchor'][1]*k*SS
    rot=small.rotate(tilt,resample=Image.BICUBIC,center=(ax,ay))
    hpos=(neck[0]-ax/SS,neck[1]-ay/SS)
    # bounding box, then draw supersampled
    pts=[np.array(hpos),np.array(hpos)+[hw/SS,hh/SS]]
    for o in ops:
        if o[0]=='disc': pts+= [o[1]-[o[2],o[3]],o[1]+[o[2],o[3]]]
        else: pts+=list(o[1])
    pts=np.array(pts); lo=np.floor(pts.min(0)-30*z); hi=np.ceil(pts.max(0)+30*z)
    lo=np.maximum(lo,[-200,-200]); hi=np.minimum(hi,[W+200,H+200]); size=(int(hi[0]-lo[0]),int(hi[1]-lo[1]))
    im=Image.new('RGBA',(size[0]*SS,size[1]*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    T=lambda p:tuple((np.array(p)-lo)*SS)
    for o in ops:
        if o[0]=='line':
            q=[T(p) for p in o[1]]; wd=max(1,int(o[2]*SS)); d.line(q,fill=o[3],width=wd,joint='curve')
            for x,y in (q[0],q[-1]): d.ellipse((x-wd/2,y-wd/2,x+wd/2,y+wd/2),fill=o[3])
        elif o[0]=='poly': d.polygon([T(p) for p in o[1]],fill=o[2])
        else:
            x,y=T(o[1]); rx,ry=o[2]*SS,o[3]*SS
            d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=o[4],outline=o[5],width=max(1,int(o[6]*SS)))
    off=((np.array(hpos)-lo)*SS).astype(int); im.alpha_composite(rot,(max(int(off[0]),0),max(int(off[1]),0)),(max(-int(off[0]),0),max(-int(off[1]),0)))
    return im.resize(size,Image.LANCZOS),lo,shadows
