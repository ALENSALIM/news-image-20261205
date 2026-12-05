#!/usr/bin/env python3
"""The World in One Picture — Saturday 5 December 2026.

A single 1024x1024 newspaper front page drawn entirely in code with PIL.
No photographs, no network, no copyrighted images.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
GUTTER = 20
PAPER = (247, 241, 222)   # newsprint cream #f7f1de
INK = (17, 17, 17)        # #111111
RED = (179, 32, 44)       # #b3202c
BLUE = (31, 58, 110)      # #1f3a6e (lead illustration only)
GOLD = (212, 160, 23)
GOLD_DARK = (120, 86, 4)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_bold(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans_bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, text, f, width):
    """Word-wrap text to fit width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if text_w(draw, trial, f) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def fit_headline(draw, text, f_name, start_size, width, max_lines=3):
    """Shrink headline font until wrapped text fits width in max_lines."""
    size = start_size
    while size > 10:
        f = font(f_name, size)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines and all(
            text_w(draw, ln, f) <= width for ln in lines
        ):
            return f, lines
        size -= 1
    f = font(f_name, 10)
    return f, wrap(draw, text, f, width)


def fit_para(draw, text, f_name, start_size, width, max_lines, min_size=11):
    """Shrink body font until wrapped text fits in max_lines."""
    size = start_size
    while size > min_size:
        f = font(f_name, size)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(f_name, min_size)
    return f, wrap(draw, text, f, width)[:max_lines]


def draw_lines(draw, lines, x, y, f, fill=INK, leading=None):
    if leading is None:
        leading = int(f.size * 1.3)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=14):
    f = sans_bold(size)
    draw.text((x, y), text, font=f, fill=RED)
    return y + int(size * 1.5)


def rule(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def wrap_rich(draw, segments, width):
    """Wrap a list of (text, font) segments word by word.

    Returns list of lines; each line is a list of (word, font) tuples.
    A word keeps the font of its segment.
    """
    words = []
    for text, f in segments:
        for w in text.split(" "):
            if w:
                words.append((w, f))
    lines, cur, cur_w = [], [], 0
    space_w = {}
    for w, f in words:
        if f not in space_w:
            space_w[f] = text_w(draw, " ", f)
        ww = text_w(draw, w, f)
        add = ww if not cur else space_w[f] + ww
        if cur and cur_w + add > width:
            lines.append(cur)
            cur, cur_w = [(w, f)], ww
        else:
            cur.append((w, f))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_rich_line(draw, line, x, y):
    cx = x
    prev_f = None
    for w, f in line:
        if prev_f is not None:
            cx += text_w(draw, " ", prev_f)
        draw.text((cx, y), w, font=f, fill=INK)
        cx += text_w(draw, w, f)
        prev_f = f
    return y


def draw_bitcoin_symbol(d, cx, cy, size):
    """Draw a B with two vertical strokes (the bitcoin mark) — the
    U+20BF glyph is missing from DejaVu, so draw it by hand."""
    f = sans_bold(size)
    b = "B"
    bw = text_w(d, b, f)
    d.text((cx - bw / 2, cy - size * 0.68), b, font=f, fill=GOLD_DARK)
    # two vertical strokes through the B
    x1 = cx - bw / 2 + int(bw * 0.18)
    x2 = cx - bw / 2 + int(bw * 0.42)
    top = cy - size * 0.62
    bot = cy + size * 0.62
    d.line([(x1, top), (x1, bot)], fill=GOLD_DARK, width=5)
    d.line([(x2, top), (x2, bot)], fill=GOLD_DARK, width=5)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    left = MARGIN
    right = W - MARGIN
    cw = right - left  # 952

    # ---------- 1. Masthead (y 22-111) ----------
    name = "The World in One Picture"
    f_name, name_lines = fit_headline(d, name, "DejaVuSerif-Bold.ttf", 64, cw,
                                      max_lines=1)
    y = 22
    for ln in name_lines:
        lw = text_w(d, ln, f_name)
        d.text(((W - lw) / 2, y), ln, font=f_name, fill=INK)
        y += int(f_name.size * 1.05)
    f_date = sans(15)
    dateline = "S A T U R D A Y   5   D E C E M B E R   2 0 2 6"
    dw = text_w(d, dateline, f_date)
    d.text(((W - dw) / 2, y + 2), dateline, font=f_date, fill=INK)
    rule(d, left, right, 106, INK, 4)
    rule(d, left, right, 111, RED, 2)

    # ---------- 2. Lead story (y 122-540) ----------
    y = 122
    y = kicker(d, left, y, "MARKETS  —  CRYPTO IN FREEFALL", 15)
    hl_text = "Bitcoin sinks below $50,000"
    f_hl, hl_lines = fit_headline(d, hl_text, "DejaVuSerif-Bold.ttf", 46, cw,
                                  max_lines=1)
    for ln in hl_lines:
        d.text((left, y), ln, font=f_hl, fill=INK)
        y += int(f_hl.size * 1.08)
    deck = ("NSA and eight tech giants warn AI could break the cryptography "
            "guarding digital assets — traders sold anyway.")
    f_deck, deck_lines = fit_para(d, deck, "DejaVuSerif.ttf", 17, cw, 1,
                                  min_size=15)
    y = draw_lines(d, deck_lines, left, y + 2, f_deck, leading=22)
    rule(d, left, right, 222, INK, 1)

    ill_x, ill_y = left, 230
    ill_w, ill_h = 560, 190
    txt_x = ill_x + ill_w + GUTTER
    txt_w = right - txt_x
    lead_bottom = 536

    # --- Lead illustration: falling chart, tumbling coin, cracked shield ---
    d.rectangle([ill_x, ill_y, ill_x + ill_w, ill_y + ill_h], fill=BLUE)
    for gx in range(ill_x + 70, ill_x + ill_w, 70):
        d.line([(gx, ill_y + 8), (gx, ill_y + ill_h - 8)],
               fill=(52, 80, 132), width=1)
    for gy in range(ill_y + 32, ill_y + ill_h, 32):
        d.line([(ill_x + 8, gy), (ill_x + ill_w - 8, gy)],
               fill=(52, 80, 132), width=1)
    # cracked shield behind the coin (right side of panel)
    cx, cy = ill_x + 432, ill_y + 100
    shield = [(cx - 72, cy - 68), (cx + 72, cy - 68), (cx + 72, cy + 6),
              (cx, cy + 80), (cx - 72, cy + 6)]
    d.polygon(shield, fill=(24, 46, 88), outline=(150, 170, 210), width=3)
    d.polygon([(cx - 57, cy - 54), (cx + 57, cy - 54), (cx + 57, cy + 2),
               (cx, cy + 63), (cx - 57, cy + 2)],
              outline=(150, 170, 210), width=2)
    crack = [(cx - 28, cy - 66), (cx - 11, cy - 36), (cx - 31, cy - 14),
             (cx - 5, cy + 12), (cx - 24, cy + 38), (cx - 2, cy + 72)]
    d.line(crack, fill=(247, 241, 222), width=3)
    crack2 = [(cx + 40, cy - 54), (cx + 24, cy - 24), (cx + 44, cy - 2),
              (cx + 20, cy + 26)]
    d.line(crack2, fill=(247, 241, 222), width=3)
    # falling price chart (white line, steep drop)
    chart = [(ill_x + 28, ill_y + 34), (ill_x + 88, ill_y + 46),
             (ill_x + 138, ill_y + 42), (ill_x + 188, ill_y + 78),
             (ill_x + 238, ill_y + 96), (ill_x + 288, ill_y + 138),
             (ill_x + 330, ill_y + 158)]
    d.line(chart, fill=(247, 241, 222), width=4, joint="curve")
    for px, py in chart:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(247, 241, 222))
    # dashed $50,000 line the chart breaks through
    dash_y = ill_y + 118
    x = ill_x + 14
    while x < ill_x + ill_w - 14:
        d.line([(x, dash_y), (min(x + 10, ill_x + ill_w - 14), dash_y)],
               fill=RED, width=2)
        x += 18
    f_lab = sans_bold(13)
    d.text((ill_x + 16, dash_y - 20), "$50,000", font=f_lab,
           fill=(255, 120, 120))
    # tumbling gold coin, overlapping the chart end
    coin_cx, coin_cy = ill_x + 292, ill_y + 152
    d.ellipse([coin_cx - 44, coin_cy - 44, coin_cx + 44, coin_cy + 44],
              fill=GOLD, outline=GOLD_DARK, width=3)
    d.ellipse([coin_cx - 34, coin_cy - 34, coin_cx + 34, coin_cy + 34],
              outline=GOLD_DARK, width=2)
    draw_bitcoin_symbol(d, coin_cx, coin_cy, 44)
    for sx, sy in [(coin_cx - 82, coin_cy - 48), (coin_cx - 92, coin_cy - 28),
                   (coin_cx - 78, coin_cy - 8)]:
        d.line([(sx, sy), (sx + 30, sy - 7)], fill=(247, 241, 222), width=3)
    f_cap = sans(11)
    d.text((ill_x + 12, ill_y + ill_h - 19),
           "Bitcoin: down about 17% in five days.", font=f_cap,
           fill=(210, 220, 240))

    # --- Lead text (right of illustration), fitted to the box ---
    lead_paras = [
        "Bitcoin fell below $50,000 on Friday, down about 7% to $49,752 — "
        "its lowest since early 2024 — after the US National Security "
        "Agency and eight big tech companies warned that advances in "
        "artificial intelligence could threaten the cryptography "
        "protecting digital assets.",
        "Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, "
        "OpenAI and Oracle urged a faster move to post-quantum "
        "encryption. The NSA said the advances pose no \"immediate and "
        "widespread threat\", and no practical attack on Bitcoin has "
        "been publicly shown — but traders sold anyway.",
        "Two years to the day since Bitcoin first topped $100,000, the "
        "coin is now near a \"death cross\" — and crypto fear is at a "
        "record low.",
    ]
    f_lead, lead_lines = fit_para(
        d, "\n".join(lead_paras), "DejaVuSerif.ttf", 15, txt_w, 15,
        min_size=13)
    ly = ill_y
    for p in lead_paras:
        lines = wrap(d, p, f_lead, txt_w)
        ly = draw_lines(d, lines, txt_x, ly, f_lead,
                        leading=int(f_lead.size * 1.28))
        ly += 5
    rule(d, left, right, 544, INK, 2)

    # ---------- 3. Two-column row (y 554-700) ----------
    col_w = (cw - GUTTER) // 2
    y0 = 554
    row_bottom = 696
    two = [
        (left, "PAKISTAN", "Hostages at Reko Diq",
         "Militants stormed a camp at Barrick Mining's Reko Diq "
         "copper-gold project in Balochistan on Friday and took "
         "hostages, including foreign nationals. Pakistani security "
         "forces have launched a rescue operation; a military official "
         "said three or four hostages were held, with no casualties "
         "reported. Barrick confirmed the attack."),
        (left + col_w + GUTTER, "UNITED STATES", "Firing squad at Fort Hood",
         "The US Supreme Court on Friday cleared the way for the "
         "firing-squad execution of former Army major Nidal Hasan, "
         "set for 1 p.m. CST today. Hasan killed 13 and wounded more "
         "than 30 in the 2009 Fort Hood attack. It would be the first "
         "US military execution since 1961, and the first by firing "
         "squad since 1945. More than 70 victim families are expected "
         "to attend."),
    ]
    for x, kick, head, body in two:
        yy = y0
        yy = kicker(d, x, yy, kick, 13)
        f_h, h_lines = fit_headline(d, head, "DejaVuSerif-Bold.ttf", 25,
                                    col_w, max_lines=1)
        for ln in h_lines:
            d.text((x, yy), ln, font=f_h, fill=INK)
            yy += int(f_h.size * 1.12)
        body_y = yy + 3
        max_lines = max(1, (row_bottom - body_y) // 18)
        f_b, b_lines = fit_para(d, body, "DejaVuSerif.ttf", 15, col_w,
                                max_lines, min_size=12)
        draw_lines(d, b_lines, x, body_y, f_b, leading=18)
    rule(d, left, right, 704, INK, 1)

    # ---------- 4. Three-column row (y 712-850) ----------
    col3_w = (cw - 2 * GUTTER) // 3
    y0 = 712
    row_bottom = 854
    three = [
        (left, "RUSSIA", "Blast kills five at Sarov nuclear centre",
         "Five employees were killed in an explosion at Russia's "
         "Federal Nuclear Centre in Sarov on Thursday evening. "
         "Officials said a gunpowder charge self-detonated; no "
         "radiation was released."),
        (left + col3_w + GUTTER, "STRAIT OF HORMUZ",
         "F-16 down near Hormuz — pilot rescued",
         "A US Air Force F-16 went down near the strait on Friday. "
         "The pilot was rescued by an American drone boat and picked "
         "up by a search-and-rescue team. The Pentagon treats it as "
         "a likely Iranian missile shoot-down."),
        (left + 2 * (col3_w + GUTTER), "UKRAINE",
         "Kyiv hit for a third day",
         "Russian strikes killed 25 people across Ukraine on "
         "Wednesday and damaged the German embassy in Kyiv, the "
         "National Opera House and the British ambassador's "
         "residence. Germany summoned Russia's ambassador."),
    ]
    for x, kick, head, body in three:
        yy = y0
        yy = kicker(d, x, yy, kick, 12)
        f_h, h_lines = fit_headline(d, head, "DejaVuSerif-Bold.ttf", 18,
                                    col3_w, max_lines=2)
        for ln in h_lines:
            d.text((x, yy), ln, font=f_h, fill=INK)
            yy += int(f_h.size * 1.12)
        body_y = yy + 3
        max_lines = max(1, (row_bottom - body_y) // 16)
        f_b, b_lines = fit_para(d, body, "DejaVuSerif.ttf", 13, col3_w,
                                max_lines, min_size=12)
        draw_lines(d, b_lines, x, body_y, f_b, leading=16)
    rule(d, left, right, 858, INK, 1)

    # ---------- 5. IN BRIEF strip (y 866-982) ----------
    y = 866
    y = kicker(d, left, y, "IN BRIEF", 14)
    f_bold = serif_bold(12)
    f_reg = serif(12)
    brief_items = [
        ("INDIA", "The central bank raised its repo rate by 50 basis "
         "points to 6% to tame inflation."),
        ("GAMBIA", "Voters went to the polls."),
        ("PAPUA", "The death toll from days of unrest in Indonesia's "
         "Papua region rose to 62, police said."),
        ("BOLTON", "Former Trump national security adviser John Bolton "
         "was sentenced to six months in prison for mishandling "
         "classified information."),
        ("IRAN", "President Masoud Pezeshkian said Iran is ready for "
         "dialogue with the United States."),
        ("CHESS", "Defending world champion D Gukesh drew game 9 "
         "against Javokhir Sindarov in Geneva; Sindarov still leads."),
        ("AI", "King Charles III and tech leaders unveiled principles "
         "on the risks of artificial intelligence."),
    ]
    segments = []
    for i, (lead_in, text) in enumerate(brief_items):
        if i:
            segments.append(("  \u00b7  ", f_reg))
        segments.append((lead_in + " — ", f_bold))
        segments.append((text, f_reg))
    brief_lines = wrap_rich(d, segments, cw)
    by = y + 2
    for ln in brief_lines:
        draw_rich_line(d, ln, left, by)
        by += 16
    rule(d, left, right, 988, INK, 1)

    # ---------- 6. Footer (y 992-1010) ----------
    f_foot = sans(11)
    foot = ("The World in One Picture — Saturday 5 December 2026 · Drawn "
            "entirely in code · All times GMT unless noted")
    fw = text_w(d, foot, f_foot)
    d.text(((W - fw) / 2, 994), foot, font=f_foot, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
