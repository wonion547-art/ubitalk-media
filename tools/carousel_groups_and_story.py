"""Carousel 'Groups on UbiTalk, explained' (Open / Approval / Invite only / inside a group) + exam-tip story. Run from repo root."""
src=open("tools/carousel_types_and_story.py").read().split("W,H=1080,1350")[0]
exec(src)
I.update(
 door='<rect x="22" y="10" width="44" height="76" rx="4"/><path d="M66 18 L80 24 V80 L66 86"/><circle cx="56" cy="50" r="4" fill="COL"/>',
 hand='<circle cx="38" cy="30" r="15"/><path d="M10 84 C10 64 20 54 38 54 C46 54 52 56 56 60"/><path d="M58 72 L68 82 L88 60" stroke-width="7"/>',
 lock='<rect x="18" y="42" width="60" height="44" rx="10" fill="COL"/><path d="M30 42 V30 a18 18 0 0 1 36 0 V42"/>',
 poll='<path d="M16 82 H80"/><rect x="22" y="50" width="12" height="28" rx="4" fill="COL"/><rect x="42" y="22" width="12" height="56" rx="4" fill="COL"/><rect x="62" y="38" width="12" height="40" rx="4" fill="COL"/>',
 tag='<path d="M14 14 H50 L84 48 L48 84 L14 50 Z"/><circle cx="32" cy="32" r="6" fill="COL"/>',
 shield='<path d="M48 10 L80 22 V46 C80 66 66 80 48 88 C30 80 16 66 16 46 V22 Z"/><path d="M34 48 L44 58 L62 38"/>',
 chat='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M30 38 H66 M30 50 H54"/>',
 bulb='<path d="M34 62 C24 54 20 44 20 38 a28 28 0 0 1 56 0 C76 44 72 54 62 62 V72 H34 Z"/><path d="M38 84 H58"/>')
W,H=1080,1350
out="posts/2026-12/2026-12-19-groups-"
N=6
def chip(d,im,x,y,t,col):
    f=font("SemiBold",36);w=int(d.textlength(t,font=f))+64
    rr(im,(x,y,x+w,y+72),36,(37,43,78));rr(im,(x+24,y+28,x+40,y+44),8,col)
    d.text((x+52,y+36),t,font=f,fill=WHITE,anchor="lm");return x+w+16
# 1 hook
im=base(W,H,GREEN,.6);d=ImageDraw.Draw(im);head(im,d,f"1/{N}")
d.text((80,270),"GROUPS, EXPLAINED",font=font("Bold",36),fill=GREEN)
y=330
for l,c in [("Find your",WHITE),("people.",WHITE),("Not just your",GREEN),("classmates.",GREEN)]:
    d.text((76,y),l,font=font("Black",122),fill=c);y+=136
y=para(d,80,y+30,"Study crews, hiking plans, flat chats. Three kinds of groups, one campus.",font("Medium",44),SOFT,900)
x=80
for t,c in [("Open",GREEN),("Approval",LILAC),("Invite only",PINK)]:x=chip(d,im,x,1090,t,c)
d.text((80,1222),"Swipe to pick yours  →",font=font("SemiBold",38),fill=SOFT)
im.save(out+"1.jpg",quality=93)
# 2-4 modes
MODES=[
 ("door","Open",GREEN,"Anyone at your uni can join and read.","Tap Join and you’re in.",["Sunday hiking crew","Late-night gamers","Beach volleyball"]),
 ("hand","Approval",LILAC,"You ask. An admin says yes.","Only members can read the chat.",["Finals study squad","Flatmate hunt","Course rep chat"]),
 ("lock","Invite only",PINK,"Only people with the link get in.","Hidden from search. Links expire.",["Your flat","Surprise party plans","Your project team"]),
]
for k,(ic,name,col,l1,l2,ideas) in enumerate(MODES):
    im=base(W,H,col);d=ImageDraw.Draw(im);head(im,d,f"{k+2}/{N}")
    rr(im,(80,232,276,428),48,CARD);put(im,icon(I[ic],124,col),116,268)
    d.text((312,330),"Mode",font=font("SemiBold",44),fill=MUTED,anchor="lm")
    d.text((76,462),name,font=font("Black",116),fill=WHITE)
    y=para(d,80,620,l1,font("Bold",50),col,920)
    para(d,80,y+6,l2,font("Medium",44),SOFT,920)
    rr(im,(80,860,1000,1210),40,CARD)
    d.text((128,910),"Good for",font=font("SemiBold",36),fill=MUTED)
    for j,t in enumerate(ideas):
        yy=1006+j*70
        rr(im,(128,yy-11,150,yy+11),11,col);d.text((176,yy),t,font=font("SemiBold",44),fill=WHITE,anchor="lm")
    im.save(f"{out}{k+2}.jpg",quality=93)
# 5 inside a group
im=base(W,H,LILAC);d=ImageDraw.Draw(im);head(im,d,f"5/{N}")
y=250
for l,c in [("Inside",WHITE),("every group",LILAC)]:d.text((76,y),l,font=font("Black",116),fill=c);y+=132
FEAT=[("chat","Group chat","Your group, your campus only.",LILAC),("poll","Polls","Pick the study night in one tap.",GREEN),
      ("tag","Interest tags","So the right people find you.",PINK),("shield","Moderators","Pin, delete and keep it chill.",LILAC)]
y=560
for ic,t,s,c in FEAT:
    rr(im,(80,y,1000,y+152),36,CARD);rr(im,(108,y+26,208,y+126),28,(37,43,78));put(im,icon(I[ic],64,c),126,y+44)
    d.text((240,y+46),t,font=font("Bold",46),fill=WHITE,anchor="lm");d.text((240,y+104),s,font=font("Medium",36),fill=SOFT,anchor="lm")
    y+=172
im.save(f"{out}5.jpg",quality=93)
# 6 CTA
im=base(W,H,GREEN,.6);d=ImageDraw.Draw(im);head(im,d,f"{N}/{N}")
y=290
for l,c in [("What group",WHITE),("would you start?",GREEN)]:d.text((78,y),l,font=font("Black",112),fill=c);y+=130
y=para(d,80,y+36,"Drop the name in the comments. Best idea gets a shoutout in our stories.",font("Medium",46),SOFT,900)
rr(im,(80,850,1000,1090),40,CARD)
d.text((128,900),"Start yours in the Groups tab.",font=font("Bold",50),fill=WHITE)
d.text((128,980),"Tap +, name it, pick a mode.",font=font("Medium",42),fill=SOFT)
rr(im,(80,1132,1000,1242),55,GREEN);d.text((540,1187),"ubitalk.forum",font=font("Bold",50),fill=BG,anchor="mm")
im.save(f"{out}{N}.jpg",quality=93)
# story: quick tip
W,H=1080,1920
im=base(W,H,GREEN,.55);d=ImageDraw.Draw(im);head(im,d,None,80,200)
d.text((80,390),"Quick tip: exam week",font=font("SemiBold",50),fill=GREEN)
for i,(l,c) in enumerate([("Don’t revise",WHITE),("alone tonight.",GREEN)]):d.text((76,464+i*128),l,font=font("Black",112),fill=c)
para(d,80,746,"Post it in your campus chat. Someone on your course is stuck on the same chapter.",font("Medium",44),SOFT,920)
rr(im,(80,980,1000,1340),48,CARD)
d.text((128,1026),"anon · campus chat",font=font("Medium",32),fill=MUTED)
f=font("SemiBold",44)
rr(im,(128,1086,952,1196),40,(37,43,78));d.text((168,1141),"anyone revising stats tonight?",font=f,fill=WHITE,anchor="lm")
rr(im,(400,1216,952,1306),40,BLUE);d.text((440,1261),"me. library, 2nd floor?",font=font("SemiBold",40),fill=WHITE,anchor="lm")
put(im,icon(I["bulb"],96,GREEN),80,1420)
d.text((200,1440),"What’s your best exam tip?",font=font("Black",54),fill=WHITE)
d.text((200,1516),"DM us. We’ll share the best ones,",font=font("Medium",40),fill=SOFT)
d.text((200,1566),"anonymously.",font=font("Medium",40),fill=SOFT)
im.save("stories/2026-12-19-exam-tip.jpg",quality=93)
