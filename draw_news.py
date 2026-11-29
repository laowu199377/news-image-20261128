#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: a front-page poster summing up
Saturday 28 November 2026 world news. Original work, drawn with PIL.
Deterministic: no randomness, no timestamps, fixed fonts and geometry.
Output: entry.png, 1024x1024, well under 1 MiB."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28  # outer margin
CW = W - 2 * M  # 968 content width

PAPER = (248, 244, 236)
INK = (26, 26, 26)
RED = (179, 39, 30)
GREY = (110, 105, 95)
PANEL = (255, 255, 255)
BORDER = (206, 198, 182)
SKY = (46, 90, 136)
TEAL = (31, 111, 107)
OCHRE = (192, 122, 26)
NAVY = (31, 58, 95)
SLATE = (74, 85, 104)

F_SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
F_SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to max pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def draw_burst(d, cx, cy, r, fill, fill2):
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)
    d.ellipse([cx - r * 0.32, cy - r * 0.32, cx + r * 0.32, cy + r * 0.32], fill=fill2)


def draw_school(d, x, y, w, h):
    # simple schoolhouse: cream walls, red roof, door, windows, flag
    d.rectangle([x, y + h * 0.35, x + w, y + h], fill=(233, 220, 196), outline=INK, width=3)
    d.polygon([(x - 8, y + h * 0.38), (x + w / 2, y), (x + w + 8, y + h * 0.38)], fill=RED)
    d.rectangle([x + w * 0.42, y + h * 0.62, x + w * 0.58, y + h], fill=(90, 60, 40))
    for wx in (x + w * 0.12, x + w * 0.70):
        d.rectangle([wx, y + h * 0.50, wx + w * 0.16, y + h * 0.68], fill=(140, 180, 210), outline=INK, width=2)
    # flag pole + flag
    d.line([x + w + 14, y - 6, x + w + 14, y + h * 0.35], fill=INK, width=3)
    d.polygon([(x + w + 14, y - 6), (x + w + 44, y + 2), (x + w + 14, y + 12)], fill=RED)


def draw_drone(d, cx, cy, s):
    # quadcopter silhouette, dark
    d.ellipse([cx - s, cy - s * 0.28, cx + s, cy + s * 0.28], fill=INK)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax, ay = cx + sx * s * 0.95, cy + sy * s * 0.42
            d.line([cx, cy, ax, ay], fill=INK, width=4)
            d.ellipse([ax - s * 0.34, ay - 5, ax + s * 0.34, ay + 5], fill=INK)
    d.ellipse([cx - s * 0.16, cy + s * 0.28, cx + s * 0.16, cy + s * 0.52], fill=INK)


def draw_ballot(d, x, y, w, h):
    d.rectangle([x, y + h * 0.35, x + w, y + h], fill=(70, 110, 170), outline=INK, width=3)
    d.rectangle([x + w * 0.30, y + h * 0.35, x + w * 0.70, y + h * 0.44], fill=INK)
    # ballot paper going in, with a check
    d.polygon([(x + w * 0.34, y + h * 0.34), (x + w * 0.42, y), (x + w * 0.68, y + h * 0.06), (x + w * 0.60, y + h * 0.36)], fill=(255, 255, 255), outline=INK, width=2)
    d.line([x + w * 0.44, y + h * 0.14, x + w * 0.50, y + h * 0.24, x + w * 0.62, y + h * 0.04], fill=(34, 139, 34), width=5)


def draw_parliament(d, x, y, w, h):
    d.rectangle([x, y + h * 0.30, x + w, y + h * 0.38], fill=SLATE)
    for i in range(5):
        cx = x + w * (0.12 + i * 0.19)
        d.rectangle([cx - 6, y + h * 0.38, cx + 6, y + h * 0.92], fill=(200, 195, 185), outline=INK, width=2)
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=SLATE)
    d.polygon([(x + w * 0.38, y + h * 0.30), (x + w * 0.5, y + h * 0.08), (x + w * 0.62, y + h * 0.30)], fill=RED)


def draw_ship(d, x, y, w, h):
    # sea
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(52, 110, 160))
    for i in range(3):
        wy = y + h * (0.62 + i * 0.12)
        d.arc([x + 8 + i * 30, wy, x + 70 + i * 30, wy + 16], 0, 180, fill=(255, 255, 255), width=3)
    # hull + containers + bridge
    d.polygon([(x + w * 0.08, y + h * 0.55), (x + w * 0.92, y + h * 0.55), (x + w * 0.82, y + h * 0.82), (x + w * 0.18, y + h * 0.82)], fill=(60, 60, 70))
    d.rectangle([x + w * 0.20, y + h * 0.34, x + w * 0.42, y + h * 0.55], fill=OCHRE, outline=INK, width=2)
    d.rectangle([x + w * 0.46, y + h * 0.34, x + w * 0.68, y + h * 0.55], fill=TEAL, outline=INK, width=2)
    d.rectangle([x + w * 0.72, y + h * 0.22, x + w * 0.86, y + h * 0.55], fill=(240, 240, 240), outline=INK, width=2)
    # warning triangle above
    d.polygon([(x + w * 0.44, y + h * 0.02), (x + w * 0.56, y + h * 0.20), (x + w * 0.32, y + h * 0.20)], fill=(240, 200, 40), outline=INK, width=2)


def draw_jets(d, x, y, w, h):
    # two small jet silhouettes: swept delta wing + nose, pointing right
    for jx, jy, s in ((x + w * 0.06, y + h * 0.28, 1.0), (x + w * 0.72, y + h * 0.55, 0.75)):
        d.polygon([(jx, jy), (jx + 34 * s, jy + 7 * s), (jx + 30 * s, jy + 11 * s),
                   (jx + 12 * s, jy + 10 * s), (jx + 4 * s, jy + 16 * s),
                   (jx, jy + 9 * s)], fill=SLATE)


def panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=BORDER, width=2)


def kicker_head_deck(d, x, y, w, kicker, headline, deck, hf, df, kf, max_head_lines=3):
    d.text((x, y), kicker, font=kf, fill=RED)
    hy = y + 26
    lines = wrap(d, headline, hf, w)
    for ln in lines[:max_head_lines]:
        d.text((x, hy), ln, font=hf, fill=INK)
        hy += hf.size + 4
    dy = hy + 4
    for ln in wrap(d, deck, df, w):
        d.text((x, dy), ln, font=df, fill=(60, 58, 52))
        dy += df.size + 5
    return dy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = font(F_SERIF_BLACK, 76)
    f_date = font(F_SANS_BOLD, 30)
    f_kick = font(F_SANS_BOLD, 17)
    f_head_lead = font(F_SANS_BOLD, 36)
    f_head = font(F_SANS_BOLD, 24)
    f_deck_lead = font(F_SANS, 22)
    f_deck = font(F_SANS, 18)
    f_foot = font(F_SANS_SB, 19)

    # ---------- masthead ----------
    d.line([M, 34, M + CW, 34], fill=INK, width=3)
    title = "WORLD NEWS"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 44), title, font=f_title, fill=INK)
    date = "SATURDAY  ·  28 NOVEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 128), date, font=f_date, fill=RED)
    d.line([M, 166, M + CW, 166], fill=INK, width=3)
    d.line([M, 171, M + CW, 171], fill=INK, width=1)

    # ---------- lead story: Afghanistan ----------
    lx, ly, lw, lh = M, 184, CW, 240
    panel(d, lx, ly, lw, lh)
    # illustration: pale sky block on the left
    ix, iy, iw, ih = lx + 12, ly + 12, 372, lh - 24
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(214, 226, 238))
    draw_school(d, ix + 52, iy + 104, 190, 96)
    draw_burst(d, ix + 290, iy + 62, 52, (240, 140, 40), (250, 205, 60))
    d.ellipse([ix + 308, iy + 138, ix + 344, iy + 164], fill=(150, 150, 150))
    d.ellipse([ix + 336, iy + 152, ix + 364, iy + 174], fill=(180, 180, 180))
    tx = lx + 408
    kicker_head_deck(d, tx, ly + 16, lw - 408 - 20,
                     "AFGHANISTAN  —  DISASTER",
                     "Blast beside a school in Kunar kills pupils",
                     "A depot storing mining explosives blew up beside a middle school in Asadabad on Saturday morning. Students were killed and about 100 people hurt.",
                     f_head_lead, f_deck_lead, f_kick, max_head_lines=2)

    # ---------- row 2 ----------
    ry, rh = 438, 240
    pw = (CW - 16) // 2
    # Ukraine
    x0 = M
    panel(d, x0, ry, pw, rh)
    d.rectangle([x0 + 2, ry + 2, x0 + pw - 2, ry + 88], fill=SKY)
    # skyline
    for bx, bw, bh in ((x0 + 20, 46, 34), (x0 + 74, 36, 48), (x0 + 118, 52, 26), (x0 + 178, 40, 40)):
        d.rectangle([bx, ry + 88 - bh, bx + bw, ry + 88], fill=(24, 48, 74))
    draw_drone(d, x0 + pw - 90, ry + 44, 34)
    kicker_head_deck(d, x0 + 16, ry + 98, pw - 32,
                     "UKRAINE  —  WAR",
                     "Record drone night as Russia claims 1,246 downed",
                     "Kyiv says Russia launched 162 drones; nine civilians killed. Ukraine offers a Black Sea ceasefire.",
                     f_head, f_deck, f_kick)
    # Taiwan
    x1 = M + pw + 16
    panel(d, x1, ry, pw, rh)
    d.rectangle([x1 + 2, ry + 2, x1 + pw - 2, ry + 88], fill=(226, 236, 226))
    draw_ballot(d, x1 + 150, ry + 6, 150, 74)
    draw_jets(d, x1 + 8, ry + 4, pw - 16, 80)
    kicker_head_deck(d, x1 + 16, ry + 98, pw - 32,
                     "TAIWAN  —  VOTE",
                     "Taiwan votes as Chinese jets circle the island",
                     "Opposition KMT holds Taipei and New Taipei; China sends 33 warplanes and 8 warships.",
                     f_head, f_deck, f_kick)

    # ---------- row 3 ----------
    ry3 = 692
    # Victoria
    panel(d, x0, ry3, pw, rh)
    d.rectangle([x0 + 2, ry3 + 2, x0 + pw - 2, ry3 + 88], fill=(232, 228, 216))
    draw_parliament(d, x0 + 150, ry3 + 8, 190, 74)
    kicker_head_deck(d, x0 + 16, ry3 + 98, pw - 32,
                     "AUSTRALIA  —  ELECTION",
                     "Victoria swings: Labor out after 12 years",
                     "Liberal–National coalition wins a landslide; Jess Wilson set to become premier.",
                     f_head, f_deck, f_kick)
    # US–Iran
    panel(d, x1, ry3, pw, rh)
    d.rectangle([x1 + 2, ry3 + 2, x1 + pw - 2, ry3 + 88], fill=(210, 224, 236))
    draw_ship(d, x1 + 120, ry3 + 4, 240, 80)
    kicker_head_deck(d, x1 + 16, ry3 + 98, pw - 32,
                     "GULF  —  STANDOFF",
                     "US disables ship 'breaching Iran blockade'",
                     "US aircraft hit the Palau-flagged Pacific Archer; Tehran vows to break the blockade.",
                     f_head, f_deck, f_kick)

    # ---------- footer ticker ----------
    fy = 946
    d.line([M, fy, M + CW, fy], fill=INK, width=2)
    foot = ("ALSO TODAY:  Spain votes Sunday with the right ahead in the polls  ·  "
            "Airstrike on a Myanmar wedding kills about 20  ·  "
            "Germany passes a record €556bn budget")
    y = fy + 10
    for ln in wrap(d, foot, f_foot, CW):
        d.text((M, y), ln, font=f_foot, fill=INK)
        y += f_foot.size + 4

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
