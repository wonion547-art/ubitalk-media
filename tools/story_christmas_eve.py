"""Hot-take story: revising on Christmas Eve, campus chat bubbles. Run from repo root."""
import sys; sys.path.insert(0,"tools")
from reel_market_and_story import *
def bub(t,col,fg,f):
    w=int(f.getlength(t))+76
    b=rbox(w,96,44,col);ImageDraw.Draw(b).text((w/2,48),t,font=f,fill=fg,anchor="mm");return b
def story(out):
    im=base(LILAC,.5);head(im,"Campus chat");d=ImageDraw.Draw(im)
    d.text((80,390),"Hot take:",font=font("SemiBold",52),fill=LILAC)
    for i,(l,c) in enumerate([("Revising on",WHITE),("Christmas Eve",WHITE),("still counts",WHITE),("as festive.",LILAC)]):
        d.text((76,466+i*118),l,font=font("Black",106),fill=c)
    put(im,rbox(920,560,52,CARD),80,982)
    d.text((136,1026),"Tonight, 23:14",font=font("SemiBold",36),fill=MUTED)
    f=font("SemiBold",42)
    msgs=[("anyone else revising tonight?",BUB,WHITE,"L"),("notes + cookies. it’s festive",LILAC,BG,"R"),("same. send me your summary",BUB,WHITE,"L"),("only if you bring cookies",LILAC,BG,"R")]
    y=1090
    for t,c,fg,side in msgs:
        b=bub(t,c,fg,f);x=136 if side=="L" else 944-b.width
        put(im,b,x,y);y+=112
    d.text((540,1636),"Agree or disagree?",font=font("Black",68),fill=WHITE,anchor="mm")
    d.text((540,1712),"DM us your Christmas Eve plan.",font=font("Medium",42),fill=SOFT,anchor="mm")
    im.save(out,quality=93)
if __name__=="__main__": story("stories/2026-12-24-christmas-eve-revising.jpg")
