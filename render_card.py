"""Render the @crisxai5 spotlight card (1200x675, X-friendly 16:9) with PIL.

Design: dark navy gradient with cyan/violet glow, huge @crisxai5 headline,
'AI x CRYPTO EXPERT' subhead, three pillar chips, follow callout.
Run: python3 render_card.py  ->  writes spotlight.png next to this script.
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 675
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

img = Image.new("RGB", (W, H), (8, 12, 32))
# vertical gradient
top, bottom = (10, 14, 42), (16, 22, 64)
grad = Image.new("RGB", (W, H))
gd = ImageDraw.Draw(grad)
for y in range(H):
    gd.line([(0, y), (W, y)], fill=lerp(top, bottom, y / H))
img = Image.blend(img, grad, 1.0)
d = ImageDraw.Draw(img, "RGBA")

# glow blobs (drawn on separate layer, blurred)
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = ImageDraw.Draw(glow)
g.ellipse([820, -160, 1380, 320], fill=(0, 210, 255, 70))
g.ellipse([-220, 420, 320, 860], fill=(139, 92, 246, 70))
g.ellipse([480, 520, 900, 900], fill=(0, 210, 255, 36))
glow = glow.filter(ImageFilter.GaussianBlur(90))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# faint dot grid
for x in range(40, W, 46):
    for y in range(40, H, 46):
        d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, 14))

# accent frame
d.rounded_rectangle([18, 18, W - 18, H - 18], radius=28,
                    outline=(0, 210, 255, 110), width=3)

def font(path, size):
    return ImageFont.truetype(path, size)

def text_center(y, s, f, fill):
    bb = d.textbbox((0, 0), s, font=f)
    w = bb[2] - bb[0]
    d.text(((W - w) / 2, y), s, font=f, fill=fill)
    return w

def tracked_text(y, s, f, fill, tracking=6):
    # draw with letter spacing, centered
    widths = []
    total = 0
    for ch in s:
        bb = d.textbbox((0, 0), ch, font=f)
        widths.append(bb[2] - bb[0])
        total += bb[2] - bb[0] + tracking
    total -= tracking
    x = (W - total) / 2
    for ch, w in zip(s, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + tracking

# top badge
badge = "  MUST-FOLLOW ON X  "
bf = font(BOLD, 30)
bb = d.textbbox((0, 0), badge, font=bf)
bw, bh = bb[2] - bb[0] + 24, bb[3] - bb[1] + 26
bx, by = (W - bw) / 2, 52
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=bh // 2,
                    fill=(0, 210, 255, 255))
d.text((bx + 12, by + 11), badge, font=bf, fill=(6, 12, 30))

# headline
text_center(140, "@crisxai5", font(BOLD, 148), (255, 255, 255))
# cyan underline bar
d.rounded_rectangle([(W - 420) / 2, 322, (W + 420) / 2, 332], radius=5,
                    fill=(0, 210, 255, 255))

# subhead
tracked_text(356, "AI  x  CRYPTO  EXPERT", font(BOLD, 52), (0, 224, 255), tracking=10)

# tagline
text_center(436, "Sharp takes on the future. Zero noise.", font(REG, 34),
            (205, 214, 235))

# pillar chips
pillars = [("AI AGENTS", (0, 210, 255)), ("CRYPTO INSIGHTS", (139, 92, 246)),
           ("WEB3 INNOVATION", (52, 211, 153))]
pf = font(BOLD, 30)
chip_w, chip_h, gap = 330, 66, 24
total_w = chip_w * 3 + gap * 2
x0 = (W - total_w) / 2
y0 = 516
for (label, color), i in zip(pillars, range(3)):
    x = x0 + i * (chip_w + gap)
    d.rounded_rectangle([x, y0, x + chip_w, y0 + chip_h], radius=33,
                        outline=color + (255,), width=3)
    d.ellipse([x + 26, y0 + 26, x + 40, y0 + 40], fill=color + (255,))
    bb = d.textbbox((0, 0), label, font=pf)
    lw = bb[2] - bb[0]
    lx = max(x + (chip_w - lw) / 2 + 8, x + 52)
    d.text((lx, y0 + 16), label, font=pf,
           fill=(255, 255, 255))

# bottom callout
text_center(606, "Follow now  ·  x.com/crisxai5", font(BOLD, 30),
            (255, 255, 255))

img.save("spotlight.png")
print("wrote spotlight.png", img.size)
