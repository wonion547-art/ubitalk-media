"""Carousel 'Campus Market explained' (post, find, I want it, students only) + '2 Jan: did you open the notes?' story. Run from repo root."""
src=open("tools/carousel_types_and_story.py").read().split("W,H=1080,1350")[0]
exec(src)
I.update(
 book='<path d="M22 14 H70 a6 6 0 0 1 6 6 V72 H28 a6 6 0 0 0 -6 6 Z" fill="COL"/><path d="M22 78 a6 6 0 0 0 6 6 H76 V72"/><path d="M22 14 V78"/>',
 tag='<path d="M14 14 H50 L84 48 L48 84 L14 50 Z"/><circle cx="32" cy="32" r="6" fill="COL"/>',
 cam='<rect x="10" y="26" width="76" height="54" rx="10"/><path d="M34 26 L40 16 H56 L62 26"/><circle cx="48" cy="53" r="14" fill="COL"/>',
 search='<circle cx="42" cy="42" r="24"/><path d="M60 60 L82 82"/>',
 chat='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M30 38 H66 M30 50 H54"/>',
 save='<path d="M26 12 H70 V86 L48 70 L26 86 Z" fill="COL"/>',
 gift='<rect x="14" y="38" width="68" height="46" rx="6"/><path d="M10 26 H86 V38 H10 Z" fill="COL"/><path d="M48 26 V84"/><path d="M48 26 C40 10 24 14 30 24 M48 26 C56 10 72 14 66 24"/>',
 cap='<path d="M8 38 L48 20 L88 38 L48 56 Z" fill="COL"/><path d="M24 46 V66 C24 74 72 74 72 66 V46"/><path d="M84 40 V62"/>',
 lamp='<path d="M30 14 H66 L78 46 H18 Z" fill="COL"/><path d="M48 46 V78 M30 84 H66"/>',
 shirt='<path d="M34 12 L14 24 L22 42 L30 38 V84 H66 V38 L74 42 L82 24 L62 12 C58 22 38 22 34 12 Z"/>',
 ticket='<path d="M10 30 H86 V42 a8 8 0 0 0 0 14 V68 H10 V56 a8 8 0 0 0 0 -14 Z"/><path d="M62 32 V66" stroke-dasharray="6 6"/>',
 pin='<path d="M48 88 C28 64 18 50 18 38 a30 30 0 0 1 60 0 C78 50 68 64 48 88 Z"/><circle cx="48" cy="38" r="10" fill="COL"/>',
 mail='<rect x="10" y="22" width="76" height="54" rx="8"/><path d="M12 26 L48 54 L84 26"/>',
 inbox='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M48 30 V52 M38 42 L48 52 L58 42"/>')
W,H=1080,1350
out="posts/2027-01/2027-01-02-market-"
N=6
# 1 hook
im=base(W,H,PINK,.6);d=ImageDraw.Draw(im);head(im,d,f"1/{N}")
d.text((80,270),"CAMPUS MARKET",font=font("Bold",36),fill=PINK)
y=330
for l,c in [("Don’t buy",WHITE),("it new.",WHITE),("Someone on",PINK),("campus has it.",PINK)]:
    d.text((76,y),l,font=font("Black",118),fill=c);y+=134
para(d,80,y+30,"How the student Market works, in 4 swipes.",font("Medium",44),SOFT,900)
x=80
for ic in ["book","lamp","shirt","ticket"]:
    rr(im,(x,1080,x+120,1200),32,CARD);put(im,icon(I[ic],76,PINK),x+22,1102);x+=140
d.text((1000,1140),"Swipe  →",font=font("SemiBold",38),fill=SOFT,anchor="rm")
im.save(out+"1.jpg",quality=93)
STEPS=[
 ("cam","Post it in a minute",PINK,"Add a photo, a title and a category.","Set a price, or tick Give away for free.",
   [("tag","Books, Electronics, Furniture, more"),("gift","Free stuff has its own filter")]),
 ("search","Find it fast",LILAC,"Search, pick a category, set a price.","Any price, up to 10, up to 50 and more.",
   [("book","Textbooks for your exact course"),("save","Save items for later")]),
 ("chat","Tap “I want it”",GREEN,"A private chat with the seller opens.","Agree on a time and a place on campus.",
   [("pin","Meet on campus, pay in person"),("inbox","All your deals in the Chats tab")]),
 ("cap","Students only",BLUE,"Every seller signed up with a uni email.","And you only see your own campus.",
   [("mail","No Gmail, no random accounts"),("pin","Buyers a walk away, not a drive")]),
]
for k,(ic,name,col,l1,l2,pts) in enumerate(STEPS):
    tc=LILAC if col==BLUE else col
    im=base(W,H,col);d=ImageDraw.Draw(im);head(im,d,f"{k+2}/{N}")
    rr(im,(80,232,276,428),48,CARD);put(im,icon(I[ic],124,tc),116,268)
    d.text((312,330),f"Step {k+1}" if k<3 else "Why it works",font=font("SemiBold",44),fill=MUTED,anchor="lm")
    yy=462
    for l in wrap(d,name,font("Black",96),920):
        d.text((76,yy),l,font=font("Black",96),fill=WHITE);yy+=108
    y=para(d,80,yy+30,l1,font("Bold",46),tc,920)
    para(d,80,y+6,l2,font("Medium",42),SOFT,920)
    y0=980
    for j,(pi,t) in enumerate(pts):
        yb=y0+j*128
        rr(im,(80,yb,1000,yb+108),32,CARD);put(im,icon(I[pi],56,tc),112,yb+26)
        d.text((196,yb+54),t,font=font("SemiBold",40),fill=WHITE,anchor="lm")
    im.save(f"{out}{k+2}.jpg",quality=93)
# CTA
im=base(W,H,PINK,.6);d=ImageDraw.Draw(im);head(im,d,f"{N}/{N}")
y=250
for l,c in [("Sell it.",WHITE),("Find it.",WHITE),("Pass it on.",PINK)]:d.text((78,y),l,font=font("Black",112),fill=c);y+=126
y=para(d,80,y+30,"What’s the first thing you’d sell? Tell us in the comments.",font("Medium",46),SOFT,900)
rr(im,(80,850,1000,1090),40,CARD)
d.text((128,900),"Students only. Your campus only.",font=font("Bold",48),fill=WHITE)
d.text((128,980),"Sign up with your uni email.",font=font("Medium",42),fill=SOFT)
rr(im,(80,1132,1000,1242),55,PINK);d.text((540,1187),"ubitalk.forum",font=font("Bold",50),fill=BG,anchor="mm")
im.save(f"{out}{N}.jpg",quality=93)
# story
W,H=1080,1920
im=base(W,H,GREEN,.5);d=ImageDraw.Draw(im);head(im,d,"Check-in, 2 January",80,200)
d.text((80,390),"Yesterday’s plan said:",font=font("SemiBold",50),fill=GREEN)
y=464
for l,c in [("2 Jan = open",WHITE),("the notes.",WHITE),("So… did you?",GREEN)]:
    d.text((76,y),l,font=font("Black",108),fill=c);y+=124
OPTS=[("1","Opened them and read a page. Hero."),("2","Opened, closed, felt productive"),("3","What notes?")]
yb=900
for n,t in OPTS:
    rr(im,(80,yb,1000,yb+150),40,CARD)
    rr(im,(112,yb+31,200,yb+119),28,GREEN);d.text((156,yb+75),n,font=font("Black",54),fill=BG,anchor="mm")
    ls=wrap(d,t,font("SemiBold",38),720)
    ty=yb+75-(len(ls)*50)//2
    for l in ls:d.text((236,ty),l,font=font("SemiBold",38),fill=WHITE);ty+=50
    yb+=176
put(im,icon(I["inbox"],96,GREEN),80,1500)
d.text((200,1514),"Reply 1, 2 or 3.",font=font("Black",54),fill=WHITE)
d.text((200,1590),"No judgement. Well, a little.",font=font("Medium",40),fill=SOFT)
im.save("stories/2027-01-02-notes-check-in.jpg",quality=93)
