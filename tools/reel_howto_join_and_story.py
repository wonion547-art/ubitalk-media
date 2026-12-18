"""Reel 'How to join in 3 steps' (Gmail rejected, uni email, 6-digit code, your campus) + 'break: fly home or stay' story. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
REDX='<path d="M28 28 L68 68 M68 28 L28 68" stroke-width="12"/>'
TICK='<path d="M24 50 L42 68 L74 30" stroke-width="12"/>'
PLANE='<path d="M14 54 L82 22 L60 78 L48 58 Z" fill="COL"/><path d="M48 58 L82 22"/>'
SUN='<circle cx="48" cy="48" r="17" fill="COL"/><path d="M48 10 V20 M48 76 V86 M10 48 H20 M76 48 H86 M21 21 L28 28 M68 68 L75 75 M75 21 L68 28 M28 68 L21 75"/>'
def chip(t,col,ic,good):
    f=font("SemiBold",52);w=int(f.getlength(t))+200
    b=rbox(w,128,64,CARD);d=ImageDraw.Draw(b)
    d.rounded_rectangle((1,1,w-2,126),64,outline=col,width=4)
    c=rbox(84,84,42,col);b.paste(c,(24,22),c)
    i=icon(ic,60,BG);b.paste(i,(36,34),i)
    d.text((132,64),t,font=f,fill=WHITE if good else MUTED,anchor="lm")
    if not good:
        tw=f.getlength(t);d.line((132,66,132+tw,66),fill=PINK,width=5)
    return b
STEPS=[("1","Open ubitalk.forum","On your phone or laptop.",LILAC),
       ("2","Enter your uni email","Only university emails work.",GREEN),
       ("3","Type the 6-digit code","We send it to that email.",PINK),
       ("4","You're in your campus","Only students from your uni.",GREEN)]
def phone(n,u):
    """UI card for step n at local time u."""
    c=rbox(920,620,52,CARD);d=ImageDraw.Draw(c)
    d.rounded_rectangle((1,1,918,618),52,outline=(72,80,130),width=3)
    col=STEPS[n][3]
    if n==0:
        bar=rbox(800,120,60,BUB);c.paste(bar,(60,90),bar)
        lk=icon('<rect x="26" y="44" width="44" height="36" rx="6" fill="COL"/><path d="M34 44 V32 a14 14 0 0 1 28 0 V44"/>',56,MUTED);c.paste(lk,(100,122),lk)
        s="ubitalk.forum";k=int(len(s)*ease(u/.9));d.text((180,150),s[:k],font=font("SemiBold",56),fill=WHITE,anchor="lm")
        put(c,LOGO.resize((150,150),Image.LANCZOS),385,270,ease((u-1)/.4))
        if u>1.1: d.text((460,490),"Your campus. No names.",font=font("SemiBold",44),fill=SOFT,anchor="mm")
    elif n==1:
        d.text((60,70),"University email",font=font("SemiBold",42),fill=MUTED)
        f=rbox(800,130,30,BUB);c.paste(f,(60,140),f)
        s="you@youruni.edu";k=int(len(s)*ease(u/1.0));d.text((100,205),s[:k]+("|" if (u*3)%1<.6 and k<len(s) else ""),font=font("SemiBold",56),fill=WHITE,anchor="lm")
        b=rbox(800,130,65,col);c.paste(b,(60,330),b);d.text((460,395),"Send code",font=font("Bold",54),fill=BG,anchor="mm")
        if u>1.2:
            d.text((460,540),"Gmail, Outlook etc. won't work.",font=font("Medium",40),fill=SOFT,anchor="mm")
    elif n==2:
        d.text((460,90),"Check your uni inbox",font=font("Bold",50),fill=WHITE,anchor="mm")
        digits="482915"
        for j in range(6):
            x=60+j*136;bx=rbox(120,150,26,BUB);c.paste(bx,(x,190),bx)
            if u>.25+j*.16:
                d.text((x+60,265),digits[j],font=font("Black",80),fill=WHITE,anchor="mm")
                d.rounded_rectangle((x,190,x+119,339),26,outline=col,width=4)
        if u>1.35:
            ck=rbox(84,84,42,GREEN);c.paste(ck,(250,430),ck);i=icon(TICK,60,BG);c.paste(i,(262,442),i)
            d.text((360,472),"Verified",font=font("Bold",54),fill=WHITE,anchor="lm")
    else:
        d.text((60,70),"Your campus",font=font("Black",64),fill=WHITE)
        d.text((60,160),"Anonymous. Students only.",font=font("Medium",40),fill=SOFT)
        tags=[("Campus chat",LILAC),("Events",GREEN),("Groups",GREEN),("Market",PINK),("Private chats",LILAC),("Love mode",PINK)]
        x,y=60,250
        for j,(t,cc) in enumerate(tags):
            f=font("SemiBold",44);w=int(f.getlength(t))+70
            if x+w>860:x=60;y+=112
            a=(u-.15-j*.13)/.2
            if a>0:
                b=rbox(w,92,46,mix(cc,.35));ImageDraw.Draw(b).text((w/2,46),t,font=f,fill=WHITE,anchor="mm")
                put(c,b,x,y+(1-back(a))*30,min(1,a*1.5))
            x+=w+20
    return c
HOOK,BEAT,END=2.0,2.4,2.6
TOTAL=HOOK+BEAT*len(STEPS)+END
def render(out,cover):
    glows=[LILAC,GREEN,PINK,GREEN]
    bgs=[base(g) for g in glows]
    for b in bgs: head(b,"How to join")
    hook=base(PINK,.6);head(hook)
    bad=chip("you@gmail.com",PINK,REDX,False);good=chip("you@youruni.edu",GREEN,TICK,True)
    endim=base(LILAC,.6);d=ImageDraw.Draw(endim)
    put(endim,LOGO.resize((200,200),Image.LANCZOS),440,420)
    for i,(l,c) in enumerate([("Your uni email",WHITE),("is your ticket.",LILAC)]):d.text((540,700+i*132),l,font=font("Black",112),fill=c,anchor="mt")
    for i,l in enumerate(["Anonymous. Only your campus.","Install it from the site as an app."]):d.text((540,1010+i*66),l,font=font("SemiBold",46),fill=SOFT,anchor="mt")
    put(endim,rbox(720,130,65,LILAC),180,1200);d.text((540,1265),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def hookframe(t):
        im=hook.copy();d=ImageDraw.Draw(im)
        for i,(l,c) in enumerate([("Gmail won't",WHITE),("get you in.",PINK)]):
            d.text((76,420+i*150),l,font=font("Black",136),fill=c)
        put(im,bad,80,800)
        a=(t-.55)/.3
        if a>0: put(im,good,80,980+(1-back(a))*50,min(1,a*1.6))
        if t>1.0 or t>=5: d.text((80,1190),"Here's how to join in 4 steps",font=font("SemiBold",50),fill=SOFT)
        return im
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/pops.wav",
      "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(round(TOTAL*FPS)):
        t=i/FPS
        if t<HOOK: im=hookframe(t)
        elif t<HOOK+BEAT*len(STEPS):
            n=int((t-HOOK)/BEAT+1e-6);u=t-HOOK-n*BEAT
            im=bgs[n].copy();d=ImageDraw.Draw(im)
            num,title,sub,col=STEPS[n]
            k=ease(u/.3)
            nb=rbox(120,120,60,col);put(im,nb,80,380-(1-k)*40,k)
            d.text((140,440-(1-k)*40),num,font=font("Black",72),fill=BG,anchor="mm")
            ti=Image.new("RGBA",(960,260),(0,0,0,0));td=ImageDraw.Draw(ti)
            for j,l in enumerate(wrap(title,font("Black",96),900)):td.text((0,j*108),l,font=font("Black",96),fill=WHITE)
            put(im,ti,76,540-(1-k)*40,k)
            d=ImageDraw.Draw(im);d.text((80,780),sub,font=font("Medium",46),fill=SOFT)
            put(im,phone(n,u-.15),80+(1-back((u-.1)/.4))*1000,900)
        else:
            u=t-HOOK-BEAT*len(STEPS);k=ease(u/.3)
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
    add(.05,300,140,.25,.35);add(.6,700,1020,.14,.28)
    for n in range(len(STEPS)):
        b=HOOK+n*BEAT;add(b+.12,170,90,.22,.4);add(b+.5,520,760,.12,.22)
        if n==2:
            for j in range(6):add(b+.4+j*.16,900,900,.06,.12)
    e=HOOK+len(STEPS)*BEAT
    for j,f in enumerate((523,659,784)):add(e+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(LILAC,.5);head(im);d=ImageDraw.Draw(im)
    d.text((80,380),"This or that: winter break",font=font("SemiBold",52),fill=LILAC)
    for i,l in enumerate(["Where are you","for the break?"]):d.text((76,456+i*124),l,font=font("Black",112),fill=WHITE)
    for j,(n,ic,col,t,s) in enumerate([("1",PLANE,PINK,"Flying home","Mum's cooking, finally."),("2",SUN,GREEN,"Staying in Cyprus","Quiet campus, sunny walks.")]):
        y=780+j*330
        put(im,rbox(920,290,48,CARD),80,y)
        ImageDraw.Draw(im).rounded_rectangle((80,y,999,y+289),48,outline=mix(col,.6),width=3)
        put(im,rbox(150,150,75,mix(col,.4)),130,y+70);i=icon(ic,104,col);put(im,i,153,y+93)
        d.text((320,y+110),t,font=font("Black",66),fill=WHITE,anchor="lm")
        d.text((320,y+190),s,font=font("Medium",40),fill=SOFT,anchor="lm")
        put(im,rbox(72,72,36,col),112,y+52);d.text((148,y+88),n,font=font("Black",44),fill=BG,anchor="mm")
    d.text((540,1520),"DM us 1 or 2",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1600),"Bonus points if you say why.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story(sys.argv[1] if len(sys.argv)>1 else "stories/2026-12-18-break-home-or-cyprus.jpg");pops()
    render("reels/2026-12-18-how-to-join.mp4","reels/2026-12-18-how-to-join-cover.jpg")
