"""Hot take story, 1 Jan 2027: day 1 is a rest day; mini plan card. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
def story(out):
    im=base(LILAC,.5);head(im,"Hot take, 1 January");d=ImageDraw.Draw(im)
    d.text((80,390),"Happy 2027.",font=font("SemiBold",52),fill=LILAC)
    for i,(l,c) in enumerate([("Day 1 of the",WHITE),("year is a",WHITE),("rest day.",LILAC)]):
        d.text((76,466+i*118),l,font=font("Black",106),fill=c)
    put(im,rbox(920,500,52,CARD),80,880)
    d.text((136,924),"The plan (totally realistic)",font=font("SemiBold",36),fill=MUTED)
    rows=[("1 Jan","rest. no notes.",True),("2 Jan","open the notes",False),("3 Jan","actually read them",False)]
    y=1000
    for day,t,done in rows:
        c=GREEN if done else MUTED
        d.rounded_rectangle((136,y,196,y+60),radius=14,outline=c,width=5)
        if done: d.line([(150,y+31),(162,y+44),(183,y+16)],fill=GREEN,width=7)
        d.text((230,y+30),day,font=font("Black",46),fill=WHITE,anchor="lm")
        d.text((420,y+30),t,font=font("Medium",44),fill=SOFT if not done else GREEN,anchor="lm")
        y+=130
    d.text((540,1540),"Agree or nope?",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1616),"Reply to this story with agree or nope.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__": story("stories/2027-01-01-rest-day-hot-take.jpg")
