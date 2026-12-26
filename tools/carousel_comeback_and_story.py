"""Carousel 'Exams in January. Don't panic.' (4-step comeback plan with app features) + 'when do you open your notes again' story. Run from repo root."""
src=open("tools/carousel_types_and_story.py").read().split("W,H=1080,1350")[0]
exec(src)
I.update(
 cal='<rect x="12" y="18" width="72" height="66" rx="10"/><path d="M12 38 H84 M32 10 V26 M64 10 V26"/><rect x="26" y="50" width="14" height="12" rx="3" fill="COL"/><rect x="56" y="50" width="14" height="12" rx="3" fill="COL"/>',
 chat='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M30 38 H66 M30 50 H54"/>',
 people='<circle cx="34" cy="32" r="13"/><circle cx="66" cy="36" r="11"/><path d="M8 82 C8 62 20 52 34 52 C48 52 60 62 60 82"/><path d="M62 54 C76 54 88 62 88 80"/>',
 book='<path d="M22 14 H70 a6 6 0 0 1 6 6 V72 H28 a6 6 0 0 0 -6 6 Z" fill="COL"/><path d="M22 78 a6 6 0 0 0 6 6 H76 V72"/><path d="M22 14 V78"/>',
 pin='<path d="M48 88 C28 64 18 50 18 38 a30 30 0 0 1 60 0 C78 50 68 64 48 88 Z"/><circle cx="48" cy="38" r="10" fill="COL"/>',
 mask='<circle cx="48" cy="36" r="18"/><path d="M14 86 C14 66 30 58 48 58 C66 58 82 66 82 86"/>',
 poll='<path d="M16 82 H80"/><rect x="22" y="50" width="12" height="28" rx="4" fill="COL"/><rect x="42" y="22" width="12" height="56" rx="4" fill="COL"/><rect x="62" y="38" width="12" height="40" rx="4" fill="COL"/>',
 tag='<path d="M14 14 H50 L84 48 L48 84 L14 50 Z"/><circle cx="32" cy="32" r="6" fill="COL"/>',
 cap='<path d="M8 38 L48 20 L88 38 L48 56 Z" fill="COL"/><path d="M24 46 V66 C24 74 72 74 72 66 V46"/><path d="M84 40 V62"/>',
 inbox='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M48 30 V52 M38 42 L48 52 L58 42"/>')
W,H=1080,1350
out="posts/2026-12/2026-12-26-comeback-"
N=6
im=base(W,H,LILAC,.6);d=ImageDraw.Draw(im);head(im,d,f"1/{N}")
d.text((80,270),"THE WEEK AFTER CHRISTMAS",font=font("Bold",36),fill=LILAC)
y=330
for l,c in [("Exams in",WHITE),("January.",WHITE),("Don’t",LILAC),("panic.",LILAC)]:
    d.text((76,y),l,font=font("Black",128),fill=c);y+=142
para(d,80,y+30,"A 4-step comeback plan for when the holiday food runs out.",font("Medium",44),SOFT,900)
x=80
for ic,c in [("cal",GREEN),("chat",LILAC),("people",BLUE),("book",PINK)]:
    rr(im,(x,1080,x+120,1200),32,CARD);put(im,icon(I[ic],76,LILAC if c==BLUE else c),x+22,1102);x+=140
d.text((1000,1140),"Swipe  →",font=font("SemiBold",38),fill=SOFT,anchor="rm")
im.save(out+"1.jpg",quality=93)
STEPS=[
 ("cal","Write down every exam date",GREEN,"One list: dates, times, rooms.","A surprise exam is the worst kind of surprise.",
   [("pin","Put it where you’ll see it daily"),("cal","Start with the closest one")]),
 ("chat","Ask the campus chat",LILAC,"Missed a lecture? Lost the slides?","Ask anonymously. Someone on your campus knows.",
   [("mask","No name, no awkward moment"),("pin","Only your campus sees it")]),
 ("people","Join a study group",BLUE,"Find one for your course.","Or start one: Open, Approval or Invite-only.",
   [("poll","Group chat, polls and tags"),("people","Revise with people, not alone")]),
 ("book","Grab a used textbook",PINK,"Someone has the book you need.","Find it in the student Market.",
   [("cap","Sold by students on your campus"),("tag","Done with yours? Sell it there")]),
]
for k,(ic,name,col,l1,l2,pts) in enumerate(STEPS):
    tc=LILAC if col==BLUE else col
    im=base(W,H,col);d=ImageDraw.Draw(im);head(im,d,f"{k+2}/{N}")
    rr(im,(80,232,276,428),48,CARD);put(im,icon(I[ic],124,tc),116,268)
    d.text((312,330),f"Step {k+1}",font=font("SemiBold",44),fill=MUTED,anchor="lm")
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
im=base(W,H,GREEN,.6);d=ImageDraw.Draw(im);head(im,d,f"{N}/{N}")
y=280
for l,c in [("Back to it.",WHITE),("Not alone.",GREEN)]:d.text((78,y),l,font=font("Black",120),fill=c);y+=136
y=para(d,80,y+36,"What’s your first exam in January? Tell us in the comments.",font("Medium",46),SOFT,900)
rr(im,(80,850,1000,1090),40,CARD)
d.text((128,900),"Students only. Your campus only.",font=font("Bold",48),fill=WHITE)
d.text((128,980),"Sign up with your uni email.",font=font("Medium",42),fill=SOFT)
rr(im,(80,1132,1000,1242),55,GREEN);d.text((540,1187),"ubitalk.forum",font=font("Bold",50),fill=BG,anchor="mm")
im.save(f"{out}{N}.jpg",quality=93)
# story
W,H=1080,1920
im=base(W,H,PINK,.5);d=ImageDraw.Draw(im);head(im,d,None,80,200)
d.text((80,390),"Be honest",font=font("SemiBold",50),fill=PINK)
y=464
for l,c in [("When do you",WHITE),("open your",WHITE),("notes again?",PINK)]:
    d.text((76,y),l,font=font("Black",112),fill=c);y+=128
OPTS=[("1","Today. It’s Boxing Day, I’m a machine"),("2","After New Year’s, like a normal person"),("3","The night before. Tradition.")]
yb=900
for n,t in OPTS:
    rr(im,(80,yb,1000,yb+150),40,CARD)
    rr(im,(112,yb+31,200,yb+119),28,PINK);d.text((156,yb+75),n,font=font("Black",54),fill=BG,anchor="mm")
    ls=wrap(d,t,font("SemiBold",38),720)
    ty=yb+75-(len(ls)*50)//2
    for l in ls:d.text((236,ty),l,font=font("SemiBold",38),fill=WHITE);ty+=50
    yb+=176
put(im,icon(I["inbox"],96,PINK),80,1500)
d.text((200,1514),"DM us 1, 2 or 3.",font=font("Black",54),fill=WHITE)
d.text((200,1590),"We may share the results,",font=font("Medium",40),fill=SOFT)
d.text((200,1640),"anonymously.",font=font("Medium",40),fill=SOFT)
im.save("stories/2026-12-26-notes-again.jpg",quality=93)
