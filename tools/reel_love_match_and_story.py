"""Reel 'Someone on your campus likes you.' (Love mode: anon cards, mutual like, names reveal) + Christmas sweets this-or-that story. Run from repo root."""
src=open("tools/reel_market_and_story.py").read().split("ITEMS=[")[0]
exec(src)
I.update(
 heart='<path d="M48 82 C20 62 10 48 10 34 a19 19 0 0 1 38 -6 a19 19 0 0 1 38 6 C86 48 76 62 48 82 Z" fill="COL"/>',
 mask='<circle cx="48" cy="36" r="18"/><path d="M14 86 C14 64 28 56 48 56 C68 56 82 64 82 86"/><path d="M36 34 H60" stroke-width="7"/>')
def ease(t): t=max(0,min(1,t));return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t));s=1.6;t-=1;return t*t*((s+1)*t+s)+1
T2=2.7;LIKE1=3.7;LIKE2=4.9;MATCH=5.4;T3=7.4;T_END=8.7;TOTAL=11.2
HEART=icon(I["heart"],300,PINK);HS=icon(I["heart"],70,PINK);HO=icon(I["heart"],70,MUTED,6)
MASK={c:icon(I["mask"],110,c) for c in (LILAC,PINK)}
def line(d,y,t,s,c,x=76): d.text((x,y),t,font=font("Black",s),fill=c)
def person(col,liked,name,reveal,label):
    c=rbox(420,560,44,CARD);d=ImageDraw.Draw(c)
    d.rounded_rectangle((1,1,418,558),44,outline=(72,80,130),width=3)
    a=rbox(200,200,100,(37,43,78));c.paste(a,(110,56),a)
    if reveal<.5:
        m=MASK[col];c.paste(m,(155,101),m)
        d.text((210,312),"Someone",font=font("Bold",46),fill=WHITE,anchor="mm")
        d.text((210,366),label,font=font("Medium",32),fill=MUTED,anchor="mm")
    else:
        k=ease((reveal-.5)*2);s=int(70+30*k)
        d.text((210,156),name[0],font=font("Black",s),fill=col,anchor="mm")
        d.text((210,312),name,font=font("Bold",46),fill=WHITE,anchor="mm")
        d.text((210,366),"revealed",font=font("Medium",32),fill=GREEN,anchor="mm")
    b=rbox(300,100,50,(37,43,78) if not liked else mix(PINK,.35));c.paste(b,(60,420),b)
    h=HS if liked else HO;c.paste(h,(90,435),h)
    d.text((300,470),"Liked" if liked else "Like",font=font("Bold",40),fill=PINK if liked else SOFT,anchor="rm")
    return c
def render(out,cover):
    b1=base(PINK,.6);head(b1);b2=base(PINK,.5);head(b2,"Love mode");b3=base(LILAC,.55);head(b3,"Love mode")
    end=base(PINK,.55);d=ImageDraw.Draw(end);put(end,LOGO.resize((200,200),Image.LANCZOS),440,400)
    for i,(l,c) in enumerate([("Like first.",WHITE),("Names later.",PINK)]):d.text((540,680+i*132),l,font=font("Black",112),fill=c,anchor="mt")
    for i,l in enumerate(["Love mode on UbiTalk.","Only students from your uni."]):d.text((540,990+i*66),l,font=font("SemiBold",48),fill=SOFT,anchor="mt")
    put(end,rbox(720,130,65,PINK),180,1190);d.text((540,1255),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def one(t):
        im=b1.copy();d=ImageDraw.Draw(im)
        for i,(l,c) in enumerate([("Someone",WHITE),("on your",WHITE),("campus",WHITE),("likes you.",PINK)]):
            k=back((t-i*.12)/.3)
            if k>0:put(im,Image.new("RGBA",(1,1)),0,0);line(d,380+i*150+int((1-k)*70),l,150,c)
        a=(t-1.0)/.35
        if a>0:
            p=1+.08*np.sin(max(0,t-1.3)*7);s=int(300*back(a)*p)
            if s>4:h=HEART.resize((s,s),Image.LANCZOS);put(im,h,540-s/2,1360-s/2)
        return im
    def two(t):
        im=b2.copy();d=ImageDraw.Draw(im)
        if t<LIKE2-.1: line(d,360,"You won’t know",112,WHITE);line(d,490,"who it is…",112,PINK)
        elif t<MATCH: line(d,360,"…unless you",112,WHITE);line(d,490,"like them back.",112,PINK)
        else: line(d,360,"It’s a match.",112,WHITE);line(d,490,"Now you know.",112,PINK)
        rv=max(0,min(1,(t-MATCH)/.5))
        A=person(LILAC,t>=LIKE1,"Mia",rv,"on your campus");B=person(PINK,t>=LIKE2,"Alex",rv,"on your campus")
        sl=back((t-T2)/.35)
        put(im,A,70-(1-sl)*600,760);put(im,B,590+(1-sl)*600,760)
        for lt,x in ((LIKE1,280),(LIKE2,800)):
            k=(t-lt)/.6
            if 0<k<1:
                s=int(120+160*k);h=HS.resize((s,s),Image.LANCZOS);put(im,h,x-s/2,1180-s/2-k*260,1-k)
        if t>=MATCH:
            k=back((t-MATCH)/.3);w=int(560*max(.05,k))
            put(im,rbox(w,120,60,PINK),540-w/2,1380)
            if k>.8:d.text((540,1440),"Mutual match",font=font("Black",56),fill=BG,anchor="mm")
        d.text((540,1610),"Example profiles",font=font("Medium",36),fill=MUTED,anchor="mm")
        return im
    def three(t):
        im=b3.copy();d=ImageDraw.Draw(im)
        line(d,420,"No match?",140,WHITE)
        k=back((t-T3-.25)/.3)
        if k>0:line(d,580+int((1-k)*60),"Nobody",140,LILAC);line(d,730+int((1-k)*60),"ever knows.",140,LILAC)
        k=(t-T3-.6)/.3
        if k>0:
            f=font("SemiBold",48)
            for i,l in enumerate(["No names until it’s mutual.","Unmatch ends the chat."]):
                put(im,Image.new("RGBA",(1,1)),0,0);d.text((80,1020+i*76),l,font=f,fill=mix(SOFT,min(1,k)))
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
    for i in range(4): add(i*.12+.02,480+i*60,700+i*60,.12,.22)
    for j in range(5): add(1.0+j*.9,110,70,.2,.35)
    add(T2+.05,170,90,.22,.4);add(LIKE1,700,1050,.14,.28);add(LIKE2,700,1050,.14,.28)
    for j,f in enumerate((523,659,784,1046)):add(MATCH+j*.08,f,f,.6,.17)
    add(T3+.25,200,120,.25,.35)
    for j,f in enumerate((523,659,784)):add(T_END+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(GREEN,.5);head(im);d=ImageDraw.Draw(im)
    d.text((80,380),"This or that · holiday edition",font=font("SemiBold",48),fill=GREEN)
    for i,(l,c) in enumerate([("Which one",WHITE),("disappears",WHITE),("first?",GREEN)]):d.text((76,450+i*142),l,font=font("Black",136),fill=c)
    for k,(x,n,name,sub,col) in enumerate([(80,"1","Melomakarona","honey + walnuts",(255,190,110)),(560,"2","Kourabiedes","sugar everywhere",LILAC)]):
        put(im,rbox(440,470,48,CARD),x,930);dd=ImageDraw.Draw(im)
        put(im,rbox(120,120,60,col),x+160,975);dd.text((x+220,1035),n,font=font("Black",76),fill=BG,anchor="mm")
        dd.text((x+220,1160),name,font=font("Black",48 if len(name)>11 else 56),fill=WHITE,anchor="mm")
        dd.text((x+220,1230),sub,font=font("Medium",38),fill=MUTED,anchor="mm")
        dd.text((x+220,1320),["Sticky fingers","White shirt? Bad idea"][k],font=font("SemiBold",34),fill=col,anchor="mm")
    d.text((540,1520),"DM us 1 or 2.",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1610),"Sticky or snowy? Pick a side.",font=font("Medium",40),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story("stories/2026-12-23-sweets-this-or-that.jpg");pops()
    render("reels/2026-12-23-love-match.mp4","reels/2026-12-23-love-match-cover.jpg")
