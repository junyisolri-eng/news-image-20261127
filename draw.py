#!/usr/bin/env python3
"""Draw the news-image-20261127 poster: six world stories from Friday
27 November 2026, laid out as a one-page newspaper front page.

Run:  python3 draw.py            (writes entry.png next to this file)
The picture is 1024 x 1024, uses only the DejaVu fonts shipped with
the system, and is fully deterministic: no clocks, no randomness,
no network. Every box is placed by hand so no two blocks overlap.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

WIDTH, HEIGHT = 1024, 1024
MARGIN = 36
CONTENT = WIDTH - 2 * MARGIN

PAPER = (253, 250, 243)
INK = (22, 22, 22)
NAVY = (22, 36, 61)
RED = (178, 34, 34)
GOLD = (214, 178, 94)
GREY = (96, 96, 96)
CARD = (255, 255, 255)
TEAL = (14, 110, 110)
GREEN = (34, 120, 60)
PURPLE = (96, 52, 130)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width, word by word."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    """Draw lines top to bottom, return the y just below the last line."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, text, fnt, y, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((WIDTH - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def card(draw, box, accent, kicker, headline, body):
    """One story card: coloured top bar, kicker, headline, body text."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=CARD, outline=INK, width=2)
    draw.rectangle([x0, y0, x1, y0 + 7], fill=accent)
    pad = 16
    inner = x1 - x0 - 2 * pad
    y = y0 + 18
    y = draw_lines(draw, [kicker], font(SANS_BOLD, 15), x0 + pad, y, accent, 19)
    y += 4
    head_lines = wrap(draw, headline, font(SANS_BOLD, 23), inner)
    y = draw_lines(draw, head_lines[:2], font(SANS_BOLD, 23), x0 + pad, y, INK, 28)
    y += 5
    body_lines = wrap(draw, body, font(SANS, 16), inner)
    draw_lines(draw, body_lines[:4], font(SANS, 16), x0 + pad, y, INK, 21)


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)

    # Outer frame.
    draw.rectangle([14, 14, WIDTH - 15, HEIGHT - 15], outline=NAVY, width=3)

    # Masthead.
    y = 34
    y = centred(draw, "THE WORLD IN ONE PAGE", font(SERIF, 52), y, NAVY)
    y += 2
    y = centred(
        draw,
        "FRIDAY 27 NOVEMBER 2026  ·  SIX STORIES",
        font(SANS_BOLD, 21),
        y,
        RED,
    )
    y += 12
    draw.rectangle([MARGIN, y, WIDTH - MARGIN, y + 4], fill=RED)
    y += 16

    # Lead story: the Thanksgiving nor'easter, full width, navy panel.
    lead_top = y
    lead_bottom = y + 176
    draw.rectangle(
        [MARGIN, lead_top, WIDTH - MARGIN, lead_bottom], fill=NAVY
    )
    lx = MARGIN + 24
    lw = WIDTH - 2 * MARGIN - 48
    ly = lead_top + 16
    ly = draw_lines(
        draw,
        ["UNITED STATES  —  THANKSGIVING STORM"],
        font(SANS_BOLD, 16),
        lx,
        ly,
        GOLD,
        20,
    )
    ly += 6
    head = wrap(
        draw,
        "Nor'easter leaves 900,000 homes in the dark",
        font(SERIF, 34),
        lw,
    )
    ly = draw_lines(
        draw, head[:2], font(SERIF, 34), lx, ly, (255, 255, 255), 40
    )
    ly += 6
    body = (
        "A powerful coastal storm battered the US East Coast on "
        "Thanksgiving, toppling trees and power lines in Pennsylvania, "
        "Maryland and Virginia. About 400 flights were cancelled and "
        "more than 2,000 delayed, and the Macy's parade was postponed "
        "for the first time in its 100-year history."
    )
    draw_lines(
        draw,
        wrap(draw, body, font(SANS, 18), lw)[:3],
        font(SANS, 18),
        lx,
        ly,
        (232, 232, 232),
        23,
    )

    # Two-column grid for the next four stories.
    gap = 16
    col_w = (CONTENT - gap) // 2
    left = MARGIN
    right = MARGIN + col_w + gap
    row1 = lead_bottom + 16
    row_h = 196
    row2 = row1 + row_h + 16

    card(
        draw,
        (left, row1, left + col_w, row1 + row_h),
        TEAL,
        "CHRISTCHURCH  ·  CRICKET",
        "New Zealand 77 for 1 at lunch in 2nd Test",
        "Tom Latham was 42 not out on day one against India at Hagley "
        "Oval after India won the toss and chose to field. Devon Conway "
        "fell for 31 to debutant Gurnoor Brar on the last ball before lunch.",
    )
    card(
        draw,
        (right, row1, right + col_w, row1 + row_h),
        GREEN,
        "CANBERRA  ·  ENERGY",
        "Australia locks in gas for home use",
        "Parliament passed Labor's gas reservation scheme, forcing LNG "
        "exporters to set aside up to 20% of output for the domestic "
        "market from 2028. East-coast projects run by Origin, Shell and "
        "Santos are affected.",
    )
    card(
        draw,
        (left, row2, left + col_w, row2 + row_h),
        RED,
        "TOKYO  ·  ECONOMY",
        "Tokyo prices rise 2.9%, fastest in 16 months",
        "Core consumer prices in the capital rose 2.9% in November from a "
        "year earlier, above the Bank of Japan's 2% target for a third "
        "straight month and firming the case for a December rate rise.",
    )
    card(
        draw,
        (right, row2, right + col_w, row2 + row_h),
        PURPLE,
        "TOKYO  ·  DEFENCE",
        "Japan eyes ¥56.3 trillion defence plan",
        "Asahi reports the government is considering ¥56.3 trillion "
        "($353bn) of defence spending over five years from fiscal 2027 — "
        "more than the current ¥43 trillion plan, but below what defence "
        "chiefs sought.",
    )

    # Last story: the EU budget summit, full width.
    eu_top = row2 + row_h + 16
    eu_bottom = eu_top + 148
    card(
        draw,
        (MARGIN, eu_top, WIDTH - MARGIN, eu_bottom),
        NAVY,
        "BRUSSELS  ·  EUROPE",
        "EU budget summit ends with no deal",
        "Leaders called off the planned second day of talks on the "
        "2028–34 budget after more than 12 hours of argument over its "
        "size and a $49bn loan for Ukraine. The next attempt comes at the "
        "December 17–18 summit; Macron wants a deal by December 31.",
    )

    # Footer.
    fy = eu_bottom + 14
    draw.rectangle([MARGIN, fy, WIDTH - MARGIN, fy + 2], fill=NAVY)
    fy += 10
    fy = centred(
        draw,
        "All six stories were first reported on Friday 27 November 2026.",
        font(SANS, 15),
        fy,
        GREY,
    )
    centred(
        draw,
        "Sources: Reuters  ·  AP  ·  The Times  ·  SCMP  ·  Asahi Shimbun  ·  Nikkei  ·  Straits Times",
        font(SANS, 14),
        fy + 2,
        GREY,
    )

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
