#!/usr/bin/env python3
"""Render the 5 Dec 2026 world-news front page (1024x1024) with PIL."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
MAROON = (96, 18, 32); MAROON2 = (128, 28, 44); CREAM = (250, 244, 228)
INK = (28, 24, 22); PAPER = (246, 238, 220); GOLD = (232, 178, 74)
TEAL = (18, 92, 102); RED = (196, 48, 44); BLUE = (36, 78, 140)
GREEN = (46, 122, 74); SAND = (222, 196, 140); DARK = (29, 26, 38)
GREY = (96, 90, 84); WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
_cache = {}
def F(path, size):
    if (path, size) not in _cache:
        _cache[(path, size)] = ImageFont.truetype(path, size)
    return _cache[(path, size)]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(s, f):
    return d.textlength(s, font=f)

def fit(s, path, size, maxw):
    while size > 8 and tw(s, F(path, size)) > maxw:
        size -= 1
    return F(path, size)

def wrap(s, path, size, maxw, maxlines=3):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, F(path, size)) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines[:maxlines]

def para(x, y, s, path, size, maxw, fill=INK, lh=None, maxlines=3, align="left"):
    lh = lh or int(size * 1.22)
    for ln in wrap(s, path, size, maxw, maxlines):
        xx = x if align == "left" else x + (maxw - tw(ln, F(path, size))) / 2
        d.text((xx, y), ln, font=F(path, size), fill=fill)
        y += lh
    return y

def chip(x, y, s, bg, fg=WHITE, size=11):
    f = F(SANSB, size); w = tw(s, f) + 14
    d.rounded_rectangle([x, y, x + w, y + size + 9], 8, fill=bg)
    d.text((x + 7, y + 4), s, font=f, fill=fg)
    return x + w

def num_badge(x, y, n, bg=RED, r=13):
    d.ellipse([x - r, y - r, x + r, y + r], fill=bg, outline=WHITE, width=2)
    s = str(n); f = F(SANSB, 13 if n < 10 else 11)
    d.text((x - tw(s, f) / 2, y - 8), s, font=f, fill=WHITE)

# ---------- masthead (maroon) ----------
d.rectangle([0, 0, W, 112], fill=MAROON)
d.rectangle([0, 112, W, 117], fill=GOLD)
d.text((18, 10), "THE WORLD IN ONE DAY  -  FINAL RESULTS EDITION", font=F(SANSB, 13), fill=GOLD)
d.text((16, 30), "Saturday 5 December 2026", font=fit("Saturday 5 December 2026", SERIF, 52, 700), fill=CREAM)
d.rounded_rectangle([772, 14, 1006, 98], 10, fill=MAROON2, outline=GOLD, width=2)
d.text((858, 22), "33", font=F(SERIF, 40), fill=WHITE)
d.text((852, 66), "STORIES", font=F(SANSB, 15), fill=GOLD)
d.text((792, 30), "6", font=F(SERIF, 30), fill=WHITE)
d.text((786, 66), "CONT.", font=F(SANSB, 12), fill=GOLD)
d.text((940, 30), "13", font=F(SERIF, 30), fill=WHITE)
d.text((934, 66), "SCENES", font=F(SANSB, 12), fill=GOLD)

# subtitle spec line + ticker
d.rectangle([0, 117, W, 146], fill=(38, 30, 34))
spec = "33 dated, sourced stories, 6 continents, 13 drawn scenes, map, date check"
d.text((18, 123), spec, font=fit(spec, SANSB, 17, 990), fill=CREAM)

# ---------- KPI strip (top) ----------
kpis = [("12+", "killed in Ukraine strikes", "2"), ("8", "Reko Diq hostages dead", "3"),
        ("1961", "first US execution since", "1"), ("123", "drones + 25 cruise missiles", "2"),
        ("7", "Gambia candidates", "4"), ("1.15M", "Gambia voters", "4"),
        ("5", "tankers claimed - CLAIM", "9")]
kw = W / len(kpis)
for i, (v, lab, sup) in enumerate(kpis):
    x = i * kw
    d.rectangle([x + 3, 150, x + kw - 3, 202], fill=(52, 34, 44), outline=GOLD, width=1)
    d.rectangle([x + 3, 150, x + kw - 3, 156], fill=[RED, TEAL, BLUE, RED, GREEN, GREEN, (170, 110, 20)][i])
    d.text((x + 10, 158), v, font=fit(v, SERIF, 27, kw - 34), fill=CREAM)
    d.text((x + kw - 20, 158), sup, font=F(SANSB, 12), fill=GOLD)
    para(x + 10, 188, lab, SANS, 10, kw - 18, fill=(220, 205, 185), lh=11, maxlines=1)

# ---------- drawn scenes ----------
def scene(x, y, w, h, kind, sky):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    gy = y + h - 16
    d.rectangle([x, gy, x + w, y + h], fill=(70, 66, 60))
    cx = x + w / 2
    if kind == "fort":  # USA: fort wall, flag, rifle squad silhouettes
        d.rectangle([x + 18, y + 34, x + w - 18, gy], fill=(176, 152, 116))
        for i in range(6):
            d.rectangle([x + 24 + i * (w - 48) / 6, y + 22, x + 40 + i * (w - 48) / 6, y + 40], fill=(176, 152, 116))
        d.line([cx, y + 8, cx, y + 52], fill=INK, width=3)
        d.rectangle([cx, y + 8, cx + 44, y + 30], fill=RED)
        for i in range(3):
            d.rectangle([cx, y + 8 + i * 8, cx + 44, y + 12 + i * 8], fill=WHITE)
        d.rectangle([cx, y + 8, cx + 18, y + 20], fill=BLUE)
        for i in range(5):
            px = x + 34 + i * (w - 68) / 4
            d.ellipse([px - 6, gy - 34, px + 6, gy - 22], fill=INK)
            d.rectangle([px - 5, gy - 22, px + 5, gy], fill=INK)
            d.line([px + 5, gy - 20, px + 20, gy - 26], fill=INK, width=3)
    elif kind == "strike":  # Ukraine: drones, missiles, dam, power lines
        for i, (dx, dy) in enumerate([(40, 24), (110, 14), (190, 30), (255, 16)]):
            px, py = x + dx, y + dy
            d.line([px - 14, py, px + 14, py], fill=INK, width=3)
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=INK)
            d.line([px - 14, py - 6, px - 14, py + 6], fill=RED, width=3)
            d.line([px + 14, py - 6, px + 14, py + 6], fill=RED, width=3)
        d.polygon([(x + w - 70, y + 8), (x + w - 44, y + 44), (x + w - 60, y + 40)], fill=RED)
        d.polygon([(x + 60, y + 52), (x + 92, y + 82), (x + 76, y + 78)], fill=(240, 140, 40))
        d.rectangle([x + 20, gy - 42, x + w - 20, gy], fill=(120, 140, 150))
        for i in range(5):
            d.rectangle([x + 34 + i * (w - 68) / 5, gy - 34, x + 48 + i * (w - 68) / 5, gy - 6], fill=(70, 110, 140))
        d.polygon([(cx - 12, y + 44), (cx + 8, y + 44), (cx - 2, y + 62), (cx + 12, y + 62), (cx - 14, y + 92), (cx - 4, y + 68), (cx - 16, y + 68)], fill=GOLD)
    elif kind == "mine":  # Pakistan: mountains, mine headframe, buses evacuating
        d.polygon([(x, gy), (x + w * .3, y + 18), (x + w * .55, gy)], fill=(150, 110, 80))
        d.polygon([(x + w * .4, gy), (x + w * .72, y + 10), (x + w, gy)], fill=(120, 88, 64))
        d.polygon([(x + w * .66, y + 26), (x + w * .72, y + 10), (x + w * .78, y + 26)], fill=WHITE)
        d.line([cx - 26, gy, cx, y + 40], fill=INK, width=4)
        d.line([cx + 26, gy, cx, y + 40], fill=INK, width=4)
        d.line([cx - 18, gy - 22, cx + 18, gy - 22], fill=INK, width=3)
        d.ellipse([cx - 9, y + 32, cx + 9, y + 50], outline=INK, width=3)
        for i in range(2):
            bx = x + 26 + i * (w - 120)
            d.rounded_rectangle([bx, gy - 24, bx + 62, gy - 4], 5, fill=(240, 200, 90) if i == 0 else TEAL)
            for j in range(4):
                d.rectangle([bx + 6 + j * 14, gy - 20, bx + 15 + j * 14, gy - 12], fill=(190, 220, 235))
            d.ellipse([bx + 8, gy - 8, bx + 20, gy + 4], fill=INK)
            d.ellipse([bx + 42, gy - 8, bx + 54, gy + 4], fill=INK)
    elif kind == "ballot":
        d.rectangle([cx - 34, gy - 26, cx + 34, gy], fill=WHITE, outline=INK, width=2)
        d.rectangle([cx - 34, gy - 26, cx + 34, gy - 18], fill=GREEN)
        d.rectangle([cx - 14, y + 2, cx + 14, gy - 22], fill=(250, 230, 170), outline=INK, width=2)
        d.line([cx - 8, gy - 34, cx - 2, gy - 27], fill=RED, width=3)
        d.line([cx - 2, gy - 27, cx + 10, gy - 40], fill=RED, width=3)
        for i, c in enumerate([RED, BLUE, GOLD]):
            d.ellipse([x + 18 + i * 16, y + 12, x + 30 + i * 16, y + 24], fill=c)
    elif kind == "missile":
        d.polygon([(x + 30, gy - 8), (cx + 30, y + 16), (cx + 44, y + 26), (x + 52, gy)], fill=(220, 220, 225), outline=INK)
        d.ellipse([cx + 18, y + 8, cx + 58, y + 40], fill=(250, 170, 60))
        d.ellipse([cx + 28, y + 16, cx + 50, y + 34], fill=RED)
        for i in range(4):
            bx = x + w - 78 + i * 18
            d.rectangle([bx, gy - 18 - (i % 2) * 8, bx + 13, gy], fill=(200, 180, 150))
    elif kind == "tents":
        for i in range(3):
            tx = x + 16 + i * (w - 32) / 3
            d.polygon([(tx, gy - 6), (tx + 30, gy - 42), (tx + 60, gy - 6)], fill=[(230, 225, 210), TEAL, (210, 180, 140)][i], outline=INK)
            d.polygon([(tx + 22, gy - 6), (tx + 30, gy - 26), (tx + 38, gy - 6)], fill=INK)
        d.rectangle([x, gy - 8, x + w, gy + 2], fill=(90, 140, 190))
        for i in range(9):
            rx = x + 12 + i * (w - 24) / 8
            d.line([rx, y + 8, rx - 6, y + 26], fill=BLUE, width=2)
    elif kind == "dome":
        d.pieslice([cx - 52, y + 6, cx + 52, gy + 30], 180, 360, fill=TEAL)
        d.rectangle([cx - 64, gy - 26, cx + 64, gy], fill=SAND)
        for i in range(5):
            d.rectangle([cx - 52 + i * 24, gy - 20, cx - 40 + i * 24, gy - 4], fill=(90, 70, 50))
        d.line([cx, y + 2, cx, y + 16], fill=GOLD, width=3)
        d.ellipse([cx - 22, y + 16, cx + 22, y + 34], outline=GOLD, width=2)
    elif kind == "convoy":
        for i in range(2):
            bx = x + 22 + i * (w / 2)
            d.rounded_rectangle([bx, gy - 22, bx + 74, gy - 6], 7, fill=BLUE if i == 0 else (60, 60, 70))
            d.rounded_rectangle([bx + 14, gy - 34, bx + 58, gy - 20], 6, fill=(170, 205, 230))
            d.ellipse([bx + 10, gy - 14, bx + 26, gy + 2], fill=INK)
            d.ellipse([bx + 48, gy - 14, bx + 64, gy + 2], fill=INK)
        for i, (dx, dy) in enumerate([(50, 16), (100, 8), (150, 20)]):
            d.ellipse([x + dx, y + dy, x + dx + 12, y + dy + 10], fill=(130, 120, 110))
    elif kind == "tanker":
        d.rectangle([x, gy - 14, x + w, y + h], fill=(60, 120, 170))
        d.polygon([(x + 18, gy - 14), (x + w - 18, gy - 14), (x + w - 40, gy + 2), (x + 40, gy + 2)], fill=(50, 50, 60))
        for i in range(4):
            d.ellipse([x + 30 + i * 38, gy - 28, x + 60 + i * 38, gy - 14], fill=(190, 90, 50), outline=INK)
        d.polygon([(cx, y + 6), (cx + 16, y + 34), (cx - 16, y + 34)], fill=(250, 150, 50))
        d.text((x + 8, y + 6), "CLAIM", font=F(SANSB, 13), fill=RED)
    elif kind == "f1":
        d.rounded_rectangle([x + 18, gy - 26, x + w - 14, gy - 12], 8, fill=RED)
        d.polygon([(cx - 10, gy - 26), (cx + 22, gy - 44), (cx + 44, gy - 26)], fill=INK)
        d.rectangle([x + w - 34, gy - 48, x + w - 18, gy - 24], fill=INK)
        d.ellipse([x + 34, gy - 22, x + 62, gy + 6], fill=INK)
        d.ellipse([x + w - 66, gy - 22, x + w - 38, gy + 6], fill=INK)
        for r in range(3):
            for c in range(6):
                if (r + c) % 2 == 0:
                    d.rectangle([x + 10 + c * 11, y + 8 + r * 10, x + 21 + c * 11, y + 18 + r * 10], fill=INK)
                else:
                    d.rectangle([x + 10 + c * 11, y + 8 + r * 10, x + 21 + c * 11, y + 18 + r * 10], fill=WHITE)
    elif kind == "football":
        d.rectangle([x, gy - 6, x + w, y + h], fill=GREEN)
        d.ellipse([cx - 17, y + 6, cx + 17, y + 40], fill=WHITE, outline=INK, width=2)
        d.polygon([(cx, y + 16), (cx + 9, y + 23), (cx + 6, y + 33), (cx - 6, y + 33), (cx - 9, y + 23)], fill=INK)
        d.text((x + 12, y + 8), "3-0", font=F(SERIF, 24), fill=WHITE)
    elif kind == "sun":
        d.ellipse([cx - 19, y + 4, cx + 19, y + 42], fill=(250, 170, 40))
        for a in range(8):
            import math
            dx, dy = math.cos(a * .785) * 28, math.sin(a * .785) * 24
            d.line([cx + dx * .8, y + 23 + dy * .8, cx + dx, y + 23 + dy], fill=(240, 130, 30), width=4)
        d.text((cx + 30, y + 12), "40C", font=F(SANSB, 16), fill=RED)
        d.line([x + 20, gy - 4, x + 70, gy - 4], fill=RED, width=5)
        d.line([x + 45, gy - 16, x + 45, gy + 8], fill=RED, width=5)
    elif kind == "plane":
        d.polygon([(x + 16, gy - 30), (x + w - 30, gy - 44), (x + w - 12, gy - 34), (x + 40, gy - 16)], fill=WHITE, outline=INK)
        d.polygon([(cx, gy - 34), (cx + 26, gy - 62), (cx + 40, gy - 60), (cx + 24, gy - 32)], fill=TEAL)
        d.polygon([(x + 22, gy - 32), (x + 34, gy - 58), (x + 48, gy - 34)], fill=RED)
        for i in range(6):
            d.ellipse([x + 60 + i * 18, gy - 40, x + 70 + i * 18, gy - 32], fill=BLUE)
        d.line([x + 24, y + 14, x + w - 24, gy - 8], fill=RED, width=5)
        d.line([x + w - 24, y + 14, x + 24, gy - 8], fill=RED, width=5)

# ---------- heroes: USA / Ukraine / Pakistan ----------
heroes = [
    (1, "USA - JUSTICE", "fort", (196, 214, 232),
     "US executes Fort Hood gunman Nidal Hasan",
     "Firing squad 19:17 UTC - first US military execution since 1961. He killed 13 in 2009.",
     "WHY: a 65-year first, carried out.", "OFFICIAL", BLUE),
    (2, "UKRAINE - WAR", "strike", (52, 62, 84),
     "Russian strikes kill 12+ across Ukraine",
     "123 drones + 25 cruise missiles; Kaniv dam road shut, power cuts spread.",
     "WHY: heaviest toll of the day.", "CONFIRMED", RED),
    (3, "PAKISTAN - SIEGE ENDS", "mine", (238, 214, 178),
     "Reko Diq siege ends: 8 hostages dead",
     "Plus a soldier; 7 gunmen killed, 1,000+ evacuated from the mine site.",
     "WHY: siege closed, toll confirmed.", "CONFIRMED", TEAL),
]
hy, hh, hw = 208, 224, (W - 36) / 3
for i, (n, kick, kind, sky, head, body, why, status, col) in enumerate(heroes):
    x = 12 + i * (hw + 6)
    d.rectangle([x, hy, x + hw, hy + hh], fill=(58, 32, 40), outline=GOLD, width=1)
    scene(x + 4, hy + 4, hw - 8, 96, kind, sky)
    num_badge(x + 20, hy + 20, n, col)
    d.text((x + 10, hy + 104), kick, font=F(SANSB, 12), fill=GOLD)
    yy = para(x + 10, hy + 120, head, SERIF, 21, hw - 20, fill=CREAM, lh=24, maxlines=2)
    yy = para(x + 10, yy + 2, body, SANS, 12, hw - 20, fill=(228, 216, 198), lh=15, maxlines=3)
    d.text((x + 10, hy + hh - 24), why, font=fit(why, SANSB, 11, hw - 118), fill=GOLD)
    chip(x + hw - 104, hy + hh - 27, status, col, size=10)

# ---------- cards 4-13 ----------
cards = [
    (4, "GAMBIA - VOTE", "ballot", (220, 238, 220), "Marble vote: Barrow seeks 3rd term", "1.15M voters, 7 candidates", "CONFIRMED", GREEN),
    (5, "SAUDI - AIR DEFENCE", "missile", (240, 226, 196), "Houthi missile downed over Riyadh", "Third night of attacks reported", "REPORTED", (170, 110, 20)),
    (6, "GAZA - STORMS", "tents", (200, 214, 228), "Winter storms flood tent camps", "12 camps, 1,000+ shelters hit", "REPORTED", BLUE),
    (7, "QATAR - DOHA FORUM", "dome", (222, 232, 238), "Doha Forum opens, AI warning", "Guterres + MI6 chief; 6,750 delegates", "OFFICIAL", TEAL),
    (8, "VENEZUELA - POLITICS", "convoy", (232, 226, 210), "Stones thrown at Machado convoy", "Leader unhurt", "CONFIRMED", (120, 70, 140)),
    (9, "IRAN - GULF CLAIM", "tanker", (214, 232, 240), "IRGC claims 5 tankers exploded", "Claim only - never confirmed", "CLAIM", (170, 110, 20)),
    (10, "F1 - ABU DHABI", "f1", (238, 220, 220), "Hadjar takes first pole", "Qualifying shock in Abu Dhabi", "CONFIRMED", RED),
    (11, "FOOTBALL - ENGLAND", "football", (206, 232, 206), "Chelsea beat 10-man Liverpool 3-0", "Red card turns the match", "CONFIRMED", GREEN),
    (12, "AUSTRALIA - HEAT", "sun", (252, 236, 200), "Sydney fire bans, near 40C", "Extreme heat warnings issued", "OFFICIAL", (200, 110, 20)),
    (13, "INDIA - AVIATION", "plane", (226, 234, 244), "SpiceJet halts scheduled flights", "Grounding runs 5-10 December", "OFFICIAL", BLUE),
]
cy, chh, cw = 440, 104, (W - 24 - 4 * 6) / 5
for i, (n, kick, kind, sky, head, body, status, col) in enumerate(cards):
    x = 12 + (i % 5) * (cw + 6); y = cy + (i // 5) * (chh + 6)
    d.rectangle([x, y, x + cw, y + chh], fill=(240, 226, 196) if i % 2 == 0 else (36, 58, 66), outline=(190, 175, 150), width=1)
    scene(x + 3, y + 3, cw - 6, 44, kind, sky)
    num_badge(x + 16, y + 16, n, col, r=11)
    d.text((x + 7, y + 50), kick, font=fit(kick, SANSB, 9, cw - 14), fill=col if i % 2 == 0 else GOLD)
    yy = para(x + 7, y + 62, head, SANSB, 12, cw - 14, fill=INK if i % 2 == 0 else CREAM, lh=14, maxlines=2)
    para(x + 7, max(yy, y + 88), body, SANS, 9, cw - 14, fill=GREY if i % 2 == 0 else (210, 220, 222), lh=11, maxlines=1)

# ---------- bottom: map (left) + ALSO (dark) ----------
by, bh = 660, 258
mx, mw = 12, 352
d.rectangle([mx, by, mx + mw, by + bh], fill=(20, 66, 82), outline=(150, 135, 110), width=1)
d.rectangle([mx, by, mx + mw, by + 24], fill=TEAL)
d.text((mx + 10, by + 5), "WORLD MAP - PINS 1-13 = PICTURED STORIES", font=fit("WORLD MAP - PINS 1-13 = PICTURED STORIES", SANSB, 12, mw - 20), fill=WHITE)
# simplified whole-world continents (relative coords in map area)
land = [
    [(8,58),(38,34),(78,26),(104,38),(96,62),(78,74),(66,96),(52,108),(40,92),(22,84),(8,74)],          # N America
    [(58,116),(80,112),(92,132),(84,168),(70,196),(58,172),(50,140)],                                   # S America
    [(150,44),(176,32),(200,40),(206,58),(188,66),(172,60),(158,68),(146,58)],                          # Europe
    [(152,84),(188,78),(210,96),(204,140),(186,172),(168,150),(154,118)],                               # Africa
    [(206,40),(258,28),(312,36),(330,58),(306,78),(282,72),(268,96),(246,84),(228,96),(214,72),(204,58)],  # Asia
    [(238,104),(256,100),(252,126),(240,124)],                                                           # SE Asia
    [(282,150),(322,144),(334,168),(312,188),(286,180)],                                                 # Australia
]
for poly in land:
    d.polygon([(mx + px, by + 28 + py) for px, py in poly], fill=(238, 226, 190), outline=(120, 140, 110))
pins = {1:(62,72), 2:(196,50), 3:(238,76), 4:(146,104), 5:(222,92), 6:(208,84), 7:(226,98),
        8:(66,118), 9:(232,88), 10:(230,102), 11:(160,48), 12:(318,172), 13:(250,94)}
pin_col = {1:BLUE, 2:RED, 3:TEAL}
for n, (px, py) in pins.items():
    num_badge(mx + px, by + 28 + py, n, pin_col.get(n, (70, 70, 80)), r=10)
d.text((mx + 10, by + bh - 20), "6 continents: N/S America, Europe, Africa, Asia, Oceania", font=fit("6 continents: N/S America, Europe, Africa, Asia, Oceania", SANSB, 11, mw - 20), fill=CREAM)

also = [
    (14, "Bitcoin drops to ~$40.8-42k, $4.3B liquidations", "DATA"),
    (15, "China Tianwen-2 samples asteroid Kamo'oalewa 03:59 UTC", "OFFICIAL"),
    (16, "DR Congo: Uvira rebel push condemned", "OFFICIAL"),
    (17, "New Zealand recount: Labour short of majority", "OFFICIAL"),
    (18, "Ukraine: Kaniv dam road shut", "CONFIRMED"),
    (19, "Greece: cyber attack on tax portal", "BBC"),
    (20, "Bolivia: diesel strike bites", "REPORTED"),
    (21, "Uganda: bus crash kills 10", "REPORTED"),
    (22, "Italy: PM Meloni in focus", "REPORTED"),
    (23, "Lebanon: Hezbollah vows response", "REPORTED"),
    (24, "India: Modi at summit", "OFFICIAL"),
    (25, "Ukraine ZNPP runs on diesel generators", "IAEA"),
    (26, "Mauritania: boat capsizes", "AFP"),
    (27, "Brazil: Bolsonaro sentence", "REPORTED"),
    (28, "Chess: Sindarov vs Gukesh", "FIDE"),
    (29, "SpaceX launches NROL-132", "OFFICIAL"),
    (30, "Uganda / Sudan: RSF fighting", "REPORTED"),
    (31, "Germany: Mercedes 7B deal", "REPORTED"),
    (32, "France: tourist visa changes", "OFFICIAL"),
    (33, "Wall Street faces market test", "DATA"),
]
ax, aw = 372, W - 372 - 12
d.rectangle([ax, by, ax + aw, by + bh], fill=DARK)
d.text((ax + 12, by + 7), "ALSO ON 5 DECEMBER  (14-33)", font=F(SANSB, 15), fill=GOLD)
d.text((ax + aw - 92, by + 9), "SOURCE ->", font=F(SANSB, 11), fill=(190, 185, 200))
colw = aw / 2
for i, (n, s, src) in enumerate(also):
    x = ax + (i // 10) * colw + 10
    y = by + 34 + (i % 10) * 22
    d.text((x, y), str(n), font=F(SANSB, 12), fill=GOLD)
    d.text((x + 26, y), s, font=fit(s, SANS, 12, colw - 112), fill=CREAM)
    sf = F(SANSB, 10)
    d.text((x + colw - 16 - tw(src, sf), y + 1), src, font=sf, fill=(240, 190, 110))
    if i % 10 < 9:
        d.line([x, y + 19, x + colw - 18, y + 19], fill=(70, 64, 84), width=1)

# ---------- DATE CHECK + footer ----------
dy = by + bh + 8
d.rectangle([12, dy, W - 12, dy + 46], fill=(255, 250, 235), outline=RED, width=2)
d.text((22, dy + 5), "DATE CHECK", font=F(SANSB, 15), fill=RED)
dc1 = "All 33 stories happened or were first reported on Saturday 5 December 2026 (any time zone)."
dc2 = "Left out - not 5 Dec (all 4 Dec): F-16 Hormuz, Fujian tunnel 26, Bolton 6mo, US jobs -6,000, Tunisia 23, Sarov."
d.text((140, dy + 6), dc1, font=fit(dc1, SANSB, 13, W - 170), fill=INK)
d.text((140, dy + 25), dc2, font=fit(dc2, SANS, 12, W - 170), fill=(90, 60, 50))
fy = dy + 54
d.rectangle([0, fy, W, H], fill=MAROON)
foot = "Status legend: CONFIRMED / OFFICIAL = verified  -  REPORTED = reported, not yet confirmed  -  CLAIM = claimed only, never shown as fact  -  DATA = market data"
d.text((18, fy + 8), foot, font=fit(foot, SANSB, 12, 990), fill=CREAM)
d.text((18, fy + 28), "Timeline UTC: 03:59 Tianwen-2 sample  -  17:00 Gambia polls close  -  19:17 Fort Hood execution", font=F(SANS, 12), fill=GOLD)

img.save("entry.png", optimize=True)
print("entry.png written", img.size)
