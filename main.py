#!/usr/bin/env python3
"""news-image-20261204: condense the world news of Friday 4 December 2026
into a single 1024x1024 PNG.

Deterministic: fixed text, fixed colours, fixed layout, no network, no
clock, no randomness. Running this script twice produces byte-identical
output. Requires only Pillow (PIL). Output: output/entry.png (1024x1024,
RGB, < 1 MiB).

News verified 2026-12-04 (CST) from Reuters wire reports as republished by
Channel News Asia / Euronext, The Economic Times and Edex Live:
  1. Russian strike hits a Kyiv shopping mall, 4 killed (3rd day of strikes).
  2. Nvidia CEO Jensen Huang tells the US Senate AI chips were smuggled
     to China.
  3. India's Parliament passes women's reservation & delimitation bills
     (Rajya Sabha 177-65).
  4. UN seeks $2.8bn to fight hunger in the Horn of Africa.
  5. World Chess Championship: Gukesh draws Game 7 vs Sindarov in Geneva.
Data bar: Brent crude $92.94/bbl (-2.5%) and WTI $84.36/bbl (-3.0%),
3 December 2026 close, per Reuters.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "output", "entry.png")

# --- palette (fixed) -------------------------------------------------------
INK      = (16, 22, 34)      # near-black navy
PAPER    = (247, 243, 234)   # warm off-white
RED      = (178, 34, 34)     # headline accent
BLUE     = (31, 78, 121)     # story accent
GOLD     = (176, 124, 24)    # data-bar accent
GREY     = (90, 96, 108)     # secondary text
LINE     = (200, 192, 176)   # hairlines
WHITE    = (255, 255, 255)
CARD     = (255, 255, 255)
DARKBAR  = (16, 22, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
F_SERIF   = lambda s: font("DejaVuSerif.ttf", s)        # noqa: E731
F_SANS_B  = lambda s: font("DejaVuSans-Bold.ttf", s)    # noqa: E731
F_SANS    = lambda s: font("DejaVuSans.ttf", s)         # noqa: E731
F_MONO_B  = lambda s: font("DejaVuSansMono-Bold.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines. Fully deterministic."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, w, num, kicker, headline, body, accent):
    """One numbered story block. Returns the y just below the block."""
    # number badge
    draw.ellipse([x, y + 2, x + 44, y + 46], fill=accent)
    num_txt = str(num)
    tw = draw.textlength(num_txt, font=F_SANS_B(24))
    draw.text((x + 22 - tw / 2, y + 8), num_txt, font=F_SANS_B(24),
              fill=WHITE)
    # kicker
    draw.text((x + 58, y + 2), kicker.upper(), font=F_MONO_B(17),
              fill=accent)
    # headline
    hy = y + 28
    for line in wrap(draw, headline, F_SERIF_B(27), w - 58):
        draw.text((x + 58, hy), line, font=F_SERIF_B(27), fill=INK)
        hy += 33
    # body
    by = hy + 4
    for line in wrap(draw, body, F_SANS(19), w - 58):
        draw.text((x + 58, by), line, font=F_SANS(19), fill=(52, 58, 70))
        by += 24
    return by


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=DARKBAR)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=F_SERIF_B(46))
    d.text(((W - tw) / 2, 18), title, font=F_SERIF_B(46), fill=WHITE)
    sub = "FRIDAY  •  4 DECEMBER 2026  •  FIVE STORIES THAT MATTERED"
    sw = d.textlength(sub, font=F_MONO_B(19))
    d.text(((W - sw) / 2, 76), sub, font=F_MONO_B(19), fill=(196, 200, 212))
    d.rectangle([0, 118, W, 122], fill=RED)

    # ---- lead story (full width) ------------------------------------------
    y = 146
    d.text((48, y), "LEAD STORY", font=F_MONO_B(18), fill=RED)
    y += 30
    lead_head = "Russian strike hits Kyiv shopping mall"
    d.text((48, y), lead_head, font=F_SERIF_B(40), fill=INK)
    y += 52
    lead_body = ("A Russian aerial attack struck a shopping mall in Kyiv, "
                 "killing four people and injuring several others — the "
                 "third consecutive day of strikes on Ukraine, a day after "
                 "attacks killed two dozen civilians.")
    for line in wrap(d, lead_body, F_SANS(21), W - 96):
        d.text((48, y), line, font=F_SANS(21), fill=(52, 58, 70))
        y += 29
    y += 4
    d.line([(48, y), (W - 48, y)], fill=LINE, width=2)
    y += 14

    # ---- four more stories, two columns -----------------------------------
    col_w = (W - 96 - 32) // 2
    left_x, right_x = 48, 48 + col_w + 32
    stories_left = [
        (2, "TECH  •  WASHINGTON", "Nvidia chief admits AI chips reached China",
         "CEO Jensen Huang told a US Senate committee that computers "
         "containing Nvidia AI chips were smuggled into China through a "
         "complex supply chain.", BLUE),
        (4, "AID  •  UNITED NATIONS", "UN seeks $2.8bn to fight hunger in Africa",
         "Secretary-General Antonio Guterres appealed for $2.8 billion to "
         "tackle famine and malnutrition in the Horn of Africa.", GOLD),
    ]
    stories_right = [
        (3, "POLITICS  •  NEW DELHI", "India passes women's reservation bills",
         "The Rajya Sabha passed three bills on delimitation and women's "
         "reservation, 177 votes to 65, clearing the way for reserved seats "
         "in legislatures.", RED),
        (5, "SPORT  •  GENEVA", "Gukesh draws Game 7 at World Chess Championship",
         "Defending champion D Gukesh drew with Javokhir Sindarov, ending a "
         "two-game losing streak in the 2026 title match.", BLUE),
    ]
    ly = draw_story(d, left_x, y, col_w, *stories_left[0])
    ly = draw_story(d, left_x, ly + 10, col_w, *stories_left[1])
    ry = draw_story(d, right_x, y, col_w, *stories_right[0])
    ry = draw_story(d, right_x, ry + 10, col_w, *stories_right[1])
    y = max(ly, ry) + 10

    # ---- data bar -----------------------------------------------------------
    # Anchor the bar below the story columns so longer copy can never
    # overlap it; with the current copy y ends near 756, so bar_y stays 800
    # and the output is unchanged (still byte-identical, verified by rerun).
    bar_y = max(800, y + 24)
    bar_bottom = bar_y + 150
    d.rectangle([0, bar_y, W, bar_bottom], fill=DARKBAR)
    d.text((48, bar_y + 16), "THE NUMBERS  •  MARKETS, 3 DEC CLOSE (REUTERS)",
           font=F_MONO_B(18), fill=(196, 200, 212))
    # Brent
    d.text((48, bar_y + 48), "BRENT CRUDE", font=F_MONO_B(18), fill=GOLD)
    d.text((48, bar_y + 72), "$92.94 /bbl", font=F_SANS_B(34), fill=WHITE)
    d.text((48, bar_y + 112), "-2.5% on the day", font=F_SANS(19),
           fill=(196, 200, 212))
    # WTI
    d.text((392, bar_y + 48), "WTI CRUDE", font=F_MONO_B(18), fill=GOLD)
    d.text((392, bar_y + 72), "$84.36 /bbl", font=F_SANS_B(34), fill=WHITE)
    d.text((392, bar_y + 112), "-3.0% on the day", font=F_SANS(19),
           fill=(196, 200, 212))
    # mini bar chart: Brent vs WTI (fixed proportions, same data)
    chart_x, chart_y = 700, bar_y + 48
    d.text((chart_x, chart_y - 4), "BRENT vs WTI ($/bbl)",
           font=F_MONO_B(16), fill=(196, 200, 212))
    d.rectangle([chart_x, chart_y + 26, chart_x + 220, chart_y + 46],
                fill=GOLD)
    d.text((chart_x + 228, chart_y + 24), "92.94", font=F_SANS_B(19),
           fill=WHITE)
    d.rectangle([chart_x, chart_y + 56, chart_x + 200, chart_y + 76],
                fill=(120, 140, 170))
    d.text((chart_x + 208, chart_y + 54), "84.36", font=F_SANS_B(19),
           fill=WHITE)

    # ---- footer -------------------------------------------------------------
    fy = bar_bottom + 16
    foot = ("Sources: Reuters wire (via Channel News Asia / Euronext), "
            "The Economic Times, Edex Live  •  Prices: Reuters, 3 Dec 2026 close")
    fw = d.textlength(foot, font=F_SANS(15))
    d.text(((W - fw) / 2, fy), foot, font=F_SANS(15), fill=GREY)
    foot2 = "Built from scratch with Python + Pillow  •  Deterministic output"
    fw2 = d.textlength(foot2, font=F_SANS(15))
    d.text(((W - fw2) / 2, fy + 22), foot2, font=F_SANS(15), fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
