"""Story 'Sunday question: library crush' (Love mode). Run from repo root."""
src=open("tools/carousel_types_and_story.py").read().split("W,H=1080,1350")[0]
exec(src)
I.update(
 heart='<path d="M48 82 C20 62 10 48 10 34 a19 19 0 0 1 38 -6 a19 19 0 0 1 38 6 C86 48 76 62 48 82 Z" fill="COL"/>',
 mask='<circle cx="48" cy="36" r="18"/><path d="M14 86 C14 64 28 56 48 56 C68 56 82 64 82 86"/><path d="M36 34 H60" stroke-width="7"/>')
W,H=1080,1920
im=base(W,H,PINK,.55);d=ImageDraw.Draw(im);head(im,d,None,80,200)
d.text((80,390),"Sunday question",font=font("SemiBold",50),fill=PINK)
y=464
for l,c in [("Ever had a",WHITE),("library crush",PINK),("you never",WHITE),("talked to?",WHITE)]:
    d.text((76,y),l,font=font("Black",112),fill=c);y+=128
# Love mode card
rr(im,(80,1010,1000,1430),48,CARD)
d.text((128,1056),"anon · Love mode",font=font("Medium",32),fill=MUTED)
for k,(x,col) in enumerate([(128,LILAC),(592,PINK)]):
    rr(im,(x,1110,x+360,1270),36,(37,43,78))
    put(im,icon(I["mask"],76,col,"#252B4E"),x+26,1152)
    d.text((x+120,1162),"Someone",font=font("Bold",40),fill=WHITE)
    d.text((x+120,1214),"on your campus",font=font("Medium",28),fill=MUTED)
put(im,icon(I["heart"],64,PINK,"#1A1E35"),508,1158)
d.text((128,1300),"Like anonymously.",font=font("SemiBold",40),fill=SOFT)
d.text((128,1352),"Names show only if it’s mutual.",font=font("SemiBold",40),fill=SOFT)
put(im,icon(I["heart"],96,PINK),80,1500)
d.text((200,1514),"DM us: yes or no.",font=font("Black",54),fill=WHITE)
d.text((200,1590),"Brave ones: tell us the story.",font=font("Medium",40),fill=SOFT)
d.text((200,1640),"We’ll never share your name.",font=font("Medium",40),fill=SOFT)
im.save("stories/2026-12-20-library-crush.jpg",quality=93)
