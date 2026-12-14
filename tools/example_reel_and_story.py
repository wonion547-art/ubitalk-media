import os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)
EMOJI = None

BG = (14, 16, 32); CARD = (26, 30, 53); BLUE = (52, 66, 217)
LILAC = (133, 144, 255); PINK = (255, 111, 140); GREEN = (95, 211, 154)
WHITE = (255, 255, 255); MUTED = (154, 160, 196)
LOGO = Image.open("tools/brand/logo.png").convert("RGBA")


def bg(glow=LILAC):
    im = Image.new("RGB", (W, H), BG)
    g = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(g)
    d.ellipse((W - 700, -300, W + 300, 700), fill=glow)
    d.ellipse((-400, H - 600, 400, H + 300), fill=BLUE)
    return Image.blend(im, g.filter(ImageFilter.GaussianBlur(240)), 0.5)


def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines


MSGS = [
    ("anon · 2nd year", "who else thinks 8am lectures should be illegal", LILAC),
    ("anon · CS", "the prof literally reads the slides word for word", GREEN),
    ("anon · 1st year", "is the library 3rd floor the only warm place on campus??", PINK),
    ("anon · business", "someone left a blue hoodie in B201. it's mine now", LILAC),
]

BASE = bg()
dB = ImageDraw.Draw(BASE)
BASE.paste(LOGO.resize((80, 80)), (70, 110), LOGO.resize((80, 80)))
dB.text((170, 128), "Campus chat", font=font("Bold", 40), fill=WHITE)
dB.text((W - 70, 136), "● 214 online", font=font("SemiBold", 30), fill=GREEN, anchor="ra")

HOOK = ["What students say", "when nobody knows", "it's them 👀".replace(" 👀", "")]

# precompute bubble images
fm, fs = font("SemiBold", 44), font("Medium", 28)
bubbles = []
tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
for who, txt, col in MSGS:
    lines = wrap(tmp, txt, fm, 760)
    bh = 70 + len(lines) * 58 + 30
    b = Image.new("RGBA", (880, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, 880, bh), radius=40, fill=CARD + (255,))
    d.ellipse((36, 30, 58, 52), fill=col)
    d.text((72, 26), who, font=fs, fill=MUTED)
    y = 78
    for ln in lines: d.text((40, y), ln, font=fm, fill=WHITE); y += 58
    bubbles.append(b)

out = "/home/claude/ig/frames"; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

total = int(FPS * 11)
for i in range(total):
    t = i / FPS
    if t < 9:
        im = BASE.copy(); d = ImageDraw.Draw(im)
        a = ease(t / 0.5)
        hook_y = 300
        for k, ln in enumerate(["What students say", "when nobody", "knows it's them"]):
            col = LILAC if k == 2 else WHITE
            d.text((70, hook_y + k * 100 + int((1 - a) * 40)), ln, font=font("Black", 88),
                   fill=tuple(int(BG[j] + (col[j] - BG[j]) * a) for j in range(3)))
        y = 680
        for n, b in enumerate(bubbles):
            start = 1.2 + n * 1.7
            p = ease((t - start) / 0.45)
            if p <= 0: break
            x = 70 + int((1 - p) * 120)
            layer = b.copy(); layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
            im.paste(layer, (x, y), layer)
            y += b.size[1] + 34
    else:
        p = ease((t - 9) / 0.5)
        im = bg(PINK); d = ImageDraw.Draw(im)
        L = LOGO.resize((220, 220)); im.paste(L, ((W - 220) // 2, 560), L)
        d.text((W // 2, 860), "ubitalk", font=font("Black", 110), fill=WHITE, anchor="mt")
        d.text((W // 2, 1010), "Anonymous. Students only.", font=font("SemiBold", 48), fill=(220, 223, 245), anchor="mt")
        d.rounded_rectangle((W // 2 - 330, 1120, W // 2 + 330, 1220), radius=50, fill=LILAC)
        d.text((W // 2, 1170), "ubitalk.netlify.app", font=font("Bold", 46), fill=BG, anchor="mm")
        if p < 1: im = Image.blend(Image.new("RGB", (W, H), BG), im, p)
    im.save(f"{out}/{i:04d}.png")

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{out}/%04d.png",
                "-f", "lavfi", "-t", str(total / FPS), "-i", "anullsrc=r=44100:cl=stereo",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-shortest", "-movflags", "+faststart", "/home/claude/ig/reel1.mp4"], check=True)
BASE_FRAME = Image.open(f"{out}/{int(FPS*8.5):04d}.png").convert("RGB"); BASE_FRAME.save("/home/claude/ig/reel1_cover.jpg", quality=90)

# Story
im = bg(GREEN); d = ImageDraw.Draw(im)
im.paste(LOGO.resize((80, 80)), (70, 110), LOGO.resize((80, 80)))
d.text((170, 128), "ubitalk", font=font("Bold", 40), fill=WHITE)
d.text((70, 520), "Be honest:", font=font("SemiBold", 56), fill=GREEN)
y = 610
for ln in ["where's the", "best place to", "nap on campus?"]:
    d.text((70, y), ln, font=font("Black", 108), fill=WHITE); y += 125
d.rounded_rectangle((70, y + 60, W - 70, y + 260), radius=40, fill=CARD)
d.text((W // 2, y + 160), "Reply to this story 💬".replace(" 💬", " ↓"), font=font("Bold", 52), fill=MUTED, anchor="mm")
d.text((W // 2, H - 220), "Best answers go in tomorrow's story", font=font("Medium", 36), fill=MUTED, anchor="mm")
im.save("/home/claude/ig/story1.jpg", quality=92)
print("done")
