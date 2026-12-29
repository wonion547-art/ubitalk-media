"""This-or-that story: Cyprus flat in winter, heater on vs three hoodies. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from story_resolution_this_or_that import option, ImageDraw, base, head, font, LILAC, GREEN, PINK, WHITE, SOFT, MUTED
HEATER='<rect x="16" y="26" width="64" height="44" rx="8" fill="COL"/><g stroke="DARK" stroke-width="5"><path d="M32 36 V60 M48 36 V60 M64 36 V60"/></g><path d="M24 70 V80 M72 70 V80"/><path d="M34 10 q6 6 0 12 M48 8 q6 6 0 12 M62 10 q6 6 0 12"/>'
HOODIE='<path d="M30 20 Q48 6 66 20 L84 34 L76 50 L68 44 V86 H28 V44 L20 50 L12 34 Z" fill="COL"/><g stroke="DARK" stroke-width="5"><path d="M36 22 Q48 40 60 22"/><path d="M38 64 H58 V78 H38 Z"/></g>'
def story(out):
    im=base(PINK,.5);head(im,"Winter in Cyprus");d=ImageDraw.Draw(im)
    d.text((80,380),"This or that:",font=font("SemiBold",52),fill=PINK)
    for i,l in enumerate(["Your flat","in December."]):d.text((76,452+i*124),l,font=font("Black",112),fill=WHITE)
    d.text((80,722),"Somehow colder inside than outside.",font=font("Medium",44),fill=SOFT)
    option(im,830,"1",GREEN,HEATER,"Heater on all day","and pray for the bill","the warm option")
    d.text((540,1205),"or",font=font("Black",56),fill=MUTED,anchor="mm")
    option(im,1260,"2",LILAC,HOODIE,"Three hoodies","and a blanket","the budget option")
    d.text((540,1680),"DM us 1 or 2",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1752),"No judgement. We’re in two hoodies.",font=font("Medium",40),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__": story("stories/2026-12-29-winter-flat-this-or-that.jpg")
