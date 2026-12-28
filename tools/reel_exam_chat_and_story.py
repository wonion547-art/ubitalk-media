"""Reel 'Exams in 2 weeks. Your campus chat at 2am.' (anon chat bubbles, exam season) + 'the week that doesn't exist' hot-take story. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
def ease(t): t=max(0,min(1,t));return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t));s=1.6;t-=1;return t*t*((s+1)*t+s)+1
T2=1.9;T3=7.1;T_END=8.7;TOTAL=10.6
MSGS=[("Anon · 2nd year","is anyone else still awake",BUB,WHITE,False),
      ("Anon · 1st year","library plugs are all taken again",BUB,WHITE,False),
      ("Anon · 3rd year","anyone got notes for the stats final?",BUB,WHITE,False),
      ("You","the stats study group posted a summary",BLUE,WHITE,True),
      ("Anon · 3rd year","legend. thank you",BUB,WHITE,False),
      ("Anon · 1st year","same time tomorrow?",BUB,WHITE,False)]
STEP=.78
def line(d,y,t,s,c,x=76): d.text((x,y),t,font=font("Black",s),fill=c)
def bub(who,txt,col,fg,me):
    f=font("SemiBold",42);lines=wrap(txt,f,640);w=int(max(f.getlength(l) for l in lines))+64;h=len(lines)*56+44
    b=Image.new("RGBA",(max(w,300),h+52),(0,0,0,0));d=ImageDraw.Draw(b)
    d.text((8 if not me else b.width-8,0),who,font=font("Medium",30),fill=LILAC if me else MUTED,anchor="ra" if me else "la")
    r=rbox(w,h,32,col);b.paste(r,(0 if not me else b.width-w,44),r)
    for i,l in enumerate(lines):d.text(((0 if not me else b.width-w)+32,44+22+i*56),l,font=f,fill=fg)
    return b
BUBS=[bub(*m) for m in MSGS]
def render(out,cover):
    b1=base(LILAC,.6);head(b1,"Exam season");b2=base(LILAC,.5);head(b2,"Campus chat");b3=base(GREEN,.5);head(b3,"Campus chat")
    end=base(LILAC,.55);d=ImageDraw.Draw(end);put(end,LOGO.resize((200,200),Image.LANCZOS),440,400)
    for i,(l,c) in enumerate([("Not studying",WHITE),("alone.",LILAC)]):d.text((540,680+i*132),l,font=font("Black",112),fill=c,anchor="mt")
    for i,l in enumerate(["Anonymous campus chat on UbiTalk.","Only students from your uni."]):d.text((540,990+i*66),l,font=font("SemiBold",46),fill=SOFT,anchor="mt")
    put(end,rbox(720,130,65,LILAC),180,1190);d.text((540,1255),"ubitalk.forum",font=font("Bold",58),fill=BG,anchor="mm")
    def one(t):
        im=b1.copy();d=ImageDraw.Draw(im)
        for i,(l,c) in enumerate([("Exams in",WHITE),("2 weeks.",WHITE),("Your campus",LILAC),("chat at 2am:",LILAC)]):
            k=back((t-i*.12)/.3)
            if k>0:line(d,420+i*150+int((1-k)*70),l,128,c)
        k=back((t-.7)/.35)
        if k>0:
            w=int(300*k);put(im,rbox(max(w,20),110,55,CARD),80,1180)
            if k>.8:
                d.text((130,1235),"typing",font=font("SemiBold",40),fill=MUTED,anchor="lm")
                for j in range(3):
                    a=.4+.6*abs(np.sin((t*4-j*.5)));d.ellipse((290+j*30-9,1226,290+j*30+9,1244),fill=mix(LILAC,a))
        return im
    def two(t):
        im=b2.copy();d=ImageDraw.Draw(im)
        put(im,rbox(920,1330,48,CARD),80,330)
        d.text((130,390),"Campus chat",font=font("Black",52),fill=WHITE,anchor="lm")
        d.text((950,390),"2:07 am",font=font("SemiBold",38),fill=MUTED,anchor="rm")
        d.line((130,445,950,445),fill=(52,58,96),width=2)
        shown=[i for i in range(len(BUBS)) if t>=T2+.15+i*STEP]
        # stack from top; push up when over the card
        ys=[];y=480
        for i in shown: ys.append(y);y+=BUBS[i].height+26
        off=0
        if shown:
            last=shown[-1];k=ease((t-(T2+.15+last*STEP))/.3)
            prev=max(0,ys[-1]-26-1610) if len(shown)>1 else 0
            off=prev+(max(0,y-1610)-prev)*k
        lay=Image.new("RGBA",(W,H),(0,0,0,0))
        for i,yy in zip(shown,ys):
            b=BUBS[i];k=back((t-(T2+.15+i*STEP))/.3);yy=yy-off
            x=130 if not MSGS[i][4] else 950-b.width
            put(lay,b,x,yy+(1-k)*50,min(1,k*1.5)) if False else None
            m=b.getchannel("A").point(lambda v,a=min(1,k*1.5):int(v*a));lay.paste(b,(int(x),int(yy+(1-k)*50)),m)
        clip=Image.new("L",(W,H),0);ImageDraw.Draw(clip).rectangle((80,460,1000,1640),fill=255)
        from PIL import ImageChops
        lay.putalpha(ImageChops.multiply(lay.getchannel("A"),clip));im.paste(lay.convert("RGB"),(0,0),lay.getchannel("A"))
        d.text((540,1740),"Example messages",font=font("Medium",34),fill=MUTED,anchor="mm")
        return im
    def three(t):
        im=b3.copy();d=ImageDraw.Draw(im)
        line(d,440,"No names.",140,WHITE)
        k=back((t-T3-.25)/.3)
        if k>0:line(d,600+int((1-k)*60),"Just your",140,GREEN);line(d,750+int((1-k)*60),"campus.",140,GREEN)
        k=(t-T3-.6)/.3
        if k>0:
            for i,l in enumerate(["Ask anything at any hour.","Only students from your uni see it."]):
                d.text((80,1030+i*76),l,font=font("SemiBold",48),fill=mix(SOFT,min(1,k)))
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
    one(1.5).save(cover,quality=93)
def pops():
    sr=44100;a=np.zeros(int(TOTAL*sr))
    def add(t,f0,f1,dur,v):
        n=int(dur*sr);x=np.arange(n)/sr;f=np.linspace(f0,f1,n)
        s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*(5/dur))*np.minimum(1,x/.004)*v
        k=int(t*sr);a[k:k+n]+=s[:len(a)-k]
    for i in range(4): add(i*.12+.02,480+i*60,700+i*60,.12,.22)
    for i,m in enumerate(MSGS): add(T2+.15+i*STEP,900 if m[4] else 620,1200 if m[4] else 860,.12,.26)
    add(T3+.25,200,120,.25,.35)
    for j,f in enumerate((523,659,784)):add(T_END+.08+j*.09,f,f,.7,.16)
    with wave.open("/tmp/pops.wav","wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.repeat(a[:,None],2,1)*32767).clip(-32767,32767).astype("<i2").tobytes())
def story(out):
    im=base(PINK,.5);head(im,"Hot take");d=ImageDraw.Draw(im)
    d.text((80,380),"Hot take:",font=font("SemiBold",52),fill=PINK)
    for i,(l,c) in enumerate([("The week",WHITE),("after Christmas",WHITE),("doesn’t exist.",PINK)]):d.text((76,452+i*124),l,font=font("Black",108),fill=c)
    put(im,rbox(920,520,48,CARD),80,880);d=ImageDraw.Draw(im)
    d.text((130,940),"What day is it?",font=font("Black",54),fill=WHITE)
    days=[("Mon","?"),("Tue","?"),("Wed","?"),("Thu","?"),("Fri","?"),("Sat","?"),("Sun","?")]
    for j,(dn,q) in enumerate(days):
        x=130+j*120
        put(im,rbox(100,150,24,(37,43,78)),x,1050)
        d.text((x+50,1090),dn,font=font("SemiBold",30),fill=MUTED,anchor="mm")
        d.text((x+50,1150),q,font=font("Black",56),fill=PINK if j%2 else LILAC,anchor="mm")
    d.text((130,1250),"Sleep: random. Meals: snacks.",font=font("Medium",40),fill=SOFT)
    d.text((130,1308),"Notes: still closed.",font=font("Medium",40),fill=SOFT)
    d.text((540,1520),"Agree or disagree?",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1610),"DM us what day you thought it was.",font=font("Medium",42),fill=SOFT,anchor="mm")
    d.text((540,1672),"(It’s Monday.)",font=font("SemiBold",40),fill=PINK,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__":
    story("stories/2026-12-28-week-doesnt-exist.jpg");pops()
    render("reels/2026-12-28-exam-chat.mp4","reels/2026-12-28-exam-chat-cover.jpg")
