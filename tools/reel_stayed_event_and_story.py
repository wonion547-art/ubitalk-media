"""Reel 'Everyone flew home. You didn't.' (Events: chat bubbles, event card, going counter) + shortest-day story. Run from repo root."""
src=open("tools/reel_market_and_story.py").read().split("ITEMS=[")[0]
exec(src)
def bubble(t,col,fg,s=52):
    f=font("SemiBold",s);w=int(f.getlength(t))+88
    b=rbox(w,116,48,col);ImageDraw.Draw(b).text((w/2,58),t,font=f,fill=fg,anchor="mm");return b
def ease(t): t=max(0,min(1,t));return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t));s=1.6;t-=1;return t*t*((s+1)*t+s)+1
CHAT=[("landed!!",.0),("home till january",.55),("mum’s cooking. bye",1.1)]
T_CARD=2.5;JOIN=[4.0,4.45,4.85,5.2,5.5,5.8,6.1];T_END=7.7;TOTAL=10.4
COLS=[LILAC,PINK,GREEN,(255,190,110),LILAC,GREEN,PINK,(255,190,110)]
LET="YMKASDEN"
def line(d,y,t,s,c): d.text((76,y),t,font=font("Black",s),fill=c)
def avatar(i):
    s=96;a=rbox(s,s,48,COLS[i]);ImageDraw.Draw(a).text((48,48),LET[i],font=font("Bold",46),fill=BG,anchor="mm")
    o=rbox(s+12,s+12,54,CARD);o.paste(a,(6,6),a);return o
AV=[avatar(i) for i in range(8)]
def card(n,pop):
    c=rbox(920,760,52,CARD);d=ImageDraw.Draw(c)
    d.rounded_rectangle((1,1,918,758),52,outline=(72,80,130),width=3)
    p=rbox(170,190,36,(37,43,78));c.paste(p,(50,54),p)
    d.text((135,122),"23",font=font("Black",84),fill=GREEN,anchor="mm");d.text((135,198),"Dec",font=font("SemiBold",40),fill=SOFT,anchor="mm")
    d.text((256,56),"Leftover",font=font("Black",72),fill=WHITE);d.text((256,136),"people dinner",font=font("Black",72),fill=WHITE)
    d.text((54,286),"Wed 19:00 · bring one dish",font=font("SemiBold",44),fill=SOFT)
    f=font("SemiBold",38);x=54
    for t in ("Food","Board games"):
        w=int(f.getlength(t))+56;b=rbox(w,66,33,(37,43,78));c.paste(b,(x,362),b);d.text((x+w/2,395),t,font=f,fill=LILAC,anchor="mm");x+=w+18
    s=int(108*(1+.22*pop))
    d.text((54,560),str(n),font=font("Black",s),fill=GREEN,anchor="ls")
    d.text((54+font("Black",s).getlength(str(n))+24,560),"going",font=font("Bold",58),fill=WHITE,anchor="ls")
    if n==1:d.text((866,556),"(just you)",font=font("Medium",44),fill=MUTED,anchor="rs")
    return c
def render(out,cover):
    b1=base(PINK,.6);head(b1);b2=base(GREEN,.5);head(b2,"Campus events")
    bub=[bubble(t,BUB,WHITE) for t,_ in CHAT];me=bubble("cool cool cool",PINK,BG)
    end=base(LILAC,.6);d=ImageDraw.Draw(end);put(end,LOGO.resize((200,200),Image.LANCZOS),440,400)
    for i,(l,c) in enumerate([("Still in Cyprus?",WHITE),("Find the others.",GREEN)]):d.text((540,680+i*132),l,font=font("Black",108),fill=c,anchor="mt")
    for i,l in enumerate(["Post an event.","Every student at your uni can join."]):d.text((540,990+i*66),l,font=font("SemiBold",48),fill=SOFT,anchor="mt")
    put(end,rbox(720,130,65,LILAC),180,1190);d.text((540,1255),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def one(t):
        im=b1.copy();d=ImageDraw.Draw(im)
        line(d,390,"Everyone",156,WHITE);line(d,554,"flew home.",156,WHITE)
        if t>.55:
            k=(t-.55)/.22;line(d,718+int((1-back(k))*60),"You didn’t.",156,PINK)
        for i,(b,(_,st)) in enumerate(zip(bub,CHAT)):
            a=(t-st+(.12 if i==0 else 0))/.22
            if a>0:put(im,b,80,990+i*138+(1-back(a))*60,min(1,a*2))
        a=(t-1.65)/.22
        if a>0:put(im,me,1000-me.width,990+3*138+(1-back(a))*60,min(1,a*2))
        return im
    def two(t):
        im=b2.copy();d=ImageDraw.Draw(im);n=1+sum(t>=j for j in JOIN)
        if t<JOIN[0]-.05: line(d,340,"So you",130,WHITE);line(d,476,"post a plan.",130,GREEN)
        elif t<6.3: line(d,340,"And then",130,WHITE);line(d,476,"this happens.",130,GREEN)
        else: line(d,340,"Not the only",130,WHITE);line(d,476,"one who stayed.",112,GREEN)
        last=max([j for j in JOIN if j<=t],default=-9);pop=max(0,1-(t-last)/.2)
        c=card(n,pop)
        for i in range(n):
            a=1 if i==0 else (t-JOIN[i-1])/.2
            z=max(.05,back(a));s=max(4,int(108*z));q=AV[i].resize((s,s),Image.LANCZOS)
            c.paste(q,(int(50+i*98+54-s/2),int(610+54-s/2)),q)
        put(im,c,80+(1-back((t-T_CARD)/.35))*1000,680)
        d.text((540,1490),"Example event",font=font("Medium",36),fill=MUTED,anchor="mm")
        return im
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/pops.wav",
      "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(round(TOTAL*FPS)):
        t=i/FPS
        im=one(t) if t<T_CARD else two(t) if t<T_END else Image.blend(two(T_END),end,ease((t-T_END)/.25))
        p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
    one(2.4).save(cover,quality=93)
def pops():
    sr=44100;a=np.zeros(int(TOTAL*sr))
    def add(t,f0,f1,dur,v):
        n=int(dur*sr);x=np.arange(n)/sr;f=np.linspace(f0,f1,n)
        s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*(5/dur))*np.minimum(1,x/.004)*v
        k=int(t*sr);a[k:k+n]+=s[:len(a)-k]
    for _,st in CHAT: add(st+.02,520,760,.12,.26)
    add(.57,150,80,.25,.45);add(1.67,700,1020,.12,.26);add(T_CARD+.1,170,90,.22,.4)
    for j,f in zip(JOIN,(392,440,494,523,587,659,784)): add(j,f,f*1.02,.3,.24)
    for j,f in enumerate((523,659,784)):add(T_END+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(LILAC,.55);head(im);d=ImageDraw.Draw(im)
    d.text((80,380),"21 December",font=font("SemiBold",50),fill=LILAC)
    for i,(l,c,s) in enumerate([("Shortest day",WHITE,136),("of the year.",WHITE,136),("Longest",LILAC,136),("to-do list.",LILAC,136)]):d.text((76,450+i*142),l,font=font("Black",s),fill=c)
    put(im,rbox(920,430,48,CARD),80,1070)
    for i,(t,done) in enumerate([("Start the essay",0),("Revise chapter 4",0),("Answer that email",0),("Have a nap",1)]):
        y=1108+i*92
        d.rounded_rectangle((128,y,184,y+56),16,fill=GREEN if done else None,outline=GREEN if done else MUTED,width=5)
        if done:d.line((141,y+29,152,y+41,172,y+17),fill=BG,width=8,joint="curve")
        d.text((220,y+28),t,font=font("SemiBold",50),fill=GREEN if done else SOFT,anchor="lm")
    d.text((540,1580),"What will you actually finish today?",font=font("Bold",48),fill=WHITE,anchor="mm")
    d.text((540,1650),"DM us one thing. We believe you.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story("stories/2026-12-21-shortest-day.jpg");pops()
    render("reels/2026-12-21-stayed-event.mp4","reels/2026-12-21-stayed-event-cover.jpg")
