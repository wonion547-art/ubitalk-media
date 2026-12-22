"""Carousel 'Anonymous doesn't mean anything goes' (safety) + story 'What is your campus missing?'. Run from repo root."""
src=open("tools/carousel_types_and_story.py").read().split("W,H=1080,1350")[0]
exec(src)
I.update(
 cap='<path d="M8 38 L48 20 L88 38 L48 56 Z" fill="COL"/><path d="M24 46 V66 C24 74 72 74 72 66 V46"/><path d="M84 40 V62"/>',
 mail='<rect x="12" y="22" width="72" height="54" rx="8"/><path d="M14 26 L48 52 L82 26"/>',
 flag='<path d="M22 88 V12"/><path d="M22 16 H74 L64 32 L74 48 H22" fill="COL"/>',
 shield='<path d="M48 10 L80 22 V46 C80 66 66 80 48 88 C30 80 16 66 16 46 V22 Z"/><path d="M34 48 L44 58 L62 38"/>',
 ban='<circle cx="48" cy="48" r="34"/><path d="M24 24 L72 72"/>',
 inbox='<path d="M14 20 H82 V64 H44 L26 80 V64 H14 Z"/><path d="M48 30 V52 M38 42 L48 52 L58 42"/>',
 pin='<path d="M48 88 C28 64 18 50 18 38 a30 30 0 0 1 60 0 C78 50 68 64 48 88 Z"/><circle cx="48" cy="38" r="10" fill="COL"/>')
W,H=1080,1350
out="posts/2026-12/2026-12-22-safety-"
N=6
# 1 hook
im=base(W,H,GREEN,.6);d=ImageDraw.Draw(im);head(im,d,f"1/{N}")
d.text((80,270),"SAFETY, EXPLAINED",font=font("Bold",36),fill=GREEN)
y=330
for l,c in [("Anonymous",WHITE),("doesn’t mean",WHITE),("anything",GREEN),("goes.",GREEN)]:
    d.text((76,y),l,font=font("Black",122),fill=c);y+=136
para(d,80,y+30,"No names on UbiTalk. Still plenty of rules. Here’s what keeps it safe.",font("Medium",44),SOFT,900)
put(im,icon(I["shield"],120,GREEN,"#0E1020"),880,1110)
d.text((80,1222),"Swipe  →",font=font("SemiBold",38),fill=SOFT)
im.save(out+"1.jpg",quality=93)
# 2-5 rules
RULES=[
 ("cap","Only real students",GREEN,"You join with your university email.","Gmail and other personal emails don’t get in.",
   [("pin","You only see your own campus"),("mail","No real names needed")]),
 ("inbox","DMs start as requests",LILAC,"A stranger’s first message is a request.","One message, no files. You accept or decline.",
   [("ban","Decline and they can’t keep writing"),("inbox","Delete a chat for both of you")]),
 ("flag","Report it, we look at it",BLUE,"Tap a message, choose Report.","A moderator takes a look.",
   [("shield","Messages can be removed"),("ban","Accounts can be suspended")]),
 ("ban","Block anyone",PINK,"Block someone and they’re gone.","In Love mode too, plus Unmatch to close the chat.",
   [("flag","No reason needed"),("shield","Your call, always")]),
]
for k,(ic,name,col,l1,l2,pts) in enumerate(RULES):
    tc=LILAC if col==BLUE else col
    im=base(W,H,col);d=ImageDraw.Draw(im);head(im,d,f"{k+2}/{N}")
    rr(im,(80,232,276,428),48,CARD);put(im,icon(I[ic],124,tc),116,268)
    d.text((312,330),f"Rule {k+1}",font=font("SemiBold",44),fill=MUTED,anchor="lm")
    yy=462
    for l in wrap(d,name,font("Black",100),920):
        d.text((76,yy),l,font=font("Black",100),fill=WHITE);yy+=112
    y=para(d,80,yy+30,l1,font("Bold",48),tc,920)
    para(d,80,y+6,l2,font("Medium",42),SOFT,920)
    y0=980
    for j,(pi,t) in enumerate(pts):
        yb=y0+j*128
        rr(im,(80,yb,1000,yb+108),32,CARD);put(im,icon(I[pi],56,tc),112,yb+26)
        d.text((196,yb+54),t,font=font("SemiBold",40),fill=WHITE,anchor="lm")
    im.save(f"{out}{k+2}.jpg",quality=93)
# 6 CTA
im=base(W,H,GREEN,.6);d=ImageDraw.Draw(im);head(im,d,f"{N}/{N}")
y=280
for l,c in [("No names.",WHITE),("Real rules.",GREEN)]:d.text((78,y),l,font=font("Black",120),fill=c);y+=136
y=para(d,80,y+36,"What makes an anonymous app feel safe to you? Tell us in the comments.",font("Medium",46),SOFT,900)
rr(im,(80,850,1000,1090),40,CARD)
d.text((128,900),"Students only. Your campus only.",font=font("Bold",48),fill=WHITE)
d.text((128,980),"Sign up with your uni email.",font=font("Medium",42),fill=SOFT)
rr(im,(80,1132,1000,1242),55,GREEN);d.text((540,1187),"ubitalk.forum",font=font("Bold",50),fill=BG,anchor="mm")
im.save(f"{out}{N}.jpg",quality=93)
# story: what is your campus missing
W,H=1080,1920
im=base(W,H,LILAC,.55);d=ImageDraw.Draw(im);head(im,d,None,80,200)
d.text((80,390),"Quick question",font=font("SemiBold",50),fill=LILAC)
y=464
for l,c in [("What’s your",WHITE),("campus",LILAC),("missing?",LILAC)]:
    d.text((76,y),l,font=font("Black",118),fill=c);y+=134
rr(im,(80,900,1000,1420),48,CARD)
d.text((128,946),"anon · campus chat",font=font("Medium",32),fill=MUTED)
f=font("SemiBold",42)
bub=[("a 24/7 study room",(37,43,78),128),("a microwave that’s free at 1pm",(37,43,78),128),("people to play football with",BLUE,None),("a sunrise hiking crew",(37,43,78),128)]
yb=1006
for t,c,x in bub:
    w=int(d.textlength(t,font=f))+80
    x0=x if x else 952-w
    rr(im,(x0,yb,x0+w,yb+90),40,c);d.text((x0+40,yb+45),t,font=f,fill=WHITE,anchor="lm");yb+=104
put(im,icon(I["inbox"],96,LILAC),80,1500)
d.text((200,1514),"DM us your answer.",font=font("Black",54),fill=WHITE)
d.text((200,1590),"We may share the best ones,",font=font("Medium",40),fill=SOFT)
d.text((200,1640),"anonymously.",font=font("Medium",40),fill=SOFT)
im.save("stories/2026-12-22-campus-missing.jpg",quality=93)
