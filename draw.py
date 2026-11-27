#!/usr/bin/env python3
"""Draw the news-image-20261127 poster: one page summing up Friday 27 Nov 2026.
Hand-written in this session. Output: 1024x1024 JPEG (saved as entry.png)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 247, 238)      # newsprint cream
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (28, 48, 92)
GREY = (90, 90, 90)
RULE = (180, 175, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((512, 26), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 44), fill=(255, 255, 255), anchor="ma")
d.text((512, 82), "FRIDAY  27  NOVEMBER  2026", font=font(SANS_B, 26), fill=(255, 214, 90), anchor="ma")
d.line([24, 118, W - 24, 118], fill=RED, width=4)

def kicker_box(x, y, w, kick, head, body, art):
    """One story block: kicker, headline, body text, small pictogram on the right."""
    d.text((x, y), kick, font=font(SANS_B, 20), fill=RED)
    lines = wrap(d, head, font(SERIF_B, 30), w - 130)
    yy = y + 28
    for ln in lines:
        d.text((x, yy), ln, font=font(SERIF_B, 30), fill=INK)
        yy += 36
    blines = wrap(d, body, font(SANS, 21), w - 130)
    for ln in blines:
        d.text((x, yy), ln, font=font(SANS, 21), fill=(50, 50, 50))
        yy += 27
    art(x + w - 118, y + 30)
    return yy

def art_bat(x, y):
    # cricket bat and ball
    d.rectangle([x + 38, y + 8, x + 72, y + 92], outline=INK, width=4)
    d.rectangle([x + 48, y + 92, x + 62, y + 118], fill=INK)
    d.ellipse([x + 82, y + 14, x + 106, y + 38], fill=RED, outline=INK, width=2)
    d.text((x + 55, y + 122), "77/1", font=font(SANS_B, 20), fill=RED, anchor="ma")

def art_flame(x, y):
    # LNG storage tank
    d.rounded_rectangle([x + 20, y + 6, x + 90, y + 100], radius=12, outline=INK, width=4)
    d.text((x + 55, y + 34), "LNG", font=font(SANS_B, 26), fill=NAVY, anchor="ma")
    d.line([x + 20, y + 72, x + 90, y + 72], fill=INK, width=3)
    d.text((x + 55, y + 122), "20%", font=font(SANS_B, 20), fill=RED, anchor="ma")

def art_chart(x, y):
    d.rectangle([x, y + 60, x + 110, y + 64], fill=GREY)
    for i, h in enumerate([18, 30, 44, 62]):
        d.rectangle([x + 8 + i * 26, y + 60 - h, x + 28 + i * 26, y + 60], fill=RED if i == 3 else NAVY)
    d.text((x + 55, y + 70), "2.9%", font=font(SANS_B, 22), fill=RED, anchor="ma")

def art_shield(x, y):
    d.polygon([(x + 55, y + 2), (x + 100, y + 18), (x + 100, y + 62), (x + 55, y + 112),
               (x + 10, y + 62), (x + 10, y + 18)], outline=NAVY, width=4)
    d.text((x + 55, y + 34), "\u00a5", font=font(SANS_B, 52), fill=NAVY, anchor="ma")
    d.text((x + 55, y + 118), "56.3T", font=font(SANS_B, 18), fill=RED, anchor="ma")

def art_stars(x, y):
    import math
    cx, cy, r = x + 55, y + 52, 38
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 204, 0), outline=NAVY)
    d.text((cx, cy - 13), "EU", font=font(SANS_B, 24), fill=NAVY, anchor="ma")
    d.text((cx, cy + 13), "27", font=font(SANS_B, 24), fill=NAVY, anchor="ma")

def art_bolt(x, y):
    d.polygon([(x + 66, y + 2), (x + 34, y + 62), (x + 54, y + 62), (x + 44, y + 118),
               (x + 80, y + 48), (x + 58, y + 48)], fill=(255, 204, 0), outline=INK)
    d.text((x + 55, y + 122), "900k", font=font(SANS_B, 20), fill=RED, anchor="ma")

# ---- lead story: Thanksgiving storm toll (full width) ----
y = 140
d.text((24, y), "U.S. EAST COAST", font=font(SANS_B, 20), fill=RED)
lead_lines = wrap(d, "Thanksgiving storm leaves 900,000 in the dark", font(SERIF_B, 38), 770)
yy = y + 28
for ln in lead_lines:
    d.text((24, yy), ln, font=font(SERIF_B, 38), fill=INK)
    yy += 44
d.text((24, 250), "Nor'easter knocks out power in Pennsylvania, Maryland and Virginia;", font=font(SANS, 23), fill=(50, 50, 50))
d.text((24, 280), "about 400 flights cancelled, 2,000 more delayed.", font=font(SANS, 23), fill=(50, 50, 50))
art_bolt(880, 150)
d.line([24, 316, 1000, 316], fill=RULE, width=2)

# ---- middle grid: 2 columns x 2 rows ----
# row 1: Christchurch cricket | Australia LNG law
y = 336
d.line([512, 336, 512, 780], fill=RULE, width=2)
kicker_box(24, y, 470, "CHRISTCHURCH", "New Zealand 77 for 1 at lunch in Christchurch", "Latham 42 not out; Conway falls to debutant Brar on the last ball before lunch.", art_bat)
kicker_box(536, y, 464, "CANBERRA", "Australia locks in gas for home use", "Parliament passes a law forcing LNG exporters to reserve up to 20% of output for the domestic market from 2028.", art_flame)
d.line([24, 560, 1000, 560], fill=RULE, width=2)
# row 2: Tokyo inflation | Japan defence plan
y = 580
kicker_box(24, y, 470, "TOKYO", "Tokyo prices rise 2.9%, fastest in 16 months", "Core CPI quickens in November, bolstering the case for a Bank of Japan rise in December.", art_chart)
kicker_box(536, y, 464, "TOKYO", "Japan eyes \u00a556.3 trillion defence plan", "Asahi reports a $353bn five-year plan from FY2027, below defence chiefs' hopes.", art_shield)
d.line([24, 800, 1000, 800], fill=RULE, width=2)

# ---- bottom strip: EU budget summit ----
y = 820
d.text((24, y), "BRUSSELS", font=font(SANS_B, 20), fill=RED)
d.text((24, y + 28), "EU budget summit ends with no deal", font=font(SERIF_B, 32), fill=INK)
d.text((24, y + 74), "Leaders call off the planned second day of talks on the 2028\u201334 budget;", font=font(SANS, 22), fill=(50, 50, 50))
d.text((24, y + 102), "next attempt at the December 17\u201318 summit; Macron wants a deal by Dec 31.", font=font(SANS, 22), fill=(50, 50, 50))
art_stars(900, y + 6)

# ---- footer ----
d.line([24, 952, 1000, 952], fill=RULE, width=2)
d.text((512, 964), "Six stories, all from Friday 27 November 2026  \u00b7  Sources: Reuters, Nikkei, CNA, Kyodo, Straits Times, Business Times", font=font(SANS, 16), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-entry-20261127/entry.png", "JPEG", quality=88)
print("saved")
