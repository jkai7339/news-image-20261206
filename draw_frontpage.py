#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026.

A single 1024x1024 newspaper front page, 'THE WORLD TODAY', summing up
the day's world news from wire reports dated 6 December 2026:
Fort Hood firing-squad execution, Strait of Hormuz tanker fires and the
downed F-16, the China tunnel fire, the Gambian election, Trump's Reagan
Library speech, and the UK spy chief's Ukraine toll. Pure PIL drawing,
no network, fully deterministic. Layout is flow-based: a cursor tracks
the bottom of each block so nothing overlaps.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (179, 32, 44)
NAVY = (24, 48, 84)
GREY = (90, 86, 78)
GOLD = (176, 141, 52)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading, color=INK):
    return para(draw, x, y, text, fnt, max_w, leading, color=color)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text.upper(), font=font(SANS_B, 16), fill=color)
    return y + 23


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)
    return y + width


def draw_flag_panel(draw, x, y, w, h):
    """Stylised US flag panel: navy canton with stars, red/white stripes."""
    stripe_h = h / 13
    for i in range(13):
        if i % 2 == 0:
            draw.rectangle([x, y + i * stripe_h, x + w,
                            y + (i + 1) * stripe_h], fill=RED)
    canton_h = stripe_h * 7
    canton_w = w * 0.42
    draw.rectangle([x, y, x + canton_w, y + canton_h], fill=NAVY)
    for r in range(5):
        for c in range(6):
            sx = x + 12 + c * (canton_w - 22) / 5
            sy = y + 10 + r * (canton_h - 18) / 4
            draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3],
                         fill=(255, 255, 255))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_gulf_map(draw, x, y, w, h):
    """Abstract Strait of Hormuz: sea, two coasts, five flame markers."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 230, 238),
                   outline=INK, width=2)
    draw.polygon([(x, y), (x + w, y), (x + w, y + 22),
                  (x + w * 0.55, y + 44), (x, y + 30)], fill=(226, 216, 184))
    draw.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 24),
                  (x + w * 0.45, y + h - 46), (x, y + h - 28)],
                 fill=(226, 216, 184))
    draw.text((x + 8, y + 5), "IRAN", font=font(SANS_B, 13), fill=GREY)
    draw.text((x + w - 50, y + h - 21), "OMAN", font=font(SANS_B, 13),
              fill=GREY)
    draw.line([(x + 10, y + h * 0.55), (x + w - 10, y + h * 0.48)],
              fill=NAVY, width=3)
    for i, fx in enumerate([0.16, 0.34, 0.50, 0.66, 0.83]):
        cx = x + w * fx
        cy = y + h * (0.55 - 0.06 * (i % 2))
        draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11],
                     fill=(255, 140, 40), outline=RED, width=2)
        draw.text((cx - 4, cy - 8), "!", font=font(SANS_B, 15),
                  fill=(255, 255, 255))


def draw_tunnel(draw, x, y, w, h):
    """Expressway tunnel cross-section with smoke and a '26' badge."""
    draw.rectangle([x, y, x + w, y + h], fill=(40, 40, 44),
                   outline=INK, width=2)
    draw.pieslice([x + 18, y + 12, x + w - 84, y + h - 10], 180, 360,
                  fill=(12, 12, 14))
    draw.arc([x + 18, y + 12, x + w - 84, y + h - 10], 180, 360,
             fill=(200, 200, 200), width=3)
    for i in range(4):
        draw.rectangle([x + 40 + i * 34, y + h - 24, x + 64 + i * 34,
                        y + h - 18], fill=(240, 200, 60))
    for cx, cy, r in [(x + 60, y + 24, 9), (x + 86, y + 16, 12),
                      (x + 114, y + 26, 8)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 150))
    bx, by = x + w - 76, y + 6
    draw.ellipse([bx, by, bx + 68, by + 68], fill=RED,
                 outline=(255, 255, 255), width=3)
    t26 = "26"
    tw = draw.textlength(t26, font=font(SANS_B, 32))
    draw.text((bx + (68 - tw) / 2, by + 6), t26, font=font(SANS_B, 32),
              fill=(255, 255, 255))
    tk = "KILLED"
    twk = draw.textlength(tk, font=font(SANS_B, 11))
    draw.text((bx + (68 - twk) / 2, by + 46), tk, font=font(SANS_B, 11),
              fill=(255, 255, 255))


def draw_star(draw, cx, cy, r, color):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def draw_ballot(draw, x, y, w, h):
    """Ballot box with a voting slip and a tick."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 240, 244),
                   outline=INK, width=2)
    # slip above the slot
    draw.polygon([(x + w // 2 - 20, y + 34), (x + w // 2 + 20, y + 34),
                  (x + w // 2 + 14, y + 6), (x + w // 2 - 14, y + 6)],
                 fill=(255, 255, 255), outline=INK)
    draw.line([(x + w // 2 - 7, y + 22), (x + w // 2 - 1, y + 29),
               (x + w // 2 + 9, y + 14)], fill=RED, width=4)
    # box body
    draw.rectangle([x + 28, y + 34, x + w - 28, y + h - 10], fill=NAVY,
                   outline=INK, width=2)
    draw.rectangle([x + 28, y + 34, x + w - 28, y + 48], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.rectangle([x + w // 2 - 24, y + 38, x + w // 2 + 24, y + 44],
                   fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    CW = W - 2 * M
    half = (CW - 24) // 2

    # ---------- masthead ----------
    y = 24
    d.text((M, y), "THE WORLD TODAY", font=font(SERIF, 66), fill=INK)
    y = 100
    rule(d, M, y, CW, color=RED, width=5)
    y = 112
    d.text((M, y), "SUNDAY  6  DECEMBER  2026",
           font=font(SANS_B, 22), fill=RED)
    tag = "ONE DAY · ONE PAGE · THE WHOLE WORLD"
    d.text((W - M - d.textlength(tag, font=font(SANS_B, 15)), y + 4), tag,
           font=font(SANS_B, 15), fill=GREY)
    y = 142
    rule(d, M, y, CW, color=INK, width=2)

    # ---------- lead story: Fort Hood ----------
    y = 154
    y = kicker(d, M, y, "United States  ·  Fort Hood, Texas")
    lead_w = 600
    y = headline(d, M, y, "FIRST FIRING SQUAD", font(SERIF, 46), lead_w, 50)
    y = headline(d, M, y, "EXECUTION SINCE WWII", font(SERIF, 46), lead_w, 50)
    y += 6
    y = para(d, M, y,
             "Nidal Hasan, the former Army major who killed 13 people at "
             "Fort Hood in 2009, was executed by firing squad — the U.S. "
             "military's first such execution since the Second World War. "
             "President Trump called it “an act of justice.”",
             font(SERIF_REG, 19), lead_w - 8, 24)
    flag_x = M + 628
    draw_flag_panel(d, flag_x, 154, CW - 628, 172)
    d.text((flag_x, 334), "FORT HOOD · TEXAS",
           font=font(SANS_B, 14), fill=GREY)
    y = max(y, 348) + 6
    rule(d, M, y, CW, color=INK, width=2)
    y += 12

    # ---------- second row: Hormuz | China tunnel ----------
    row_top = y
    y2 = kicker(d, M, row_top, "Middle East  ·  The Gulf")
    y2 = headline(d, M, y2, "FIVE TANKERS ABLAZE", font(SERIF, 27), half, 30)
    y2 = headline(d, M, y2, "IN THE STRAIT", font(SERIF, 27), half, 30)
    y2 = para(d, M, y2 + 2,
              "Explosions and fires broke out aboard five oil tankers in "
              "the Strait of Hormuz. An F-16 went down over the water — "
              "its pilot was rescued — and a Saudi-led coalition said it "
              "shot down a missile bound for Riyadh.",
              font(SERIF_REG, 16), half - 4, 20)
    draw_gulf_map(d, M, y2 + 6, half - 4, 66)
    left_bottom = y2 + 6 + 66

    rx = M + half + 24
    y3 = kicker(d, rx, row_top, "China  ·  Expressway tunnel")
    y3 = headline(d, rx, y3, "26 KILLED IN", font(SERIF, 27), half, 30)
    y3 = headline(d, rx, y3, "TUNNEL FIRE", font(SERIF, 27), half, 30)
    y3 = para(d, rx, y3 + 2,
              "A blaze swept an expressway tunnel in eastern China, "
              "killing 26 people in what is reported as the world's "
              "deadliest road tunnel fire.",
              font(SERIF_REG, 16), half - 4, 20)
    draw_tunnel(d, rx, y3 + 6, half - 4, 66)
    right_bottom = y3 + 6 + 66

    y = max(left_bottom, right_bottom) + 10
    rule(d, M, y, CW, color=INK, width=2)
    y += 12

    # ---------- third row: Gambia | Trump ----------
    row_top = y
    y2 = kicker(d, M, row_top, "Africa  ·  Banjul")
    y2 = headline(d, M, y2, "GAMBIANS VOTE AS", font(SERIF, 24), half, 28)
    y2 = headline(d, M, y2, "BARROW SEEKS THIRD TERM", font(SERIF, 27),
                  half, 31)
    y2 = para(d, M, y2 + 2,
              "Gambians awaited results after voting in a presidential "
              "election in which incumbent Adama Barrow seeks a third term.",
              font(SERIF_REG, 15), half - 4, 19)
    draw_ballot(d, M, y2 + 6, half - 4, 54)
    left_bottom = y2 + 6 + 54

    y3 = kicker(d, rx, row_top, "United States  ·  California")
    y3 = headline(d, rx, y3, "TRUMP DEFENDS", font(SERIF, 24), half, 28)
    y3 = headline(d, rx, y3, "FOREIGN POLICY", font(SERIF, 24), half, 28)
    y3 = headline(d, rx, y3, "AT REAGAN LIBRARY", font(SERIF, 24), half, 28)
    y3 = para(d, rx, y3 + 2,
              "President Trump used a speech at the Reagan Library to "
              "defend his foreign policy amid electoral setbacks — and "
              "picked U.N. Ambassador Mike Waltz as press secretary.",
              font(SERIF_REG, 15), half - 4, 19)
    px, py, pw, ph = rx, y3 + 6, half - 4, 54
    d.rectangle([px, py, px + pw, py + ph], fill=(238, 234, 222),
                outline=INK, width=2)
    draw_star(d, px + 46, py + 32, 20, GOLD)
    d.ellipse([px + 26, py + 12, px + 66, py + 52], outline=NAVY, width=3)
    d.text((px + 82, py + 8), "“PEACE THROUGH",
           font=font(SERIF, 17), fill=INK)
    d.text((px + 82, py + 30), "STRENGTH”",
           font=font(SERIF, 17), fill=INK)
    right_bottom = y3 + 6 + 54

    y = max(left_bottom, right_bottom) + 10
    rule(d, M, y, CW, color=INK, width=2)
    y += 10

    # ---------- briefs band ----------
    d.text((M, y), "IN BRIEF", font=font(SANS_B, 16), fill=RED)
    briefs = ("UK spy chief: over 600,000 Russian troops killed in Ukraine; "
              "warns AI poses “catastrophic risks”  ·  Brazil's Lula has a "
              "cancerous skin lesion removed  ·  Pakistan: eight hostages "
              "dead as gunmen are killed at the Reko Diq mine  ·  Gukesh "
              "draws Game 8 of the world chess title match")
    y = para(d, M + 92, y - 2, briefs, font(SANS, 15), CW - 92, 20)
    y += 4
    rule(d, M, y, CW, color=RED, width=3)
    d.text((M, y + 8), "SUNDAY 6 DECEMBER 2026  ·  THE WORLD TODAY  ·  "
                       "One image summing up the day's world news",
           font=font(SANS, 13), fill=GREY)
    print("final y:", y)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
