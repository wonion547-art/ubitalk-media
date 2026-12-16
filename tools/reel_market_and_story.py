"""Reel 'honest Market listings' (item cards + buyer/seller bubbles, soft pops) + fill-in-the-blank story. Run from repo root."""
import io, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/usr/share/fonts/opentype/inter/"
_f={}
def font(w,s): return _f.setdefault((w,s),ImageFont.truetype(F+f"Inter-{w}.otf",s))
BG=(14,16,32);CARD=(26,30,53);BLUE=(52,66,217);LILAC=(133,144,255);PINK=(255,111,140);GREEN=(95,211,154)
WHITE=(255,255,255);MUTED=(154,160,196);SOFT=(220,223,245);BUB=(44,51,92)
LOGO=Image.open("tools/brand/logo.png").convert("RGBA")
W,H,FPS=1080,1920,30
hx=lambda c:"#%02x%02x%02x"%c
def icon(body,size,col,sw=4):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" fill="none" stroke="{hx(col)}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body.replace("COL",hx(col)).replace("DARK",hx(BG))}</svg>'
    p=subprocess.run(["rsvg-convert","-w",str(size),"-h",str(size)],input=s.encode(),capture_output=True,check=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
I=dict(
 book='<path d="M22 14 H70 a6 6 0 0 1 6 6 V72 H28 a6 6 0 0 0 -6 6 Z" fill="COL"/><path d="M22 78 a6 6 0 0 0 6 6 H76 V72"/><path d="M22 14 V78"/><g stroke="DARK"><path d="M36 28 H62 M49 60 V42 M40 51 H58"/></g>',
 lamp='<path d="M26 84 H62" /><path d="M44 84 L30 52 L52 28"/><path d="M42 20 L62 38 L74 22 A18 18 0 0 0 54 8 Z" fill="COL"/><path d="M74 46 L80 56 M64 52 L66 64 M82 36 L92 40"/><circle cx="30" cy="52" r="4" fill="COL"/>',
 mat='<circle cx="28" cy="62" r="18"/><circle cx="28" cy="62" r="8" fill="COL"/><path d="M28 44 H84 V80 H28"/><path d="M62 44 V80 M70 44 V80"/>',
 kettle='<path d="M26 34 H66 L72 82 H20 Z" fill="COL"/><path d="M30 34 a16 14 0 0 1 32 0"/><path d="M46 20 V14"/><path d="M68 44 H82 a6 6 0 0 1 6 6 V68"/><path d="M24 48 L10 38"/><g stroke="DARK"><path d="M36 50 V70"/></g>')
def base(glow,a=.55):
    g=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(g)
    d.ellipse((W-650,-380,W+350,520),fill=glow);d.ellipse((-450,H-450,350,H+350),fill=BLUE)
    im=Image.blend(Image.new("RGB",(W,H),BG),g.filter(ImageFilter.GaussianBlur(220)),a)
    return Image.blend(im,Image.effect_noise((W,H),9).convert("RGB"),.025)
def rmask(w,h,r):
    m=Image.new("L",(w*3,h*3),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=255)
    return m.resize((w,h),Image.LANCZOS)
def rbox(w,h,r,fill):
    im=Image.new("RGBA",(w,h),fill+(255,));im.putalpha(rmask(w,h,r));return im
def put(im,l,x,y,a=1.0):
    if a<=0:return
    m=l.getchannel("A")
    if a<1:m=m.point(lambda v:int(v*a))
    im.paste(l.convert("RGB"),(int(x),int(y)),m)
def wrap(t,f,mw):
    out=[];c=""
    for w in t.split():
        n=(c+" "+w).strip()
        if f.getlength(n)<=mw:c=n
        else:out.append(c);c=w
    return out+[c]
def head(im,tag=None,y=200):
    put(im,LOGO.resize((88,88),Image.LANCZOS),80,y);d=ImageDraw.Draw(im)
    d.text((190,y+44),"ubitalk",font=font("Bold",44),fill=WHITE,anchor="lm")
    if tag:
        f=font("SemiBold",36);w=int(f.getlength(tag))+60
        put(im,rbox(w,68,34,CARD),1000-w,y+10);d.text((1000-w/2,y+44),tag,font=f,fill=SOFT,anchor="mm")
def mix(c,k): return tuple(int(BG[i]+(c[i]-BG[i])*k) for i in range(3))
ITEMS=[
 ("book",LILAC,"Calculus textbook","€20","Like new. That was the problem.","so you passed?","no"),
 ("lamp",GREEN,"Desk lamp","€5","Has seen more 4ams than a bakery.","does it turn off?","never tried"),
 ("mat",PINK,"Yoga mat","Free","Used once.|In January.","i want it. for january","good luck"),
 ("kettle",LILAC,"Kettle","€8","Cooked every meal since September.","even pasta??","especially pasta"),
]
def card(ic,col,title,price,desc):
    c=rbox(920,830,52,CARD);d=ImageDraw.Draw(c)
    ph=Image.new("RGB",(920,400),mix(col,.30))
    g=Image.new("L",(920,400),0);ImageDraw.Draw(g).ellipse((230,-30,690,430),fill=110);g=g.filter(ImageFilter.GaussianBlur(70))
    ph.paste(Image.new("RGB",(920,400),col),(0,0),g)
    m=rmask(920,500,52).crop((0,0,920,400));c.paste(ph,(0,0),m)
    i=icon(I[ic],270,SOFT);c.paste(i,(325,66),i)
    d.text((56,440),title,font=font("Bold",58),fill=WHITE)
    pf=font("Black",58);pw=int(pf.getlength(price))+64
    p=rbox(pw,92,46,GREEN if price=="Free" else col);c.paste(p,(864-pw+26,38),p)
    d.text((864-pw/2+26,84),price,font=pf,fill=BG,anchor="mm")
    y=540
    f=font("Black",76)
    for l in sum((wrap(q,f,810) for q in desc.split("|")),[]):d.text((54,y),l,font=f,fill=WHITE);y+=92
    ImageDraw.Draw(c).rounded_rectangle((1,1,918,828),52,outline=(72,80,130),width=3)
    return c
def bubble(t,col,fg):
    f=font("SemiBold",48);w=int(f.getlength(t))+84
    b=rbox(w,108,46,col);ImageDraw.Draw(b).text((w/2,54),t,font=f,fill=fg,anchor="mm");return b
def ease(t): t=max(0,min(1,t));return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t));s=1.4;t-=1;return t*t*((s+1)*t+s)+1
HOOK,BEAT,END=1.8,2.5,2.7
TOTAL=HOOK+BEAT*len(ITEMS)+END
def render(out,cover):
    bgs={c:base(c) for c in (LILAC,GREEN,PINK)}
    for b in bgs.values(): head(b,"Market, but honest")
    hook=base(PINK,.6);head(hook)
    cards=[card(*x[:5]) for x in ITEMS]
    bub=[(bubble(x[5],BUB,WHITE),bubble(x[6],x[1],BG)) for x in ITEMS]
    endim=base(LILAC,.6);d=ImageDraw.Draw(endim)
    put(endim,LOGO.resize((200,200),Image.LANCZOS),440,420)
    for i,(l,c) in enumerate([("Sell it before",WHITE),("you fly home.",LILAC)]):d.text((540,700+i*132),l,font=font("Black",118),fill=c,anchor="mt")
    for i,l in enumerate(["The student Market.","Only people from your uni."]):d.text((540,1010+i*66),l,font=font("SemiBold",50),fill=SOFT,anchor="mt")
    put(endim,rbox(720,130,65,LILAC),180,1200);d.text((540,1265),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def hookframe(t):
        im=hook.copy();d=ImageDraw.Draw(im)
        for i,(l,c) in enumerate([("If student",WHITE),("listings were",WHITE),("honest",PINK)]):
            d.text((76,400+i*154),l,font=font("Black",140),fill=c)
        # peeking fan of cards, settles from below, visible from frame 0
        k=ease((t+.25)/.8)
        for n,(j,ang,dx) in enumerate([(1,7,90),(0,-4,0)]):
            c=small[j];put(im,c,(W-c.width)//2+dx,950+int((1-k)*260)+n*30)
        return im
    small=[]
    for j,ang in ((0,4),(1,-7)):
        small.append(cards[j].resize((736,664),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC))
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/pops.wav",
      "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(round(TOTAL*FPS)):
        t=i/FPS
        if t<HOOK: im=hookframe(t)
        elif t<HOOK+BEAT*len(ITEMS):
            n=int((t-HOOK)/BEAT+1e-6);u=t-HOOK-n*BEAT
            im=bgs[ITEMS[n][1]].copy()
            if n and u<.25: put(im,cards[n-1],80-ease(u/.25)*1100,350)
            put(im,cards[n],80+(1-back(u/.42))*1000,350)
            for b,st,right in ((bub[n][0],.85,False),(bub[n][1],1.45,True)):
                a=(u-st)/.22
                if a>0: put(im,b,(1000-b.width) if right else 80,(1362 if right else 1226)+(1-back(a))*50,min(1,a*1.6))
        else:
            u=t-HOOK-BEAT*len(ITEMS);k=ease(u/.3)
            im=Image.blend(Image.new("RGB",(W,H),BG),endim,k) if k<1 else endim
        p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
    hookframe(5).save(cover,quality=93)
def pops():
    sr=44100;a=np.zeros(int(TOTAL*sr))
    def add(t,f0,f1,dur,v):
        n=int(dur*sr);x=np.arange(n)/sr;f=np.linspace(f0,f1,n)
        s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*(5/dur))*np.minimum(1,x/.004)*v
        k=int(t*sr);a[k:k+n]+=s[:len(a)-k]
    for n in range(len(ITEMS)):
        b=HOOK+n*BEAT
        add(b+.12,170,90,.22,.4);add(b+.87,520,760,.12,.26);add(b+1.47,700,1020,.12,.26)
    e=HOOK+len(ITEMS)*BEAT
    for j,f in enumerate((523,659,784)):add(e+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(GREEN,.5);head(im);d=ImageDraw.Draw(im)
    d.text((80,390),"Finish the sentence:",font=font("SemiBold",52),fill=GREEN)
    for i,l in enumerate(["“I’ll start","studying","right after"]):d.text((76,470+i*136),l,font=font("Black",124),fill=WHITE)
    put(im,rbox(920,150,40,CARD),80,924);d.line((130,1034,850,1034),fill=GREEN,width=8)
    d.text((872,1040),".”",font=font("Black",90),fill=WHITE,anchor="ls")
    d.text((80,1124),"Already taken:",font=font("SemiBold",44),fill=SOFT)
    x=80;y=1196
    for t in ["this coffee","one episode","the holidays","a quick nap"]:
        b=bubble(t,BUB,WHITE)
        if x+b.width>1000:x=80;y+=132
        put(im,b,x,y);x+=b.width+24
    d.text((540,1530),"Reply with yours",font=font("Black",68),fill=WHITE,anchor="mm")
    d.text((540,1604),"No judgement. Okay, a little.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story("stories/2026-12-16-right-after.jpg");pops()
    render("reels/2026-12-16-honest-market.mp4","reels/2026-12-16-honest-market-cover.jpg")
