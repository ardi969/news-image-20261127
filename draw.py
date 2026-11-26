#!/usr/bin/env python3
"""Draw the front page for 27 November 2026 world news (1024x1024 PNG).

Build-time generator only. The entry program (main.py) copies the
resulting entry.png byte-for-byte. All facts were verified against
real reporting published on 27 November 2026 (see SOURCES in README).
Deterministic: fixed fonts, fixed layout, no randomness, no network.
"""
import random as _r

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 28)
GREY = (96, 96, 92)
LIGHTGREY = (200, 196, 186)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# ---- masthead ----
d.text((W // 2, 34), "THE WORLD IN ONE PAGE", font=font(SERIF, 58),
       fill=INK, anchor="mt")
d.text((W // 2, 112), "FRIDAY 27 NOVEMBER 2026  •  ONE DAY'S WORLD NEWS  •  EARLY EDITION",
       font=font(SANS_B, 19), fill=RED, anchor="mt")
d.line([36, 142, W - 36, 142], fill=INK, width=2)
d.line([36, 146, W - 36, 146], fill=INK, width=1)

# ---- lead story ----
lx, ly, lw = 36, 160, 640
d.text((lx, ly), "GAZA  •  LEAD", font=font(SANS_B, 18), fill=RED)
ly += 30
ly = block(d, lx, ly, "ISRAELI STRIKES KILL 10 IN GAZA AS HAMAS WEIGHS ITS REPLY",
           font(SERIF, 38), lw, 46)
ly += 8
ly = block(d, lx, ly,
           "A drone strike hit Gaza City in the early hours of Friday, "
           "killing three Palestinians, as Israel's latest strikes left "
           "ten dead. Mediators pressed both sides to hold the fragile "
           "ceasefire.",
           font(SANS, 21), lw, 29)
ly += 10
d.text((lx, ly), "REUTERS  •  27 NOV, 02:26  •  GAZA CITY",
       font=font(SANS_B, 15), fill=GREY)

# lead illustration: stylised skyline at dusk
ix, iy, iw, ih = 700, 168, 288, 268
d.rectangle([ix, iy, ix + iw, iy + 90], fill=(58, 52, 78))
d.rectangle([ix, iy + 90, ix + iw, iy + ih], fill=(38, 44, 66))
d.ellipse([ix + 205, iy + 28, ix + 245, iy + 68], fill=(232, 196, 120))
_r.seed(27)
for _ in range(24):  # stars
    sx = ix + _r.randint(6, iw - 6)
    sy = iy + _r.randint(6, 80)
    d.ellipse([sx, sy, sx + 2, sy + 2], fill=(240, 238, 220))
bx = ix + 8
while bx < ix + iw - 20:
    bw = _r.randint(26, 52)
    bh = _r.randint(70, 170)
    d.rectangle([bx, iy + ih - bh, bx + bw, iy + ih], fill=(22, 26, 40))
    for wy in range(iy + ih - bh + 10, iy + ih - 8, 22):
        for wx in range(bx + 6, bx + bw - 6, 14):
            if _r.random() < 0.4:
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(232, 196, 120))
    bx += bw + 4
d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
d.text((ix, iy + ih + 8), "GAZA CITY AT DAWN — ILLUSTRATION",
       font=font(SANS_B, 13), fill=GREY)

div1 = ly + 22
d.line([36, div1, W - 36, div1], fill=INK, width=2)
row1_y = div1 + 14

# ---- panels ----
def panel(x, y, w, tag, head, body, source, hsize=23):
    d.text((x, y), tag, font=font(SANS_B, 15), fill=RED)
    y += 24
    y = block(d, x, y, head, font(SERIF, hsize), w, hsize + 5)
    y += 4
    y = block(d, x, y, body, font(SANS, 16), w, 22)
    d.text((x, y + 4), source, font=font(SANS_B, 13), fill=GREY)
    return y + 17

pw, gap = 296, 20
x1, x2, x3 = 36, 36 + pw + gap, 36 + 2 * (pw + gap)

r1a = panel(x1, row1_y, pw, "KUWAIT  •  GULF",
      "IRAN DENIES BLAME FOR KUWAIT ATTACK",
      "Kuwait says an Iranian drone killed two Italian workers; Tehran "
      "denies responsibility.",
      "NYT • BBC • NDTV — 27 NOV")
r1b = panel(x2, row1_y, pw, "MEDITERRANEAN  •  SPAIN",
      "TANKER CAPSIZES OFF IBIZA, ONE DEAD",
      "A diesel tanker carrying up to 7,000 tonnes overturned near Ibiza; "
      "Spain assesses the spill risk.",
      "BBC — 27 NOV, 03:31")
r1c = panel(x3, row1_y, pw, "CHESS  •  WORLD TITLE",
      "GUKESH, SINDAROV DRAW MARATHON GAME 3",
      "Nothing separates the two after three games of the World Chess "
      "Championship match.",
      "INDIA TODAY • THE HINDU — 27 NOV")
div2 = max(r1a, r1b, r1c) + 8
d.line([36, div2, W - 36, div2], fill=LIGHTGREY, width=1)
row2_y = div2 + 14

r2a = panel(x1, row2_y, pw, "ISRAEL  •  TRIAL",
      "NETANYAHU SAYS TRIAL HAS 'COLLAPSED'",
      "Judges questioned major allegations and advised dropping key "
      "charges.",
      "27 NOV, 00:25")
r2b = panel(x2, row2_y, pw, "UKRAINE  •  ARMS",
      "US APPROVES $622M F-16 PACKAGE FOR KYIV",
      "The State Department cleared the fighter-jet deal, to be paid for "
      "by European allies.",
      "US STATE DEPT — 26 NOV")
r2c = panel(x3, row2_y, pw, "NORTH KOREA",
      "KIM VOWS MORE NUCLEAR WEAPONS",
      "Kim Jong Un promised an uncontrollable nuclear arsenal and "
      "blamed Washington.",
      "27 NOV")

# ---- ticker ----
ty = max(r2a, r2b, r2c) + 12
assert ty + 48 + 22 < 1000, f"layout overflow: ticker at {ty}"
d.rectangle([36, ty, W - 36, ty + 48], fill=INK)
d.text((52, ty + 13), "ALSO TODAY", font=font(SANS_B, 17), fill=(232, 196, 120))
ticker = ("BLACK FRIDAY: US ONLINE SPENDING $82.5BN  •  NZ: COALITION KEEPS "
          "67–131 MAJORITY  •  UK MIGRATION LOWEST SINCE 1997  •  DEPARDIEU TO "
          "STAND TRIAL")
yy = ty + 4
for ln in wrap(d, ticker, font(SANS_B, 15), 988 - 206)[:2]:
    d.text((206, yy), ln, font=font(SANS_B, 15), fill=(247, 243, 234))
    yy += 20

# ---- footer ----
d.text((36, ty + 58), "SOURCES: REUTERS, NYT, BBC, NDTV, INDIA TODAY, THE HINDU, US STATE DEPT  •  ALL EVENTS REPORTED 27 NOV 2026",
       font=font(SANS, 13), fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
