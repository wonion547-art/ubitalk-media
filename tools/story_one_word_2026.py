"""Question story: your 2026 at uni in one word, anon campus chat bubbles. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
from story_christmas_eve import bub
def story(out):
    im=base(GREEN,.5);head(im,"Last question of 2026");d=ImageDraw.Draw(im)
    d.text((80,390),"Quick question:",font=font("SemiBold",52),fill=GREEN)
    for i,(l,c) in enumerate([("Your 2026",WHITE),("at uni in",WHITE),("one word.",GREEN)]):
        d.text((76,466+i*118),l,font=font("Black",106),fill=c)
    put(im,rbox(920,640,52,CARD),80,880)
    d.text((136,924),"Campus chat, anonymous",font=font("SemiBold",36),fill=MUTED)
    f=font("SemiBold",44)
    msgs=[("chaotic",BUB,WHITE,"L"),("caffeinated",LILAC,BG,"R"),("survived. barely",BUB,WHITE,"L"),("group-projected",LILAC,BG,"R"),("ask me after exams",BUB,WHITE,"L")]
    y=990
    for t,c,fg,side in msgs:
        b=bub(t,c,fg,f);x=136 if side=="L" else 944-b.width
        put(im,b,x,y);y+=104
    d.text((540,1626),"What’s yours?",font=font("Black",72),fill=WHITE,anchor="mm")
    d.text((540,1702),"Reply to this story with one word.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__": story("stories/2026-12-30-one-word-2026.jpg")
