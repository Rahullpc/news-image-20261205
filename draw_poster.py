#!/usr/bin/env python3
"""Draw the news-image-20261205 poster: one newspaper front page summing up
Saturday 5 December 2026 in 50 stories across 10 regions, each story card
carrying its own small drawn pictogram scene.

Written fresh in this session for the 20261205 edition. stdlib + Pillow only.
Output: entry.png, 1024x1024, <= 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (14, 42, 71)
NAVY_DARK = (9, 30, 52)
GOLD = (201, 162, 39)
GOLD_LT = (226, 190, 84)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (75, 85, 99)
LINE = (203, 213, 225)
RED = (178, 34, 34)
TEAL = (13, 110, 110)
PURPLE = (102, 51, 153)
ORANGE = (180, 83, 9)
GREEN = (21, 101, 52)
BLUE = (29, 78, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def fb(size):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), size)
def fr(size):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), size)

def wrap(draw, text, font, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_lines(draw, text, font, max_w, max_lines, min_size):
    """Shrink font until text fits in max_lines; returns (font, lines)."""
    size = font.size
    while size > min_size:
        f = fb(size) if font is fb(size) else font
        # rebuild with same style: bold fonts come from fb(), regular from fr()
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = fb(size)
    return f, wrap(draw, text, f, max_w)

# ---------------------------------------------------------------- icons ----
# Each icon is a small drawn pictogram inside a coloured rounded square.
# kind -> drawing routine (draw, x0, y0, s) with s = box size.

def _rr(draw, x, y, w, h, r, fill):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill)

def icon_gavel(d, x, y, s, c):
    u = s / 10.0
    d.line([x + 2*u, y + 8*u, x + 8*u, y + 2*u], fill="white", width=max(2, int(u)))
    d.rectangle([x + 1.5*u, y + 1.5*u, x + 4.5*u, y + 3.5*u], fill="white")
    d.rectangle([x + 5.5*u, y + 6.5*u, x + 8.5*u, y + 8.5*u], fill="white")
    d.line([x + 2*u, y + 8.5*u, x + 8*u, y + 8.5*u], fill=GOLD_LT, width=max(2, int(u*0.8)))

def icon_jet(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+6*u), (x+8*u, y+4*u), (x+9.5*u, y+5*u), (x+8*u, y+6*u),
               (x+6*u, y+6*u), (x+5*u, y+8*u), (x+3.5*u, y+6*u)], fill="white")
    d.ellipse([x+7*u, y+4.3*u, x+8.2*u, y+5.7*u], fill=c)
    # waves below
    d.arc([x+1*u, y+8.2*u, x+4*u, y+9.6*u], 0, 180, fill="white", width=max(1, int(u*0.7)))
    d.arc([x+5*u, y+8.2*u, x+8*u, y+9.6*u], 0, 180, fill="white", width=max(1, int(u*0.7)))

def icon_flame(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+5*u, y+1*u), (x+7.5*u, y+5*u), (x+6.5*u, y+6*u), (x+7.5*u, y+8.5*u),
               (x+5*u, y+9.5*u), (x+2.5*u, y+8.5*u), (x+3.5*u, y+6*u), (x+2.5*u, y+5*u)],
              fill=GOLD_LT)
    d.polygon([(x+5*u, y+4.5*u), (x+6.5*u, y+6.5*u), (x+5*u, y+9*u), (x+3.5*u, y+6.5*u)],
              fill="white")

def icon_blast(d, x, y, s, c):
    import math
    cx, cy = x + s/2, y + s/2
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        r = s*0.48 if i % 2 == 0 else s*0.22
        pts.append((cx + r*math.cos(ang), cy + r*math.sin(ang)))
    d.polygon(pts, fill=GOLD_LT)
    d.ellipse([cx-s*0.12, cy-s*0.12, cx+s*0.12, cy+s*0.12], fill="white")

def icon_mountain(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+9*u), (x+4*u, y+2*u), (x+7*u, y+9*u)], fill="white")
    d.polygon([(x+4*u, y+2*u), (x+5*u, y+4*u), (x+3*u, y+4*u)], fill=GOLD_LT)
    d.polygon([(x+5.5*u, y+9*u), (x+8*u, y+4*u), (x+9*u, y+9*u)], fill=(255, 255, 255, 180))
    d.line([x+1*u, y+9*u, x+9*u, y+9*u], fill="white", width=max(2, int(u*0.8)))

def icon_tunnel(d, x, y, s, c):
    u = s / 10.0
    d.pieslice([x+1*u, y+1.5*u, x+9*u, y+10*u], 180, 360, fill="white")
    d.pieslice([x+3*u, y+3.5*u, x+7*u, y+10*u], 180, 360, fill=c)
    d.polygon([(x+5*u, y+5*u), (x+6.2*u, y+7*u), (x+5.8*u, y+8*u), (x+5*u, y+9*u),
               (x+4.2*u, y+8*u), (x+3.8*u, y+7*u)], fill=GOLD_LT)

def icon_mic(d, x, y, s, c):
    u = s / 10.0
    d.rounded_rectangle([x+3.5*u, y+1*u, x+6.5*u, y+5.5*u], radius=u, fill="white")
    d.arc([x+2.5*u, y+3*u, x+7.5*u, y+8*u], 0, 180, fill="white", width=max(2, int(u*0.8)))
    d.line([x+5*u, y+7.5*u, x+5*u, y+9*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+3.5*u, y+9*u, x+6.5*u, y+9*u], fill="white", width=max(2, int(u*0.8)))

def icon_rocket(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+5*u, y+0.8*u), (x+7*u, y+4*u), (x+6.5*u, y+7*u), (x+3.5*u, y+7*u),
               (x+3*u, y+4*u)], fill="white")
    d.ellipse([x+4.4*u, y+3*u, x+5.6*u, y+4.2*u], fill=c)
    d.polygon([(x+3.5*u, y+6*u), (x+2*u, y+8.5*u), (x+3.8*u, y+7.5*u)], fill=GOLD_LT)
    d.polygon([(x+6.5*u, y+6*u), (x+8*u, y+8.5*u), (x+6.2*u, y+7.5*u)], fill=GOLD_LT)
    d.polygon([(x+5*u, y+7*u), (x+6*u, y+9.2*u), (x+4*u, y+9.2*u)], fill=GOLD_LT)

def icon_pill(d, x, y, s, c):
    u = s / 10.0
    d.rounded_rectangle([x+1.5*u, y+3.5*u, x+8.5*u, y+6.5*u], radius=u*1.4, fill="white")
    d.rectangle([x+5*u, y+3.5*u, x+8.5*u, y+6.5*u], fill=GOLD_LT)
    d.line([x+5*u, y+3.5*u, x+5*u, y+6.5*u], fill=c, width=max(1, int(u*0.6)))

def icon_chip(d, x, y, s, c):
    u = s / 10.0
    for i in range(3):
        d.line([x+(2+i*3)*u, y+0.8*u, x+(2+i*3)*u, y+2*u], fill="white", width=max(2, int(u*0.7)))
        d.line([x+(2+i*3)*u, y+8*u, x+(2+i*3)*u, y+9.2*u], fill="white", width=max(2, int(u*0.7)))
        d.line([x+0.8*u, y+(2+i*3)*u, x+2*u, y+(2+i*3)*u], fill="white", width=max(2, int(u*0.7)))
        d.line([x+8*u, y+(2+i*3)*u, x+9.2*u, y+(2+i*3)*u], fill="white", width=max(2, int(u*0.7)))
    d.rectangle([x+2*u, y+2*u, x+8*u, y+8*u], fill="white")
    d.rectangle([x+3.5*u, y+3.5*u, x+6.5*u, y+6.5*u], fill=c)

def icon_shield(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+2*u, y+1.5*u), (x+8*u, y+1.5*u), (x+8*u, y+5*u), (x+5*u, y+9*u),
               (x+2*u, y+5*u)], fill="white")
    d.polygon([(x+5*u, y+3*u), (x+6.2*u, y+4.5*u), (x+5*u, y+7*u), (x+3.8*u, y+4.5*u)],
              fill=c)

def icon_ship(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+6*u), (x+9*u, y+6*u), (x+8*u, y+8.5*u), (x+2*u, y+8.5*u)], fill="white")
    d.rectangle([x+3*u, y+3.5*u, x+5*u, y+6*u], fill=GOLD_LT)
    d.rectangle([x+5.5*u, y+4.5*u, x+7*u, y+6*u], fill="white")
    d.line([x+4*u, y+1.5*u, x+4*u, y+3.5*u], fill="white", width=max(1, int(u*0.6)))

def icon_tent(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+8.5*u), (x+5*u, y+3*u), (x+9*u, y+8.5*u)], fill="white")
    d.polygon([(x+5*u, y+3*u), (x+6.5*u, y+6*u), (x+3.5*u, y+6*u)], fill=c)
    for dx in (2, 5, 8):
        d.line([x+dx*u, y+0.8*u, x+(dx-0.5)*u, y+2.2*u], fill=GOLD_LT, width=max(1, int(u*0.7)))

def icon_ballot(d, x, y, s, c):
    u = s / 10.0
    d.rectangle([x+2*u, y+4*u, x+8*u, y+9*u], fill="white")
    d.rectangle([x+3*u, y+2.5*u, x+7*u, y+4.5*u], fill=GOLD_LT)
    d.line([x+3.5*u, y+7*u, x+4.8*u, y+8.2*u], fill=c, width=max(2, int(u*0.8)))
    d.line([x+4.8*u, y+8.2*u, x+7*u, y+5.5*u], fill=c, width=max(2, int(u*0.8)))

def icon_chat(d, x, y, s, c):
    u = s / 10.0
    d.rounded_rectangle([x+1*u, y+2*u, x+7*u, y+6*u], radius=u, fill="white")
    d.polygon([(x+2.5*u, y+6*u), (x+2.5*u, y+8*u), (x+4*u, y+6*u)], fill="white")
    d.rounded_rectangle([x+4*u, y+4.5*u, x+9*u, y+8.5*u], radius=u, fill=GOLD_LT)
    d.polygon([(x+7.5*u, y+8.5*u), (x+7.5*u, y+9.5*u), (x+6*u, y+8.5*u)], fill=GOLD_LT)

def icon_eye(d, x, y, s, c):
    u = s / 10.0
    d.ellipse([x+1*u, y+3.5*u, x+9*u, y+6.5*u], outline="white", width=max(2, int(u*0.8)))
    d.ellipse([x+3.8*u, y+3.8*u, x+6.2*u, y+6.2*u], fill="white")
    d.ellipse([x+4.4*u, y+4.4*u, x+5.6*u, y+5.6*u], fill=c)

def icon_boat(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1.5*u, y+6.5*u), (x+8.5*u, y+6.5*u), (x+7*u, y+8.5*u), (x+3*u, y+8.5*u)],
              fill="white")
    d.polygon([(x+5*u, y+1*u), (x+5*u, y+6*u), (x+8*u, y+6*u)], fill=GOLD_LT)
    d.arc([x+1*u, y+8.8*u, x+4*u, y+9.8*u], 0, 180, fill="white", width=max(1, int(u*0.6)))
    d.arc([x+6*u, y+8.8*u, x+9*u, y+9.8*u], 0, 180, fill="white", width=max(1, int(u*0.6)))

def icon_check(d, x, y, s, c):
    u = s / 10.0
    d.ellipse([x+1*u, y+1*u, x+9*u, y+9*u], outline="white", width=max(2, int(u)))
    d.line([x+3*u, y+5.2*u, x+4.6*u, y+6.8*u], fill="white", width=max(2, int(u*0.9)))
    d.line([x+4.6*u, y+6.8*u, x+7.2*u, y+3.2*u], fill="white", width=max(2, int(u*0.9)))

def icon_scales(d, x, y, s, c):
    u = s / 10.0
    d.line([x+5*u, y+1.5*u, x+5*u, y+8.5*u], fill="white", width=max(2, int(u*0.7)))
    d.line([x+2*u, y+3*u, x+8*u, y+3*u], fill="white", width=max(2, int(u*0.7)))
    d.line([x+1*u, y+1.5*u, x+9*u, y+1.5*u], fill="white", width=max(2, int(u*0.7)))
    d.polygon([(x+1*u, y+3*u), (x+3*u, y+3*u), (x+2*u, y+5.5*u)], fill=GOLD_LT)
    d.polygon([(x+7*u, y+3*u), (x+9*u, y+3*u), (x+8*u, y+5.5*u)], fill=GOLD_LT)
    d.line([x+3*u, y+8.5*u, x+7*u, y+8.5*u], fill="white", width=max(2, int(u*0.7)))

def icon_megaphone(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1.5*u, y+4*u), (x+6*u, y+2*u), (x+6*u, y+8*u), (x+1.5*u, y+6*u)], fill="white")
    d.rectangle([x+6*u, y+2*u, x+8.5*u, y+8*u], fill=GOLD_LT)
    d.line([x+3*u, y+6*u, x+3*u, y+9*u], fill="white", width=max(2, int(u*0.7)))

def icon_plane(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+4*u), (x+9*u, y+2*u), (x+5*u, y+6*u), (x+4*u, y+9*u),
               (x+3.5*u, y+6*u)], fill="white")
    d.line([x+1*u, y+4*u, x+5*u, y+6*u], fill=c, width=max(1, int(u*0.5)))

def icon_chart(d, x, y, s, c):
    u = s / 10.0
    d.line([x+1.5*u, y+2*u, x+4*u, y+5*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+4*u, y+5*u, x+6*u, y+3.5*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+6*u, y+3.5*u, x+8.5*u, y+7*u], fill="white", width=max(2, int(u*0.8)))
    d.polygon([(x+8.5*u, y+7*u), (x+8.5*u, y+5*u), (x+6.8*u, y+7*u)], fill=GOLD_LT)
    d.line([x+1.5*u, y+8.5*u, x+8.5*u, y+8.5*u], fill="white", width=max(1, int(u*0.6)))

def icon_monitor(d, x, y, s, c):
    u = s / 10.0
    d.rectangle([x+1.5*u, y+2*u, x+8.5*u, y+7*u], outline="white", width=max(2, int(u*0.8)))
    d.line([x+5*u, y+7*u, x+5*u, y+9*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+3*u, y+9*u, x+7*u, y+9*u], fill="white", width=max(2, int(u*0.8)))
    d.text((x+4.2*u, y+3*u), "!", font=fb(int(u*3)), fill=GOLD_LT)

def icon_passport(d, x, y, s, c):
    u = s / 10.0
    d.rounded_rectangle([x+2*u, y+1.5*u, x+8*u, y+8.5*u], radius=u*0.8, fill="white")
    d.ellipse([x+3.5*u, y+3*u, x+6.5*u, y+6*u], outline=c, width=max(2, int(u*0.7)))
    d.line([x+3*u, y+7.5*u, x+7*u, y+7.5*u], fill=c, width=max(1, int(u*0.6)))

def icon_columns(d, x, y, s, c):
    u = s / 10.0
    d.polygon([(x+1*u, y+3*u), (x+5*u, y+1*u), (x+9*u, y+3*u)], fill="white")
    for cx in (2.2, 4.2, 6.2, 8.0):
        d.rectangle([x+cx*u, y+3.8*u, x+(cx+0.8)*u, y+8*u], fill="white")
    d.rectangle([x+1*u, y+8*u, x+9*u, y+9*u], fill=GOLD_LT)

def icon_sample(d, x, y, s, c):
    # asteroid (lumpy rock) + sampling scoop arm
    u = s / 10.0
    d.ellipse([x+1.2*u, y+3*u, x+7*u, y+9*u], fill="white")
    d.ellipse([x+2.6*u, y+4.2*u, x+3.8*u, y+5.4*u], fill=c)
    d.ellipse([x+4.6*u, y+6*u, x+5.6*u, y+7*u], fill=c)
    d.ellipse([x+3.4*u, y+6.8*u, x+4.2*u, y+7.6*u], fill=c)
    d.line([x+6*u, y+1*u, x+7.6*u, y+3.4*u], fill=GOLD_LT, width=max(2, int(u*0.8)))
    d.polygon([(x+7.2*u, y+3*u), (x+9*u, y+3.6*u), (x+7.6*u, y+4.6*u)], fill=GOLD_LT)

def icon_pot(d, x, y, s, c):
    # cooking pot with steam (community kitchen)
    u = s / 10.0
    d.arc([x+3.5*u, y+1*u, x+5*u, y+3*u], 0, 180, fill="white", width=max(1, int(u*0.6)))
    d.arc([x+5.5*u, y+0.8*u, x+7*u, y+2.8*u], 0, 180, fill="white", width=max(1, int(u*0.6)))
    d.rounded_rectangle([x+1.5*u, y+3.5*u, x+8.5*u, y+8*u], radius=u*0.8, fill="white")
    d.line([x+1*u, y+4.5*u, x+1.5*u, y+4.5*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+8.5*u, y+4.5*u, x+9*u, y+4.5*u], fill="white", width=max(2, int(u*0.8)))
    d.line([x+3*u, y+9*u, x+7*u, y+9*u], fill=GOLD_LT, width=max(2, int(u*0.8)))

def icon_train(d, x, y, s, c):
    u = s / 10.0
    d.rounded_rectangle([x+1.5*u, y+2*u, x+8.5*u, y+7.5*u], radius=u*0.8, fill="white")
    d.rectangle([x+2.5*u, y+3*u, x+4.2*u, y+4.6*u], fill=c)
    d.rectangle([x+5.8*u, y+3*u, x+7.5*u, y+4.6*u], fill=c)
    d.line([x+1.5*u, y+5.6*u, x+8.5*u, y+5.6*u], fill=c, width=max(1, int(u*0.6)))
    d.ellipse([x+2.6*u, y+7.5*u, x+4*u, y+8.9*u], fill=GOLD_LT)
    d.ellipse([x+6*u, y+7.5*u, x+7.4*u, y+8.9*u], fill=GOLD_LT)

def icon_dog(d, x, y, s, c):
    # dachshund side profile (long body, short legs)
    u = s / 10.0
    d.ellipse([x+1*u, y+3*u, x+8.5*u, y+6.5*u], fill="white")
    d.ellipse([x+7.5*u, y+2*u, x+9.3*u, y+4*u], fill="white")
    d.polygon([(x+8.2*u, y+2*u), (x+9*u, y+0.8*u), (x+9.3*u, y+2.6*u)], fill="white")
    d.ellipse([x+8.6*u, y+2.8*u, x+9.2*u, y+3.4*u], fill=c)
    d.line([x+1*u, y+4.5*u, x+0.4*u, y+3*u], fill="white", width=max(1, int(u*0.7)))
    for lx in (2.2, 3.6, 6.4, 7.8):
        d.line([x+lx*u, y+6.2*u, x+lx*u, y+8.5*u], fill="white", width=max(1, int(u*0.7)))

def icon_flag(d, x, y, s, c):
    u = s / 10.0
    d.line([x+2.5*u, y+1*u, x+2.5*u, y+9*u], fill="white", width=max(2, int(u*0.8)))
    d.polygon([(x+2.5*u, y+1*u), (x+8.5*u, y+2.5*u), (x+2.5*u, y+5*u)], fill=GOLD_LT)
    d.ellipse([x+4*u, y+2.6*u, x+5.2*u, y+3.8*u], fill=c)

ICONS = {
    "gavel": icon_gavel, "jet": icon_jet, "flame": icon_flame, "blast": icon_blast,
    "mountain": icon_mountain, "tunnel": icon_tunnel, "mic": icon_mic,
    "rocket": icon_rocket, "pill": icon_pill, "chip": icon_chip, "shield": icon_shield,
    "ship": icon_ship, "tent": icon_tent, "ballot": icon_ballot, "chat": icon_chat,
    "eye": icon_eye, "boat": icon_boat, "check": icon_check, "scales": icon_scales,
    "megaphone": icon_megaphone, "plane": icon_plane, "chart": icon_chart,
    "monitor": icon_monitor, "passport": icon_passport, "columns": icon_columns,
    "flag": icon_flag, "sample": icon_sample, "pot": icon_pot,
    "train": icon_train, "dog": icon_dog,
}

# Region colours (continent groups)
REGION_COLOR = {
    "USA": BLUE, "MIDDLE EAST": RED, "UKRAINE": TEAL, "RUSSIA": PURPLE,
    "PAKISTAN": ORANGE, "CHINA": RED, "SPACE": NAVY, "HEALTH": GREEN,
    "TECH": NAVY, "SAUDI ARABIA": RED, "UAE": RED, "GAZA": RED,
    "THE GAMBIA": ORANGE, "QATAR": RED, "UK": TEAL, "TUNISIA": ORANGE,
    "NEW ZEALAND": GREEN, "BRAZIL": GREEN, "VENEZUELA": GREEN,
    "CUBA": GREEN, "ARGENTINA": GREEN, "GREECE": TEAL, "FRANCE": TEAL,
    "BELGIUM": TEAL, "GERMANY": TEAL, "MEXICO": GREEN, "SUDAN": ORANGE,
    "SYRIA": RED,
}

# ---------------------------------------------------------------- data ------
# (region, headline, summary, icon, icon_bg)
HERO = [
    ("USA", "HASAN EXECUTED",
     "First US military firing-squad execution since WWII; Nidal Hasan pronounced dead at 1:17 p.m. after the Supreme Court cleared the way.",
     "gavel", NAVY),
    ("MIDDLE EAST", "IRAN CLAIMS FRIENDLY FIRE",
     "Iran says a US F-16 shot down the jet lost near Hormuz; Washington opens a friendly-fire probe after the pilot's rescue.",
     "jet", RED),
]
MEDIUM = [
    ("UKRAINE", "KYIV HIT AGAIN",
     "Russian missiles kill 12 across Ukraine; an Oasis mall strike kills 4 and the Dnipro dam is targeted.",
     "flame", TEAL),
    ("UKRAINE", "42 HELD IN SABOTAGE PROBE",
     "Ukraine and Poland detain 42 in a sabotage probe; Kyiv blames Russian networks.",
     "shield", TEAL),
    ("PAKISTAN", "8 KILLED, 30 HOSTAGES",
     "Gunmen storm a copper-gold mine camp; a rescue effort is under way.",
     "mountain", ORANGE),
    ("CHINA", "TUNNEL FIRE KILLS 26",
     "A truck fire in a highway tunnel; the deadliest road disaster of the day.",
     "tunnel", RED),
    ("USA", "MANGIONE SEEKS 25 YEARS",
     "Mangione asks a judge for no more than 25 years in the CEO killing case; prosecutors seek life.",
     "scales", BLUE),
    ("USA", "WALTZ TO PRESS ROOM",
     "Trump names UN envoy Mike Waltz press secretary from 1 January.",
     "mic", BLUE),
    ("SPACE", "ASTEROID SAMPLED",
     "Tianwen-2 grabs rock from Kamo'oalewa, the smallest body ever sampled; samples due back in 2027.",
     "sample", NAVY),
    ("TECH", "QWEN4 SHIPS 1M CONTEXT",
     "Alibaba's Qwen4-35B-A3B ships with 1M-token context; Google's MedGemma 2 goes generally available.",
     "chip", NAVY),
    ("TECH", "CLOUDFLARE GOES QUANTUM",
     "Cloudflare begins its post-quantum migration; Anthropic and OpenAI aim to finish theirs by June 2027.",
     "shield", NAVY),
]
SMALL = [
    ("SAUDI ARABIA", "RIYADH HITS BACK",
     "Saudi announces a military response to Houthi attacks.", "shield", RED),
    ("UAE", "TANKER ATTACKED",
     "Tanker fire after a security incident near Fujairah; crew safe.", "ship", RED),
    ("GAZA", "CAMPS FLOODED",
     "Rain floods displacement camps; 40,000 shelters damaged.", "tent", RED),
    ("THE GAMBIA", "GAMBIA VOTES",
     "Voters choose a president as Barrow seeks a third term.", "ballot", ORANGE),
    ("QATAR", "NO EXIT STRATEGY",
     "Leaders at Doha Forum fault an unclear US-Iran exit plan.", "chat", RED),
    ("UK", "SPY CHIEF WARNS ON AI",
     "Metreweli warns of AI risks, cyber disruption and Russian threats.", "eye", TEAL),
    ("SUDAN", "SUDAN'S KITCHENS",
     "Community kitchens keep feeding war-hit Sudan as aid runs thin.", "pot", ORANGE),
    ("NEW ZEALAND", "LABOUR KEEPS SEAT",
     "A judicial recount confirms Labour's win in a close electorate.", "check", GREEN),
    ("BRAZIL", "COURT WEIGHS BOLSONARO",
     "Supreme Court reviews a sentencing law that could affect Bolsonaro.", "scales", GREEN),
    ("VENEZUELA", "CONVOY ATTACKED",
     "Objects thrown at Maria Corina Machado's opposition convoy.", "megaphone", GREEN),
    ("SYRIA", "SYRIA RAIL STUDY",
     "Syria studies restoring its railway as 3M+ refugees return.", "train", RED),
    ("MEXICO", "80 LURED TO RUSSIAN ARMY",
     "Over 80 Mexican men were deceived by Russian recruitment ads.", "flag", GREEN),
    ("GREECE", "TAX PORTAL DOWN",
     "The government takes its tax portal offline after a cyberattack.", "monitor", TEAL),
    ("FRANCE", "VISAS TO BE HALVED",
     "Paris plans to halve Russian tourist visas in 2027.", "passport", TEAL),
    ("BELGIUM", "COALITION ON EDGE",
     "De Wever calls renewed talks Monday to avoid a collapse.", "columns", TEAL),
    ("GERMANY", "AFD EYES PREMIER",
     "The AfD seeks its first state premier in Saxony-Anhalt.", "flag", TEAL),
]
STRIPS = [
    ("MARKETS", "DOW 50,761 -0.8%  ·  S&P 7,297 -1.5%  ·  NASDAQ -2.4%  ·  TSMC DENIES NEW $100BN  ·  WEF OFFERS LAGARDE CHAIR"),
    ("SPORT", "CHELSEA 3-0 LIVERPOOL  ·  MAN UTD 3-1 COVENTRY  ·  VILLA 3-3 PALACE  ·  BRENTFORD 1-1 MAN CITY  ·  LEEDS 2-1 IPSWICH  ·  BARCA 4-1 CELTA"),
    ("ALSO", "NATO INTERCEPTS BACKED  ·  SOUTH CHINA SEA CLASH  ·  PAPUA UNREST  ·  NIGERIA ATTACKS  ·  29 CIVILIANS RETURN  ·  BETHLEHEM CHRISTMAS"),
    ("MORE", "FRANCE PROTESTS  ·  UK COFFIN MARCH  ·  DACHSHUNDS PARADE  ·  FORTNITE'S NEXT ERA  ·  BANGLADESH HOSTAGES  ·  WORLD BANK EYES $100BN"),
]

STORY_COUNT = len(HERO) + len(MEDIUM) + len(SMALL) + sum(
    s[1].count("·") + 1 for s in STRIPS)
assert STORY_COUNT == 50, STORY_COUNT

# ---------------------------------------------------------------- draw -------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 8                      # side margin
CW = W - 2 * M             # content width = 1008

# --- masthead ---
d.rectangle([0, 0, W, 82], fill=NAVY)
d.rectangle([0, 82, W, 84], fill=GOLD)
title = "THE WORLD IN ONE DAY"
tf = fb(44)
tw = d.textlength(title, font=tf)
d.text(((W - tw) / 2, 6), title, font=tf, fill=(255, 255, 255))
date_line = "SATURDAY, 5 DECEMBER 2026"
df = fb(19)
dw = d.textlength(date_line, font=df)
d.text(((W - dw) / 2, 54), date_line, font=df, fill=GOLD_LT)

# --- subline ---
sub = "50 STORIES  ·  6 CONTINENTS  ·  27 DRAWN SCENES  ·  ALL FROM SATURDAY 5 DECEMBER 2026"
sf = fb(13)
d.text((M, 90), sub, font=sf, fill=NAVY)
no = "No. 339"
nf = fb(13)
d.text((W - M - d.textlength(no, font=nf), 90), no, font=nf, fill=RED)

def draw_card(x, y, w, h, region, headline, summary, icon, bg, size_kind):
    """size_kind: hero | medium | small"""
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD, outline=LINE, width=1)
    if size_kind == "hero":
        icon_s, pad, tag_s, head_s, body_s = 84, 10, 11, 20, 13
        head_lines, body_lines = 2, 3
    elif size_kind == "medium":
        icon_s, pad, tag_s, head_s, body_s = 56, 9, 10, 16, 11.5
        head_lines, body_lines = 2, 3
    else:
        icon_s, pad, tag_s, head_s, body_s = 44, 7, 9, 13, 11
        head_lines, body_lines = 2, 2
    ix, iy = x + pad, y + (h - icon_s) // 2
    _rr(d, ix, iy, icon_s, icon_s, 8, bg)
    ICONS[icon](d, ix, iy, icon_s, bg)
    tx = ix + icon_s + pad
    tw_ = x + w - pad - tx
    # tag
    col = REGION_COLOR.get(region, NAVY)
    tag_f = fb(tag_s)
    d.text((tx, y + pad), region, font=tag_f, fill=col)
    ty = y + pad + tag_s + 3
    # headline (shrink if needed)
    hs = head_s
    while hs > 10:
        hf = fb(hs)
        lines = wrap(d, headline, hf, tw_)
        if len(lines) <= head_lines:
            break
        hs -= 1
    if len(lines) > head_lines:
        print("WARN headline truncated:", headline)
    for i, ln in enumerate(lines[:head_lines]):
        d.text((tx, ty + i * (hs + 2)), ln, font=hf, fill=INK)
    hy = ty + min(len(lines), head_lines) * (hs + 2) + 2
    # summary
    bs = body_s
    while bs > 9:
        bf_ = fr(int(bs)) if bs == int(bs) else fr(int(bs))
        blines = wrap(d, summary, bf_, tw_)
        if len(blines) <= body_lines:
            break
        bs -= 0.5
    bf_ = fr(int(bs))
    blines = wrap(d, summary, bf_, tw_)
    if len(blines) > body_lines:
        print("WARN summary truncated:", headline, "->", blines[body_lines:])
    for i, ln in enumerate(blines[:body_lines]):
        d.text((tx, hy + i * (int(bs) + 3)), ln, font=bf_, fill=MUTED)

# --- hero row (2 cards) ---
y = 108
hw = (CW - 8) // 2
for i, (region, head, summ, icon, bg) in enumerate(HERO):
    draw_card(M + i * (hw + 8), y, hw, 132, region, head, summ, icon, bg, "hero")

# --- medium rows (3 x 3) ---
mw = (CW - 16) // 3
y = 246
for r in range(3):
    for c in range(3):
        region, head, summ, icon, bg = MEDIUM[r * 3 + c]
        draw_card(M + c * (mw + 8), y, mw, 106, region, head, summ, icon, bg, "medium")
    y += 112

# --- small rows (4 x 4) ---
sw = (CW - 24) // 4
y = 582
for r in range(4):
    for c in range(4):
        region, head, summ, icon, bg = SMALL[r * 4 + c]
        draw_card(M + c * (sw + 8), y, sw, 78, region, head, summ, icon, bg, "small")
    y += 84

# --- bottom strips ---
sy = 918
for label, text in STRIPS:
    d.rectangle([M, sy, W - M, sy + 20], fill=NAVY)
    lf = fb(11)
    d.text((M + 8, sy + 4), label, font=lf, fill=GOLD_LT)
    lx = M + 8 + d.textlength(label, font=lf) + 10
    tf2 = fr(11)
    d.text((lx, sy + 4), text, font=tf2, fill=(255, 255, 255))
    sy += 24

# --- footer ---
foot = "All stories from Saturday 5 December 2026  ·  Sources: AP, Reuters, NYT, BLS, AFP, Yonhap, WSJ, CNSA, BBC"
ff = fr(11)
d.text(((W - d.textlength(foot, font=ff)) / 2, 1011), foot, font=ff, fill=INK)

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes;", img.size, "; stories:", STORY_COUNT)
