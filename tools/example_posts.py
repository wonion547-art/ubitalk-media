import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)

BG = (14, 16, 32)
CARD = (26, 30, 53)
BLUE = (52, 66, 217)
LILAC = (133, 144, 255)
PINK = (255, 111, 140)
GREEN = (95, 211, 154)
WHITE = (255, 255, 255)
MUTED = (154, 160, 196)

subprocess.run(["rsvg-convert", "-w", "140", "-h", "140",
                "tools/brand/icon.svg", "-o", "tools/brand/logo.png"], check=True)
LOGO = Image.open("tools/brand/logo.png").convert("RGBA")


def base(glow):
    im = Image.new("RGB", (W, H), BG)
    g = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(g)
    d.ellipse((W - 700, -300, W + 300, 600), fill=glow)
    d.ellipse((-400, H - 500, 400, H + 300), fill=BLUE)
    g = g.filter(ImageFilter.GaussianBlur(220))
    im = Image.blend(im, g, 0.55)
    return im


def header_footer(im, d):
    im.paste(LOGO.resize((88, 88)), (80, 80), LOGO.resize((88, 88)))
    d.text((190, 100), "ubitalk", font=font("Bold", 44), fill=WHITE)
    d.text((80, H - 120), "Students only  ·  Anonymous  ·  Your campus", font=font("Medium", 32), fill=MUTED)


def text_block(d, x, y, lines, fnt, fill, gap=1.12):
    for ln in lines:
        if isinstance(ln, tuple):
            txt, col = ln
        else:
            txt, col = ln, fill
        d.text((x, y), txt, font=fnt, fill=col)
        y += int(fnt.size * gap)
    return y


def pill(d, x, y, txt, col, fnt):
    w = d.textlength(txt, font=fnt)
    d.rounded_rectangle((x, y, x + w + 56, y + fnt.size + 36), radius=40, fill=col)
    d.text((x + 28, y + 16), txt, font=fnt, fill=BG)
    return x + w + 56


# Post 1 — intro
im = base(LILAC); d = ImageDraw.Draw(im); header_footer(im, d)
y = text_block(d, 80, 300, ["Your campus.", "Your people.", ("No names.", LILAC)], font("Black", 112), WHITE)
y = text_block(d, 80, y + 50, ["An anonymous network only for", "students of your university."], font("Medium", 44), (220, 223, 245), 1.35)
x = 80
for t, c in [("Campus chat", LILAC), ("Events", GREEN), ("Market", PINK)]:
    x = pill(d, x, y + 60, t, c, font("Bold", 34)) + 20
im.save("post1.jpg", quality=92)

# Post 2 — uni email only
im = base(GREEN); d = ImageDraw.Draw(im); header_footer(im, d)
y = text_block(d, 80, 280, ["Only real", "students.", ("Nobody else.", GREEN)], font("Black", 112), WHITE)
cy = y + 70
d.rounded_rectangle((80, cy, W - 80, cy + 330), radius=36, fill=CARD)
rows = [("you@ucy.ac.cy", "✓", GREEN), ("you@uni.ac.cy", "✓", GREEN), ("you@gmail.com", "✕", PINK)]
for i, (mail, mark, col) in enumerate(rows):
    ry = cy + 40 + i * 95
    d.text((130, ry), mail, font=font("SemiBold", 44), fill=WHITE if col == GREEN else MUTED)
    d.ellipse((W - 200, ry - 4, W - 136, ry + 60), fill=col)
    d.text((W - 168, ry + 28), mark, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 38), fill=BG, anchor="mm")
text_block(d, 80, cy + 380, ["Sign up with your university email.", "You only ever see your own campus."], font("Medium", 40), (220, 223, 245), 1.35)
im.save("post2.jpg", quality=92)

# Post 3 — love mode
im = base(PINK); d = ImageDraw.Draw(im); header_footer(im, d)
y = text_block(d, 80, 280, ["Crush on", "someone", ("in your lecture?", PINK)], font("Black", 108), WHITE)
cy = y + 60
d.rounded_rectangle((80, cy, W - 80, cy + 300), radius=36, fill=(59, 26, 38))
steps = [("1", "Like their card. It stays secret."), ("2", "They like you back? It’s a match."), ("3", "Only then you see each other.")]
for i, (n, t) in enumerate(steps):
    ry = cy + 40 + i * 85
    d.ellipse((120, ry, 180, ry + 60), fill=PINK)
    d.text((150, ry + 30), n, font=font("Black", 34), fill=BG, anchor="mm")
    d.text((210, ry + 8), t, font=font("SemiBold", 38), fill=WHITE)
text_block(d, 80, cy + 350, [("Love mode", PINK), "Anonymous until it’s mutual."], font("Bold", 44), WHITE, 1.3)
im.save("post3.jpg", quality=92)
print("ok")
