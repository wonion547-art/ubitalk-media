"""Reel 'No app store. Still an app.' (install from the site: 3 steps, home-screen icon, Google Play coming) + Christmas Day this-or-that story. Run from repo root."""
src=open("tools/reel_market_and_story.py").read().split("ITEMS=[")[0]
exec(src)
def ease(t): t=max(0,min(1,t));return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t));s=1.6;t-=1;return t*t*((s+1)*t+s)+1
T2=2.6;T3=7.7;T_END=9.4;TOTAL=11.4
STEP_T=[T2+.3,T2+1.3,T2+2.3]
ICON_T=T2+3.4
def line(d,y,t,s,c,x=76): d.text((x,y),t,font=font("Black",s),fill=c)
def appicon(s):
    a=rbox(s,s,int(s*.24),BLUE);l=LOGO.resize((int(s*.72),int(s*.72)),Image.LANCZOS)
    a.paste(l,(int(s*.14),int(s*.14)),l);return a
APP=appicon(180)
def step(n,title,sub,col):
    c=rbox(920,190,40,CARD);d=ImageDraw.Draw(c)
    b=rbox(96,96,48,col);c.paste(b,(40,47),b);d.text((88,95),n,font=font("Black",54),fill=BG,anchor="mm")
    d.text((172,52),title,font=font("Bold",50),fill=WHITE)
    for i,s in enumerate(sub):d.text((172,116+i*0),s,font=font("Medium",34),fill=MUTED)
    return c
STEPS=[step("1","Open ubitalk.forum",["in Safari or Chrome"],LILAC),
       step("2","Add to Home Screen",["iPhone: Share  ·  Android: browser menu"],GREEN),
       step("3","Tap the icon",["UbiTalk opens like an app"],PINK)]
def render(out,cover):
    b1=base(LILAC,.6);head(b1);b2=base(GREEN,.45);head(b2,"How to install");b3=base(PINK,.5);head(b3,"Android")
    end=base(LILAC,.55);d=ImageDraw.Draw(end);put(end,LOGO.resize((200,200),Image.LANCZOS),440,400)
    for i,(l,c) in enumerate([("Add it in",WHITE),("10 seconds.",LILAC)]):d.text((540,680+i*132),l,font=font("Black",112),fill=c,anchor="mt")
    for i,l in enumerate(["Works on iPhone and Android.","Only students from your uni."]):d.text((540,990+i*66),l,font=font("SemiBold",48),fill=SOFT,anchor="mt")
    put(end,rbox(720,130,65,LILAC),180,1190);d.text((540,1255),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def one(t):
        im=b1.copy();d=ImageDraw.Draw(im)
        for i,(l,c,y) in enumerate([("No app",WHITE,380),("store.",WHITE,530),("Still an",LILAC,730),("app.",LILAC,880)]):
            k=back((t-(i*.12 if i<2 else .5+(i-2)*.12))/.3)
            if k>0:line(d,y+int((1-k)*70),l,160,c)
        a=(t-1.1)/.35
        if a>0:
            p=1+.05*np.sin(max(0,t-1.4)*7);s=int(240*back(a)*p)
            if s>4:put(im,APP.resize((s,s),Image.LANCZOS),540-s/2,1380-s/2)
        return im
    def two(t):
        im=b2.copy();d=ImageDraw.Draw(im)
        line(d,350,"3 taps.",120,WHITE);line(d,480,"That’s it.",120,GREEN)
        for i,(st,s) in enumerate(zip(STEP_T,STEPS)):
            k=back((t-st)/.35)
            if k>0:put(im,s,80+(1-k)*1000,700+i*220)
        k=(t-ICON_T)/.4
        if k>0:
            s=int(180*back(k));put(im,rbox(560,250,48,CARD),260,1380)
            for j,x in enumerate((300,620)):put(im,rbox(130,130,32,(44,51,92)),x,1440)
            if s>4:put(im,APP.resize((s,s),Image.LANCZOS),540-s/2,1505-s/2)
            if k>.6:d.text((540,1680),"On your home screen",font=font("SemiBold",38),fill=SOFT,anchor="mm")
        return im
    def three(t):
        im=b3.copy();d=ImageDraw.Draw(im)
        line(d,420,"Android app",116,WHITE);line(d,560,"on Google Play",116,WHITE)
        k=back((t-T3-.3)/.3)
        if k>0:line(d,760+int((1-k)*60),"is coming.",150,PINK)
        k=(t-T3-.65)/.3
        if k>0:d.text((80,990),"Until then: install it from the site.",font=font("SemiBold",48),fill=mix(SOFT,min(1,k)))
        return im
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/pops.wav",
      "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(round(TOTAL*FPS)):
        t=i/FPS
        if t<T2-.2: im=one(t)
        elif t<T2: im=Image.blend(one(t),two(T2),ease((t-T2+.2)/.2))
        elif t<T3-.2: im=two(t)
        elif t<T3: im=Image.blend(two(t),three(T3),ease((t-T3+.2)/.2))
        elif t<T_END: im=three(t)
        else: im=Image.blend(three(T_END),end,ease((t-T_END)/.25))
        p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0
    one(2.2).save(cover,quality=93)
def pops():
    sr=44100;a=np.zeros(int(TOTAL*sr))
    def add(t,f0,f1,dur,v):
        n=int(dur*sr);x=np.arange(n)/sr;f=np.linspace(f0,f1,n)
        s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*(5/dur))*np.minimum(1,x/.004)*v
        k=int(t*sr);a[k:k+n]+=s[:len(a)-k]
    for i,st in enumerate((0,.12,.5,.62)): add(st+.02,480+i*60,700+i*60,.12,.22)
    add(1.1,300,600,.18,.3)
    add(T2+.05,170,90,.22,.4)
    for j,st in enumerate(STEP_T): add(st,600+j*120,900+j*120,.14,.28)
    for j,f in enumerate((523,659,784,1046)):add(ICON_T+j*.08,f,f,.6,.17)
    add(T3+.3,200,120,.25,.35)
    for j,f in enumerate((523,659,784)):add(T_END+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(PINK,.5);head(im);d=ImageDraw.Draw(im)
    d.text((80,380),"This or that · Christmas Day",font=font("SemiBold",48),fill=PINK)
    for i,(l,c) in enumerate([("The gift you",WHITE),("actually",WHITE),("want:",PINK)]):d.text((76,450+i*142),l,font=font("Black",136),fill=c)
    for k,(x,n,l1,l2,sub,col) in enumerate([(80,"1","A week with","zero deadlines","Sleep. Repeat.",GREEN),(560,"2","Next exam’s","questions","Leaked by Santa",LILAC)]):
        put(im,rbox(440,470,48,CARD),x,930);dd=ImageDraw.Draw(im)
        put(im,rbox(120,120,60,col),x+160,975);dd.text((x+220,1035),n,font=font("Black",76),fill=BG,anchor="mm")
        dd.text((x+220,1150),l1,font=font("Black",44),fill=WHITE,anchor="mm")
        dd.text((x+220,1206),l2,font=font("Black",44),fill=WHITE,anchor="mm")
        dd.text((x+220,1310),sub,font=font("SemiBold",36),fill=col,anchor="mm")
    d.text((540,1520),"DM us 1 or 2.",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1610),"Merry Christmas, campus.",font=font("Medium",40),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story("stories/2026-12-25-christmas-gift-this-or-that.jpg");pops()
    render("reels/2026-12-25-install-app.mp4","reels/2026-12-25-install-app-cover.jpg")
