#!/usr/bin/env python3
"""Build one walk-and-talk episode (needs assets/bg from walk_bg.py).
  python3 make.py ../episodes/ep01.json out.mp4 --sharma s1.mp3 s2.mp3 --chhotu c1.mp3 c2.mp3
  optional: --music track.mp3 --sfx whoosh.wav@4.5 --sfx pop.wav@12
  python3 make.py ../episodes/ep01.json check.jpg --stills 0.5,8,20"""
import argparse, json, math, subprocess, tempfile, wave, os
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import rig
from rig import W,H,FPS,LOOP
ROOT=Path(__file__).resolve().parent.parent; A=ROOT/'assets'; SR=48000
ap=argparse.ArgumentParser(); ap.add_argument('episode'); ap.add_argument('out')
ap.add_argument('--sharma',nargs='+'); ap.add_argument('--chhotu',nargs='+'); ap.add_argument('--stills')
ap.add_argument('--music',help='music file (e.g. from Envato) used instead of the built-in beat')
ap.add_argument('--sfx',action='append',default=[],metavar='FILE@SECONDS',help='extra sound effect at a time in the video; repeatable')
args=ap.parse_args(); ep=json.load(open(args.episode))
font=lambda s:ImageFont.truetype(str(A/'Poppins-Bold.ttf'),s)
files=sorted((A/'bg').glob('f_*.jpg'))
if not files or (not args.stills and len(files)<LOOP):
    raise SystemExit(f'Office frames missing ({len(files)}/{LOOP}). Run: python3 scripts/walk_bg.py')
BG={int(f.stem[2:]):cv2.resize(cv2.imread(str(f)),(W,H),interpolation=cv2.INTER_CUBIC) for f in files}

# timeline: total length is a whole number of walk loops, so the video repeats with no jump
GAP=.1; spoken=sum(l['end']-l['start'] for l in ep['lines']); n_l=len(ep['lines'])
N=math.ceil((spoken+GAP*n_l+.3)*FPS/LOOP)*LOOP; TOTAL=N/FPS
gap=(TOTAL-spoken-.3)/n_l
lines=[]; t=0.0
for l in ep['lines']:
    l=dict(l); l['t0']=t; l['dur']=l['end']-l['start']; t+=l['dur']+gap; lines.append(l)

def prem(img):
    a=np.array(img).astype(np.uint16); a[...,:3]=a[...,:3]*a[...,3:]//255
    return a[...,[2,1,0,3]].astype(np.uint8)
def paste(frame,p,x,y):
    h,w=p.shape[:2]; x,y=int(round(x)),int(round(y))
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    s=p[y0-y:y1-y,x0-x:x1-x]; roi=frame[y0:y1,x0:x1]
    frame[y0:y1,x0:x1]=cv2.add(cv2.multiply(roi,cv2.merge([255-s[...,3]]*3),scale=1/255),s[...,:3])
def centred(frame,p,cx,cy,s=1.0):
    if abs(s-1)>.002: p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR)
    paste(frame,p,cx-p.shape[1]/2,cy-p.shape[0]/2)
def text_img(text,size,fill,box=None,stroke=0,maxw=980):
    while True:
        f=font(size); d=ImageDraw.Draw(Image.new('RGBA',(1,1)))
        bb=d.multiline_textbbox((0,0),text,font=f,stroke_width=stroke,align='center',spacing=4)
        if bb[2]-bb[0]<=maxw or size<30: break
        size-=4
    pad=34 if box else 12
    im=Image.new('RGBA',(int(bb[2]-bb[0]+pad*2)+1,int(bb[3]-bb[1]+pad*2)+1),(0,0,0,0)); d=ImageDraw.Draw(im)
    if box: d.rounded_rectangle([0,0,im.width-1,im.height-1],34,fill=box)
    d.multiline_text((pad-bb[0],pad-bb[1]),text,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),align='center',spacing=4)
    return prem(im)
CAPS={(l['who'],c):(text_img(c,74,(255,255,255),stroke=11) if l['who']=='sharma' else text_img(c,66,(255,255,255),box=(14,14,16,240)))
      for l in lines for c,_ in l['captions']}
HOOK=text_img(ep['hook'],104,(14,14,16),box=(255,255,255,255))
END=text_img(ep['end_card'],48,(255,255,255),box=(14,14,16,235))
PANELS={}
def panel(spec,shown):
    """black and white feature card with an honest placeholder for the real screen recording"""
    key=(spec['title'],shown)
    if key in PANELS: return PANELS[key]
    im=Image.new('RGBA',(980,1010),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,979,1009],44,fill=(18,18,18,255),outline=(255,255,255,255),width=8)
    for i in range(3): d.ellipse([40+i*46,34,70+i*46,64],fill=(120+i*50,)*3)
    fs=50
    while d.textlength(spec['title'],font=font(fs))>900: fs-=2
    d.text((490,128),spec['title'],font=font(fs),fill=(255,255,255),anchor='mm')
    d.rounded_rectangle([50,190,930,610],24,fill=(42,42,42),outline=(150,150,150),width=4)
    d.polygon([(455,310),(455,410),(540,360)],fill=(150,150,150))
    d.text((490,480),'YOUR SCREEN RECORDING',font=font(46),fill=(225,225,225),anchor='mm')
    d.text((490,540),'goes here (placeholder)',font=font(34),fill=(165,165,165),anchor='mm')
    four=len(spec['items'])==4
    for i,(label,_) in enumerate(spec['items'][:shown]):
        x,y,cw=(50+(i%2)*450,650+(i//2)*150,430) if four else (50,640+i*118,880)
        d.rounded_rectangle([x,y,x+cw,y+100],50,fill=(240,240,240))
        d.text((x+cw/2,y+50),label,font=font(46),fill=(14,14,16),anchor='mm')
    PANELS[key]=prem(im); return PANELS[key]
ease=lambda u:1-(1-min(max(u,0),1))**3
smooth=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0),1))

def mouth_at(src,l,speaking):
    """open and close per word; word times come from the captions' line"""
    if not speaking: return 0.0
    words=l.get('words')
    if words:
        for s,e in words:
            if s<=src<=e: return .35+.65*abs(math.sin((src-s)/max(e-s,.01)*math.pi*max(1,round((e-s)/.22))))
        return 0.0
    return max(0.0,math.sin(src*2*math.pi*3.6))*.9

def render(i):
    now=i/FPS; l=lines[0]
    for x in lines:
        if now>=x['t0']: l=x
    u=now-l['t0']; src=l['start']+u; speaking=u<l['dur']; who=l['who']
    zz=1.0
    if l['shot']=='close':
        zz=1.12+.04*u/max(l['dur'],1)
        head,_=rig.project((rig.CH[who]['x'],rig.Y,rig.CH[who]['h']*.72)); fx,fy=head[0],1000
    else:
        zz=1.0+.05*smooth(u/l['dur']); fx,fy=540,1050
    x0=min(max(fx-W/(2*zz),0),W-W/zz); y0=min(max(fy-H/(2*zz),0),H-H/zz)
    bg=BG.get(i%LOOP) if i%LOOP in BG else BG[min(BG)]
    frame=cv2.warpAffine(bg,np.float32([[zz,0,-x0*zz],[0,zz,-y0*zz]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    spec=l.get('panel'); on=bool(spec) and src>=spec['at']
    talk=mouth_at(src,l,speaking)
    if not on:
        for name in rig.CH:
            mine=name==who
            gest=smooth(u/.35)*smooth((l['dur']-u)/.35) if mine and l['dur']>2 else 0.0
            im,pos,shadows=rig.draw(name,i,talk if mine else 0.0,gest,(zz,x0,y0))
            ov=frame.copy()
            for (p,s),lift in shadows:
                r=1-lift*4
                cv2.ellipse(ov,(int(p[0]),int(p[1])),(max(1,int(.12*s*r)),max(1,int(.035*s*r))),0,0,360,(70,70,70),-1,cv2.LINE_AA)
            cv2.addWeighted(ov,.35,frame,.65,0,frame)
            paste(frame,prem(im),*pos)
    else:
        a=ease((src-spec['at'])/.3)
        frame=cv2.convertScaleAbs(frame,alpha=1-.45*a)
        centred(frame,panel(spec,sum(1 for _,t in spec['items'] if src>=t)),540,1090+(1-a)*260,.88+.12*a)
        c=rig.CH[who]; hd=rig.head_sprite(c,talk); k=300/hd.height
        centred(frame,prem(hd.resize((int(hd.width*k),300),Image.LANCZOS)),170 if who=='sharma' else 910,1740)
    cap=None
    for c,t in l['captions']:
        if src>=t-.02: cap=(c,t)
    if cap:
        cy=420
        if now<1.95 and not on: cy=520
        centred(frame,CAPS[(who,cap[0])],540,cy,.86+.14*ease((src-cap[1])/.14))
    if now<1.95: centred(frame,HOOK,540,290,.92+.08*ease(now/.18))
    if l is lines[-1] and u>.6: centred(frame,END,540,1650,.9+.1*ease((u-.6)/.3))
    return frame

if args.stills:
    ims=[cv2.resize(render(min(int(float(x)*FPS),N-1)),(360,640)) for x in args.stills.split(',')]
    cv2.imwrite(args.out,np.hstack(ims)); raise SystemExit(f'stills saved; episode is {TOTAL:.1f}s')

def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()
n=int(TOTAL*SR)+SR; voice=np.zeros(n,np.float32); fx=np.zeros(n,np.float32); music=np.zeros(n,np.float32)
def add(buf,sig,at,g=1.0):
    s=int(at*SR); e=min(s+len(sig),len(buf))
    if e>s: buf[s:e]+=sig[:e-s]*g
have=bool(args.sharma and args.chhotu)
if have:
    src={'sharma':[load(p) for p in args.sharma],'chhotu':[load(p) for p in args.chhotu]}
    for l in lines:
        seg=src[l['who']][l['voice']][int(l['start']*SR):int(l['end']*SR)].copy()
        if len(seg)<.8*l['dur']*SR: raise SystemExit(f"{l['who']} file {l['voice']} is shorter than the episode timings. Check the file order.")
        r=np.linspace(0,1,min(480,len(seg)//2),dtype=np.float32); seg[:len(r)]*=r; seg[-len(r):]*=r[::-1]
        add(voice,seg,l['t0'])
rng=np.random.default_rng(3)
def tone(freq,d,decay):
    x=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*freq*x)*np.exp(-x*decay)).astype(np.float32)
def kick():
    x=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*(48*x+70/28*(1-np.exp(-28*x))))*np.exp(-x*17)).astype(np.float32)
# footsteps every 14 frames, soft
step=(np.convolve(rng.standard_normal(2600),np.ones(40)/40,'same')*np.exp(-np.linspace(0,8,2600))).astype(np.float32)
for f in range(0,N,14): add(fx,step,f/FPS,.5)
beat=14/FPS      # music beat = one walking step
chords=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,196,246.9)]
for b in range(int(TOTAL/beat)):
    ch=chords[(b//4)%4]
    if b%2==0: add(music,kick(),b*beat,.7)
    add(music,tone(ch[b%3]*2,.5,8),b*beat+beat/2,.2); add(music,tone(ch[0]/2,.55,4),b*beat,.3)
for l in lines:
    for c,t in l['captions']: add(fx,tone(880,.07,55),l['t0']+t-l['start'],.1)
    for _,t in l.get('panel',{}).get('items',[]): add(fx,tone(1320,.18,22),l['t0']+t-l['start'],.2)
level=.11 if have else .2
if args.music:
    m=load(args.music)
    if not len(m): raise SystemExit('Music file has no audio.')
    m=np.tile(m,math.ceil(n/len(m)))[:int(TOTAL*SR)]
    m*=.5/max(1e-6,np.abs(m).max())
    r=np.linspace(0,1,min(SR//4,len(m)//2),dtype=np.float32); m[:len(r)]*=r; m[-len(r):]*=r[::-1]
    music[:]=0; add(music,m,0); level=.16 if have else .6
for spec in args.sfx:
    path,_,at=spec.rpartition('@')
    if not path: raise SystemExit(f'--sfx needs FILE@SECONDS, got {spec}')
    sig=load(path); sig*=.5/max(1e-6,np.abs(sig).max()) if len(sig) else 1
    add(fx,sig,float(at))
mix=(voice+fx*.5+music*level)[:int(TOTAL*SR)]; mix/=max(1.0,np.abs(mix).max()/.97)
with tempfile.TemporaryDirectory() as td:
    wav=os.path.join(td,'a.wav')
    with wave.open(wav,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    af=['-af','loudnorm=I=-14:TP=-1.5:LRA=11'] if have else []
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',*af,'-ar',str(SR),'-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',args.out],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(render(i).tobytes())
    p.stdin.close(); assert p.wait()==0
print('done',args.out,round(TOTAL,2),'s','with voices' if have else 'WITHOUT voices')
