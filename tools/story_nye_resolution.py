"""NYE story (reuse of unpublished 27 Dec): 2027 resolution this or that. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
ALARM='<circle cx="48" cy="54" r="30" fill="COL"/><path d="M18 22 L30 12 M78 22 L66 12 M30 82 L22 90 M66 82 L74 90"/><g stroke="DARK" stroke-width="6"><path d="M48 36 V54 L60 62"/></g>'
MOON='<path d="M64 14 A36 36 0 1 0 84 62 A28 28 0 0 1 64 14 Z" fill="COL"/><path d="M70 22 V30 M66 26 H74 M84 38 V44 M81 41 H87"/>'
def option(im,y,num,col,ic,l1,l2,note):
    d=ImageDraw.Draw(im)
    put(im,rbox(920,330,48,CARD),80,y)
    put(im,rbox(92,92,46,col),124,y+40);d.text((170,y+86),num,font=font("Black",56),fill=BG,anchor="mm")
    put(im,icon(ic,150,col,6),810,y+40)
    d.text((124,y+156),l1,font=font("Black",62),fill=WHITE)
    d.text((124,y+228),l2,font=font("Black",62),fill=col)
    d.text((240,y+86),note,font=font("SemiBold",36),fill=MUTED,anchor="lm")
def story(out):
    im=base(LILAC,.5);head(im,"New Year’s Eve");d=ImageDraw.Draw(im)
    d.text((80,380),"This or that:",font=font("SemiBold",52),fill=LILAC)
    for i,l in enumerate(["One 2027","resolution."]):d.text((76,452+i*124),l,font=font("Black",112),fill=WHITE)
    d.text((80,722),"You can only keep one.",font=font("Medium",46),fill=SOFT)
    option(im,830,"1",GREEN,ALARM,"Actually show up","to 8am lectures","the hero option")
    d.text((540,1205),"or",font=font("Black",56),fill=MUTED,anchor="mm")
    option(im,1260,"2",PINK,MOON,"Actually sleep","before 2am","the healthy option")
    d.text((540,1680),"Reply 1 or 2",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1752),"We won’t check if you keep it.",font=font("Medium",40),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
story("stories/2026-12-31-nye-resolution-this-or-that.jpg")
