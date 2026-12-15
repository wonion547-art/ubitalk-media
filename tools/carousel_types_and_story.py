"""Carousel 'character cards' (icon, name, line, joke bars, chat bubble) + this-or-that story. Run from repo root."""
import io, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/usr/share/fonts/opentype/inter/"
def font(w,s): return ImageFont.truetype(F+f"Inter-{w}.otf",s)
BG=(14,16,32);CARD=(26,30,53);BLUE=(52,66,217);LILAC=(133,144,255);PINK=(255,111,140);GREEN=(95,211,154)
WHITE=(255,255,255);MUTED=(154,160,196);SOFT=(220,223,245)
LOGO=Image.open("tools/brand/logo.png").convert("RGBA")
hx=lambda c:"#%02x%02x%02x"%c
def icon(body,size,col,bg="#1A1E35"):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" fill="none" stroke="{hx(col)}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{body.replace("COL",hx(col)).replace("BG",bg)}</svg>'
    p=subprocess.run(["rsvg-convert","-w",str(size),"-h",str(size)],input=s.encode(),capture_output=True,check=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
I=dict(
 tent='<path d="M48 18 L12 78 H84 Z"/><path d="M48 44 L34 78 H62 Z" fill="COL"/><path d="M48 18 l8 -8 M48 18 l-8 -8"/>',
 paper='<rect x="20" y="10" width="56" height="76" rx="8"/><path d="M36 54 L48 26 L60 54 M41 44 H55"/><path d="M34 70 H62"/>',
 snack='<path d="M24 14 H72 L68 26 C74 46 74 60 68 84 H28 C22 60 22 46 28 26 Z"/><circle cx="48" cy="52" r="12" fill="COL"/><path d="M28 26 H68"/>',
 headphones='<path d="M16 62 V50 a32 32 0 0 1 64 0 V62"/><rect x="10" y="56" width="16" height="26" rx="7" fill="COL"/><rect x="70" y="56" width="16" height="26" rx="7" fill="COL"/>',
 bolt='<circle cx="48" cy="48" r="38"/><path d="M48 26 V50 L62 60"/><path d="M48 4 V10"/>',
 sun='<circle cx="48" cy="48" r="17" fill="COL"/><path d="M48 10 V18 M48 78 V86 M10 48 H18 M78 48 H86 M21 21 L27 27 M69 69 L75 75 M21 75 L27 69 M69 27 L75 21"/>',
 moon='<path d="M72 58 A32 32 0 1 1 40 16 A26 26 0 0 0 72 58 Z" fill="COL"/><path d="M70 16 V28 M64 22 H76"/>')
def base(W,H,glow,a=.5):
    g=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(g)
    d.ellipse((W-650,-380,W+350,520),fill=glow);d.ellipse((-450,H-450,350,H+350),fill=BLUE)
    im=Image.blend(Image.new("RGB",(W,H),BG),g.filter(ImageFilter.GaussianBlur(220)),a)
    # fine noise: avoids banding in the glow
    n=Image.effect_noise((W,H),9).convert("RGB")
    return Image.blend(im,n,.025)
def rr(im,box,r,fill):
    S=3;w,h=box[2]-box[0],box[3]-box[1]
    m=Image.new("L",(w*S,h*S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),r*S,fill=255)
    im.paste(Image.new("RGB",(w,h),fill),box[:2],m.resize((w,h),Image.LANCZOS))
def wrap(d,t,f,mw):
    out=[];c=""
    for w in t.split():
        n=(c+" "+w).strip()
        if d.textlength(n,font=f)<=mw:c=n
        else:out.append(c);c=w
    return out+[c]
def para(d,x,y,t,f,fill,mw,gap=1.32):
    for l in wrap(d,t,f,mw):d.text((x,y),l,font=f,fill=fill);y+=int(f.size*gap)
    return y
def put(im,ic,x,y): im.paste(ic,(x,y),ic)
def head(im,d,tag=None,x=80,y=80):
    W=im.size[0];L=LOGO.resize((88,88),Image.LANCZOS);im.paste(L,(x,y),L)
    d.text((x+110,y+44),"ubitalk",font=font("Bold",44),fill=WHITE,anchor="lm")
    if tag:d.text((W-x,y+44),tag,font=font("SemiBold",36),fill=SOFT,anchor="rm")
W,H=1080,1350
TYPES=[
 ("tent","The Camper",GREEN,"Arrived at 7am. Has a blanket, a charger and a table that is legally theirs now.",[("Sleep",.15),("Snacks",.8),("Territory",1)],"is the seat by the window free or does it live here now"),
 ("paper","The Liar",PINK,"“I literally haven’t studied.” Gets the highest grade in the room. Every time.",[("Studying",.95),("Honesty",.08),("Innocent face",1)],"never trusting “I’m so going to fail” again"),
 ("snack","The Cruncher",LILAC,"Total silence. Two hundred people. One bag of chips, opened very, very slowly.",[("Volume",1),("Awareness",.06),("Focus",.7)],"to the chips person on the 2nd floor: we can all hear you"),
 ("headphones","The Concert",GREEN,"Noise-cancelling headphones. For them. The rest of us know the whole playlist.",[("Bass",1),("Notes taken",.2),("Vibes",.9)],"ok but what was that third song"),
 ("bolt","The Last-Minute",PINK,"Opened the first lecture at 11pm. The exam is at 9am. Strangely calm about it.",[("Panic",.12),("Caffeine",1),("Time left",.07)],"how many lectures fit into one night. asking for me"),
]
out="posts/2026-12/2026-12-15-library-types-"
N=len(TYPES)+2
# 1 hook
im=base(W,H,LILAC,.6);d=ImageDraw.Draw(im);head(im,d,f"1/{N}")
d.text((80,270),"EXAM SEASON EDITION",font=font("Bold",36),fill=LILAC)
y=330
for l,c in [("5 people",WHITE),("you meet in",WHITE),("every library",LILAC)]:
    d.text((80,y),l,font=font("Black",134),fill=c);y+=148
x=80
for i,t in enumerate(TYPES):
    rr(im,(x,860,x+168,1028),40,CARD);put(im,icon(I[t[0]],104,t[2]),x+32,892);x+=188
d.text((80,1090),"Number 2 is in your group chat.",font=font("SemiBold",46),fill=WHITE)
d.text((80,1222),"Swipe to find yours  →",font=font("SemiBold",38),fill=SOFT)
im.save(out+"1.jpg",quality=93)
for k,(ic,name,col,desc,bars,msg) in enumerate(TYPES):
    im=base(W,H,col);d=ImageDraw.Draw(im);head(im,d,f"{k+2}/{N}")
    rr(im,(80,232,276,428),48,CARD);put(im,icon(I[ic],124,col),116,268)
    d.text((312,330),f"#{k+1}",font=font("Black",120),fill=col,anchor="lm")
    d.text((76,462),name,font=font("Black",104 if len(name)<15 else 96),fill=WHITE)
    para(d,80,608,desc,font("Medium",42),SOFT,920)
    rr(im,(80,810,1000,1042),36,CARD)
    for j,(b,v) in enumerate(bars):
        yy=856+j*70
        d.text((124,yy),b,font=font("SemiBold",36),fill=WHITE,anchor="lm")
        rr(im,(440,yy-12,956,yy+12),12,(48,54,90));rr(im,(440,yy-12,440+max(26,int(516*v)),yy+12),12,col)
    f=font("SemiBold",40);ls=wrap(d,msg,f,810);h=96+len(ls)*52
    rr(im,(80,1072,1000,1072+h),36,(37,43,78))
    rr(im,(120,1102,140,1122),10,col);d.text((156,1112),"anon · campus chat",font=font("Medium",30),fill=(180,186,220),anchor="lm")
    for j,l in enumerate(ls):d.text((120,1136+j*52),l,font=f,fill=WHITE)
    im.save(f"{out}{k+2}.jpg",quality=93)
im=base(W,H,LILAC,.6);d=ImageDraw.Draw(im);head(im,d,f"{N}/{N}")
y=290
for l,c in [("So, which",WHITE),("one are you?",LILAC)]:d.text((78,y),l,font=font("Black",124),fill=c);y+=142
y=para(d,80,y+36,"Comment your number. Then send this to the friend who is definitely number 2.",font("Medium",46),SOFT,900)
rr(im,(80,850,1000,1090),40,CARD)
d.text((128,900),"Say it in your campus chat.",font=font("Bold",50),fill=WHITE)
d.text((128,980),"Anonymous. Only students of your uni.",font=font("Medium",42),fill=SOFT)
rr(im,(80,1132,1000,1242),55,LILAC);d.text((540,1187),"ubitalk.netlify.app",font=font("Bold",50),fill=BG,anchor="mm")
im.save(f"{out}{N}.jpg",quality=93)
# story
W,H=1080,1920
im=base(W,H,LILAC,.55);d=ImageDraw.Draw(im);head(im,d,None,80,200)
d.text((80,390),"This or that: exam edition",font=font("SemiBold",50),fill=LILAC)
for i,l in enumerate(["When do you","actually study?"]):d.text((76,464+i*128),l,font=font("Black",112),fill=WHITE)
for i,(ic,a,t,s,c) in enumerate([("sun","A","6am","Coffee, sunrise, smug all day",GREEN),("moon","B","2am","Snacks, chaos, zero regrets",PINK)]):
    y=800+i*320
    rr(im,(80,y,1000,y+280),48,CARD);put(im,icon(I[ic],150,c),120,y+65)
    d.text((320,y+36),t,font=font("Black",104),fill=WHITE);d.text((320,y+178),s,font=font("Medium",39),fill=SOFT)
    rr(im,(872,y+40,960,y+128),44,c);d.text((916,y+84),a,font=font("Black",50),fill=BG,anchor="mm")
d.text((540,1500),"Reply A or B",font=font("Black",66),fill=WHITE,anchor="mm")
d.text((540,1572),"“Neither” is also an answer. We get it.",font=font("Medium",40),fill=SOFT,anchor="mm")
im.save("stories/2026-12-15-6am-or-2am.jpg",quality=93)
