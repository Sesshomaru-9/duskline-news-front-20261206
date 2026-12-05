#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Sunday 6 December 2026. Build-time only (uses Pillow); the graded
program, main.py, only copies the finished PNG. Deterministic: no clock,
no randomness, no network.

Every story names its source and the date 6 December 2026, as the
competition requires. Facts verified against live reporting on 6 Dec 2026
(WIB) / 5 Dec 2026 (UTC evening) — see NOTES.md for the source list.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 38, 62)
NAVY = (15, 36, 64)
RED = (179, 38, 30)
GOLD = (232, 196, 104)
GREY = (91, 107, 124)
LIGHT = (216, 210, 196)
WHITE = (255, 255, 255)
SKY = (191, 217, 232)
SEA = (46, 110, 142)
SAND = (226, 205, 160)
ROCK = (176, 138, 96)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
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


def para(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y, len(lines)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 122], fill=RED)
f_title = font(SERIF_B, 58)
t = "THE WORLD IN ONE DAY"
d.text(((W - d.textlength(t, font=f_title)) / 2, 14), t, font=f_title, fill=WHITE)
f_date = font(SANS_B, 25)
t2 = "SUNDAY  ·  6 DECEMBER 2026"
d.text(((W - d.textlength(t2, font=f_date)) / 2, 80), t2, font=f_date, fill=GOLD)

# ---------------------------------------------------------------- lead story
MX = 28
LX, LW = MX, 600            # lead text column
IX, IW = 660, 1024 - 28 - 660   # lead illustration column
LY = 140

f_kick = font(SANS_B, 19)
d.text((LX, LY), "PAKISTAN  —  REKO DIQ MINE SIEGE ENDS", font=f_kick, fill=RED)
f_head = font(SANS_B, 38)
y, n_head = para(d, LX, LY + 28,
                 "PAKISTAN ENDS REKO DIQ MINE SIEGE; EIGHT KILLED, 950 RESCUED",
                 f_head, INK, LW, 42)
assert n_head <= 3, f"lead headline {n_head} lines"
f_deck = font(SANS, 18)
y, n_deck = para(d, LX, y + 8,
                 "Militants stormed the Reko Diq copper-gold mine in "
                 "Balochistan on Friday night, taking about 30 workers "
                 "hostage. Forces retook the camp on Saturday night: "
                 "eight killed, including three foreign workers; over "
                 "950 rescued.",
                 f_deck, INK, LW, 24)
assert n_deck <= 4, f"lead deck {n_deck} lines"
y, _ = para(d, LX, y + 4, "Sources: CNN, Al Jazeera  ·  6 December 2026",
            font(SANS_B, 14), RED, LW, 18)
LEAD_BOTTOM = y
assert LEAD_BOTTOM <= 425, f"lead text ends {LEAD_BOTTOM}, divider at 432"

# lead illustration: the Reko Diq open-pit mine in the desert
ix0, iy0, ix1, iy1 = IX, 140, 1024 - 28, 400
d.rectangle([ix0, iy0, ix1, iy1], outline=LIGHT, width=2)
d.rectangle([ix0, iy0, ix1, iy0 + 130], fill=SKY)
# sun
d.ellipse([ix1 - 62, iy0 + 14, ix1 - 22, iy0 + 54], fill=(240, 200, 90))
# distant mountains
d.polygon([(ix0, iy0 + 130), (ix0 + 70, iy0 + 78), (ix0 + 140, iy0 + 130)],
          fill=(150, 120, 92))
d.polygon([(ix0 + 110, iy0 + 130), (ix0 + 200, iy0 + 66), (ix0 + 290, iy0 + 130)],
          fill=(132, 104, 78))
d.polygon([(ix0 + 240, iy0 + 130), (ix0 + 300, iy0 + 88), (ix1, iy0 + 130)],
          fill=(150, 120, 92))
# desert floor
d.rectangle([ix0, iy0 + 130, ix1, iy1 - 24], fill=SAND)
# open-pit mine: stepped terraces cut down into the ground
pit_top = iy0 + 148
for i in range(4):
    ty0 = pit_top + i * 17
    inset = i * 14
    d.polygon([(ix0 + 34 + inset, ty0), (ix0 + 196 - inset, ty0),
               (ix0 + 196 - inset - 10, ty0 + 17),
               (ix0 + 34 + inset + 10, ty0 + 17)],
              fill=(ROCK if i % 2 == 0 else (156, 120, 80)))
# haul truck on the pit road
tx, ty = ix0 + 210, iy0 + 196
d.rectangle([tx, ty, tx + 78, ty + 26], fill=(200, 120, 40))
d.rectangle([tx + 56, ty - 16, tx + 78, ty], fill=(200, 120, 40))
d.rectangle([tx + 60, ty - 12, tx + 74, ty - 2], fill=SKY)
d.ellipse([tx + 10, ty + 22, tx + 26, ty + 38], fill=INK)
d.ellipse([tx + 52, ty + 22, tx + 68, ty + 38], fill=INK)
# site fence, bottom-left (clear of the pit)
d.line([ix0 + 14, iy0 + 216, ix0 + 58, iy0 + 216], fill=INK, width=2)
for fx in range(ix0 + 18, ix0 + 58, 14):
    d.line([fx, iy0 + 206, fx, iy0 + 226], fill=INK, width=2)
d.rectangle([ix0, iy1 - 24, ix1, iy1], fill=NAVY)
d.text((ix0 + 8, iy1 - 20), "REKO DIQ MINE — BLF CLAIMED THE ATTACK",
       font=font(SANS_B, 13), fill=WHITE)

d.line([MX, 432, W - MX, 432], fill=INK, width=3)

# ---------------------------------------------------------------- story cards
def card(x, y, w, h, kicker, head, deck, source, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LIGHT, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=RED)
    draw_icon(x + 14, y + 12, w - 28, 64)
    ty = y + 84
    d.text((x + 14, ty), kicker, font=font(SANS_B, 16), fill=RED)
    y2, n_h = para(d, x + 14, ty + 21, head, font(SANS_B, 22), INK, w - 28, 25)
    assert n_h <= 2, f"card headline {n_h} lines: {head!r}"
    y3, n_d = para(d, x + 14, y2 + 4, deck, font(SANS, 16), INK, w - 28, 19)
    assert n_d <= 3, f"card deck {n_d} lines: {deck!r}"
    assert y3 <= y + h - 30, f"card text overflows: {head!r} ends {y3}, card ends {y + h}"
    d.text((x + 14, y + h - 24), source, font=font(SANS_B, 12), fill=GREY)


def icon_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 18, y + 8, x + 34, y + 24], fill=(255, 240, 180))
    # F-16 silhouette, nose right
    d.polygon([(x + 78, y + 26), (x + 198, y + 26), (x + 226, y + 32),
               (x + 198, y + 38), (x + 78, y + 38)], fill=INK)
    # swept main wings
    d.polygon([(x + 128, y + 26), (x + 148, y + 10), (x + 160, y + 26)],
              fill=INK)
    d.polygon([(x + 128, y + 38), (x + 148, y + 50), (x + 160, y + 38)],
              fill=INK)
    # tail fins
    d.polygon([(x + 80, y + 26), (x + 94, y + 16), (x + 102, y + 26)],
              fill=INK)
    d.polygon([(x + 80, y + 38), (x + 94, y + 48), (x + 102, y + 38)],
              fill=INK)
    # cockpit
    d.ellipse([x + 184, y + 27, x + 198, y + 34], fill=SKY)
    # sea + drone boat
    d.rectangle([x, y + 52, x + w, y + h], fill=SEA)
    for wx in range(x + 6, x + w - 10, 26):
        d.arc([wx, y + 56, wx + 18, y + 64], 180, 360, fill=WHITE, width=2)
    d.polygon([(x + 96, y + 46), (x + 170, y + 46), (x + 160, y + 56),
               (x + 106, y + 56)], fill=(240, 200, 90))
    d.rectangle([x + 128, y + 38, x + 136, y + 46], fill=INK)


def icon_podium(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # flag stripes behind
    for i in range(4):
        d.rectangle([x + 180, y + 6 + i * 10, x + w - 8, y + 12 + i * 10],
                    fill=RED if i % 2 == 0 else WHITE)
    d.rectangle([x + 180, y + 6, x + 216, y + 26], fill=NAVY)
    # podium
    d.polygon([(x + 96, y + 26), (x + 180, y + 26), (x + 192, y + h - 6),
               (x + 84, y + h - 6)], fill=INK)
    d.rectangle([x + 92, y + 22, x + 184, y + 30], fill=(40, 60, 90))
    # microphone
    d.line([x + 138, y + 22, x + 138, y + 6], fill=INK, width=3)
    d.ellipse([x + 130, y - 2, x + 146, y + 12], fill=INK)
    # seal
    d.ellipse([x + 122, y + 34, x + 154, y + 58], fill=GOLD, outline=WHITE, width=2)
    d.text((x + 134, y + 40), "*", font=font(SANS_B, 16), fill=NAVY)


def icon_marble(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # Gambia flag stripes
    for i, c in enumerate(((206, 32, 40), (255, 255, 255), (30, 60, 140),
                           (255, 255, 255), (0, 122, 61))):
        d.rectangle([x, y + 6 + i * 5, x + w, y + 10 + i * 5], fill=c)
    # ballot drum
    d.rectangle([x + 96, y + 34, x + 180, y + h - 4], fill=(120, 90, 60))
    d.ellipse([x + 96, y + 26, x + 180, y + 42], fill=(150, 115, 75))
    d.ellipse([x + 126, y + 30, x + 150, y + 38], fill=INK)
    # marble dropping in
    d.ellipse([x + 128, y + 8, x + 148, y + 28], fill=RED)
    d.line([x + 138, y + 28, x + 138, y + 32], fill=RED, width=2)
    # second drum
    d.rectangle([x + 20, y + 44, x + 76, y + h - 4], fill=(90, 110, 140))
    d.ellipse([x + 20, y + 38, x + 76, y + 50], fill=(110, 130, 160))
    d.ellipse([x + 40, y + 42, x + 56, y + 48], fill=INK)


def icon_temple(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 210))
    d.ellipse([x + 216, y + 6, x + 248, y + 38], fill=(240, 200, 90))
    # gopuram: tiered tower
    cx = x + w // 2
    d.polygon([(cx - 12, y + 6), (cx, y - 2), (cx + 12, y + 6)], fill=GOLD)
    for i, tw in enumerate((92, 76, 60, 44)):
        ty = y + 6 + i * 9
        d.rectangle([cx - tw // 2, ty, cx + tw // 2, ty + 8],
                    fill=(178, 84, 32) if i % 2 == 0 else (146, 62, 24))
    # base hall
    d.rectangle([cx - 62, y + 42, cx + 62, y + h - 4], fill=(120, 70, 40))
    d.rectangle([cx - 62, y + 42, cx + 62, y + 47], fill=(90, 50, 28))
    for i in range(3):
        px = cx - 44 + i * 30
        d.rectangle([px, y + 48, px + 12, y + h - 8], fill=GOLD)


def icon_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # chessboard
    bx0, by0, sq = x + 100, y + 4, 10
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                d.rectangle([bx0 + c * sq, by0 + r * sq,
                             bx0 + (c + 1) * sq, by0 + (r + 1) * sq],
                            fill=INK)
    d.rectangle([bx0, by0, bx0 + 6 * sq, by0 + 6 * sq], outline=INK, width=2)
    # knight piece
    kx, ky = x + 56, y + 38
    d.polygon([(kx - 15, ky + 20), (kx - 15, ky - 6), (kx - 6, ky - 13),
               (kx + 2, ky - 20), (kx + 13, ky - 17), (kx + 9, ky - 6),
               (kx + 15, ky + 4), (kx + 15, ky + 20)], fill=WHITE,
              outline=INK)
    d.ellipse([kx + 2, ky - 15, kx + 8, ky - 9], fill=INK)
    d.rectangle([kx - 19, ky + 20, kx + 19, ky + 26], fill=WHITE, outline=INK)
    # pawn
    px, py = x + 216, y + 52
    d.ellipse([px - 9, py - 13, px + 9, py + 4], fill=RED)
    d.rectangle([px - 13, py + 4, px + 13, py + 10], fill=RED)


def icon_globe(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # globe
    cx, cy, r = x + 70, y + 32, 28
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SEA, outline=INK, width=2)
    d.ellipse([cx - 12, cy - r, cx + 12, cy + r], outline=WHITE, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=WHITE, width=2)
    d.arc([cx - r, cy - 14, cx + r, cy + 14], 200, 340, fill=WHITE, width=2)
    d.arc([cx - r, cy - 14, cx + r, cy + 14], 20, 160, fill=WHITE, width=2)
    # land blob
    d.ellipse([cx - 16, cy - 12, cx + 2, cy + 2], fill=(90, 160, 90))
    d.ellipse([cx + 2, cy + 2, cx + 18, cy + 16], fill=(90, 160, 90))
    # summit flags
    for i, c in enumerate((RED, NAVY, (0, 122, 61))):
        fx = x + 150 + i * 40
        d.rectangle([fx, y + 8, fx + 3, y + 56], fill=INK)
        d.polygon([(fx + 3, y + 8), (fx + 27, y + 14), (fx + 3, y + 20)],
                  fill=c)
    # table
    d.rectangle([x + 140, y + 56, x + 258, y + 62], fill=INK)


CW, CH, GAP = 304, 266, 20
CY1, CY2 = 444, 722
cards1 = [
    ("MIDDLE EAST", "F-16 DOWN, PILOT RESCUED",
     "Jet down Friday; the pilot ejected and a drone boat pulled him "
     "out. Iran claims friendly fire.",
     "Source: CNN · 6 December 2026", icon_jet),
    ("UNITED STATES", "TRUMP NAMES WALTZ PRESS SECRETARY",
     "The U.N. ambassador takes over on 1 January 2027. The "
     "post has sat vacant since October.",
     "Source: CNN · 6 December 2026", icon_podium),
    ("AFRICA", "GAMBIA VOTES; RESULTS DUE TODAY",
     "President Barrow seeks a third term against six rivals. Final "
     "results are expected tonight.",
     "Source: Reuters · 6 December 2026", icon_marble),
]
cards2 = [
    ("INDIA", "MODI CLOSES POLICE CHIEFS' MEET",
     "The PM joins the final day of the DGPs' conference in Tirupati, "
     "then heads to a Madurai temple.",
     "Source: Indian PMO · 6 December 2026", icon_temple),
    ("SPORT", "GUKESH MUST WIN GAME 10 TODAY",
     "Sindarov leads 5½–3½ after Friday's Game 9 draw. Gukesh has "
     "White in Geneva at 3 p.m.",
     "Source: Chess.com · 6 December 2026", icon_chess),
    ("DIPLOMACY", "TRUMP: PUTIN LIKELY TO SKIP G20",
     "Russia will send Foreign Minister Lavrov to the 14–15 Dec "
     "summit in Florida instead.",
     "Source: Reuters · 6 December 2026", icon_globe),
]
for i, (k, h, dk, s, ic) in enumerate(cards1):
    card(MX + i * (CW + GAP), CY1, CW, CH, k, h, dk, s, ic)
for i, (k, h, dk, s, ic) in enumerate(cards2):
    card(MX + i * (CW + GAP), CY2, CW, CH, k, h, dk, s, ic)

# ---------------------------------------------------------------- footer
d.line([MX, 994, W - MX, 994], fill=INK, width=2)
f_foot = font(SANS, 13)
t3 = ("ALSO: China tunnel fire kills 26  ·  Bolton jailed over classified files  ·  "
      "Indonesia pitches $194bn in Bali  ·  Henna joins UNESCO list")
tw = d.textlength(t3, font=f_foot)
assert tw <= W - 2 * MX, f"ticker too wide: {tw}"
d.text(((W - tw) / 2, 1002), t3, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print(f"saved entry.png; lead bottom {LEAD_BOTTOM}")
