"""Hot-take story: group projects, 'who did the work' bars. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
def story(out):
    im=base(PINK,.5);head(im);d=ImageDraw.Draw(im)
    d.text((80,380),"Hot take:",font=font("SemiBold",52),fill=PINK)
    for i,(l,c) in enumerate([("Group projects",WHITE),("are solo projects",WHITE),("with witnesses.",PINK)]):
        d.text((76,456+i*122),l,font=font("Black",108),fill=c)
    put(im,rbox(920,596,52,CARD),80,870)
    d.text((136,916),"Who did the work",font=font("Bold",46),fill=WHITE)
    rows=[("You, at 3am",1.0,PINK),("“I’ll do the title slide”",.12,LILAC),("“Looks good to me!”",.05,LILAC),("The one who vanished",0,LILAC)]
    y=1000
    for t,v,c in rows:
        d.text((136,y),t,font=font("SemiBold",42),fill=SOFT)
        put(im,rbox(808,28,14,BUB),136,y+62)
        if v: put(im,rbox(max(28,int(808*v)),28,14,c),136,y+62)
        y+=112
    d.text((540,1546),"Agree or disagree?",font=font("Black",68),fill=WHITE,anchor="mm")
    d.text((540,1620),"Reply and tell us which one you are.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
story("stories/2026-12-17-group-projects.jpg")
