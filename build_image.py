"""Build entry.png: a newspaper front page summing up the world's news of
Sunday, 29 November 2026. Pure PIL typography (no AI image generation) so
every headline is crisp and correctly spelled.

Layout (1024x1024): masthead, one lead story, two second stories, then a
six-box region grid (Europe, Middle East, Asia-Pacific, Americas, Africa,
Tech/Markets/Sport), a UTC timeline strip and a sources footer. 39 stories
in all, each one verified against a published source dated 29 November 2026
(or first reported that day / in that day's morning cycle); the full source
list lives in README.md.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40
CW = W - 2 * MARGIN  # 944 content width
PAPER = (250, 246, 236)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (100, 95, 85)
LIGHT = (238, 232, 218)
RULE = (17, 17, 17)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SERIF_I = os.path.join(FD, "DejaVuSerif.ttf")  # no italic shipped; use regular
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_w):
    """Largest font size <= `size` that fits `text` in max_w."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 10)


def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, f, fill=INK):
    w = draw.textlength(text, font=f)
    draw.text(((W - w) / 2, y), text, font=f, fill=fill)
    return y + f.size


def rule(draw, y, weight=2, x0=MARGIN, x1=W - MARGIN, fill=RULE):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=fill)
    return y + weight


def para(draw, x, y, text, f, max_w, leading, fill=INK):
    for line in wrap(draw, text, f, max_w):
        draw.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
LEAD_KICKER = "ASIA\u2013PACIFIC  \u2014  THE LEAD"
LEAD_HEAD = "TAIWAN VOTES, CHINA WARNS"
LEAD_SUB = ("The ruling DPP doubles its cities and counties in local "
            "elections; the KMT keeps Taipei as Chiang Wan-an is "
            "re-elected. Beijing says \u2018reunification\u2019 cannot be "
            "stopped.")

SECOND = [
    ("SPAIN  \u2014  VOTERS HEAD TO THE POLLS",
     "Spaniards vote today with the far right in sight of power; "
     "PM S\u00e1nchez seeks another term against a conservative "
     "challenge."),
    ("GAZA  \u2014  TWO AID WORKERS KILLED",
     "An Israeli strike kills two M\u00e9decins Sans Fronti\u00e8res staff "
     "in Gaza, the charity says; a Hamas chief\u2019s son survives a "
     "dawn airstrike."),
]

BOXES = [
    ("EUROPE", [
        "Ukraine drone attacks escalate; Kyiv and the Kremlin report "
        "new strikes.",
        "Ukraine hits three Russian oil facilities deep inside Russia.",
        "IAEA chief defends appointing a Russian official sanctioned "
        "by Ukraine.",
        "France airport unions warn of a strike 17\u201320 Dec, over "
        "Christmas.",
        "Two migrants die as more than 1,100 land on Greek islands in "
        "two days.",
        "91,615 first EU residence permits for US nationals in 2025, "
        "most since 2013.",
    ]),
    ("MIDDLE EAST", [
        "Hamas chief al-Hayya\u2019s son survives an Israeli dawn "
        "airstrike.",
        "Gaza toll since the Oct 2025 ceasefire: 1,705 killed, health "
        "ministry says.",
        "US disables a 15th ship breaching its Iran port blockade in "
        "the Gulf of Oman.",
        "Houthi strike kills at least 11, including children, in "
        "southwestern Yemen.",
        "Pakistan and Turkey pledge support for Saudi Arabia against "
        "Houthi attacks.",
        "Eight states urge the Palestinian Authority to hold elections "
        "by early 2027.",
    ]),
    ("ASIA\u2013PACIFIC", [
        "Myanmar airstrike hits a village school; at least 30 killed, "
        "opposition says.",
        "Afghanistan school blast kills 7, wounds more than 90 in "
        "Kunar province.",
        "Sarawak: GPS wins a record 29 seats unopposed on nomination "
        "day.",
        "Australia: conservatives win a landslide in Victoria state.",
        "Thailand to ban chemical exports used in Myanmar rare-earth "
        "mining on Monday.",
        "India widens bottled-water crackdown as a Bisleri sample shows "
        "bacteria.",
    ]),
    ("AMERICAS", [
        "Honduras bus crash kills 9, injures 28 after plunging into a "
        "ravine.",
        "Brazil police arrest a former Banco Master CEO in a fraud "
        "probe.",
        "Thanksgiving storm: East Coast cleanup under way, power "
        "returning.",
        "US Army deploys its first operational Dark Eagle unit.",
        "US Supreme Court weighs a challenge to the assault-weapons "
        "ban.",
        "US investigators seek Kenya refugee records in an Ilhan Omar "
        "probe.",
    ]),
    ("AFRICA", [
        "Guinea-Bissau\u2019s military rulers postpone elections to "
        "November 2028.",
        "Niger: 13 soldiers killed, 20 wounded in an IS-claimed attack "
        "on a guard post.",
        "Johannesburg elects Herman Mashaba as mayor in an ANC-backed "
        "deal.",
        "Kenya court convicts starvation-cult leader Mackenzie over "
        "123 deaths.",
        "Burundi bars opposition leader Agathon Rwasa from the 2027 "
        "presidential race.",
        "Somalia airstrikes kill two senior al-Shabaab commanders in "
        "Hiran.",
    ]),
    ("TECH, MARKETS & SPORT", [
        "Korea Post confirms a data breach affecting at least 113,000 "
        "customers.",
        "Wall Street closes its best week since April 2025 as Trump "
        "pauses tariffs.",
        "Russell takes pole for the Qatar Grand Prix; the race runs "
        "today.",
        "Chess: a fourth straight Gukesh\u2013Sindarov draw leaves the "
        "title match 2\u20132.",
        "Cricket: India 206\u20138 replying to New Zealand\u2019s 356, day "
        "three of the 2nd Test.",
        "Mets sign left-hander Alex Vesia on a three-year, $39 million "
        "deal.",
    ]),
]

TIMELINE = [
    ("00:03", "MSF denounces Israeli strike killing two Gaza staff"),
    ("00:18", "India 206\u20138 at lunch, day three, 2nd Test"),
    ("00:55", "Guinea-Bissau postpones elections to 2028"),
    ("01:01", "Ukraine drone attacks escalate"),
    ("01:30", "China: \u2018reunification cannot be stopped\u2019"),
]

SOURCES = ("Sources: Reuters, AP, BBC, New Sunday Times, AfricaFrontPage, "
           "PANA, ChessBase India. All stories happened, or were first "
           "reported, on 29 Nov 2026 (see README for the few late-28-Nov "
           "items carried in the 29 Nov morning cycle).")


# ---------------------------------------------------------------- layout
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- masthead ---
y = 22
y = rule(d, y, 3)
y += 6
f_mast = fit(d, "THE WORLD IN ONE DAY", SERIF_B, 58, CW)
y = center(d, y, "THE WORLD IN ONE DAY", f_mast)
y += 8
f_date = font(SANS_B, 20)
y = center(d, y, "SUNDAY, 29 NOVEMBER 2026", f_date, fill=RED)
y += 6
f_sub2 = font(SANS, 15)
y = center(d, y, "39 STORIES  \u2022  6 REGIONS  \u2022  ALL TIMES UTC", f_sub2, fill=GREY)
y += 10
y = rule(d, y, 5)
y = rule(d, y + 3, 2)

# --- lead story ---
y += 12
f_kick = font(SANS_B, 15)
d.text((MARGIN, y), LEAD_KICKER, font=f_kick, fill=RED)
y += 22
f_h1 = fit(d, LEAD_HEAD, SERIF_B, 42, CW)
y = center(d, y, LEAD_HEAD, f_h1)
y += 8
f_lead = font(SERIF, 16)
for line in wrap(d, LEAD_SUB, f_lead, CW - 40):
    y = center(d, y, line, f_lead)
    y += 4
y += 6
y = rule(d, y, 2)

# --- second stories, two columns ---
y += 10
col_w = (CW - 24) // 2
f_h2 = font(SERIF_B, 19)
f_b2 = font(SERIF, 13)
tops = []
for i, (head, body) in enumerate(SECOND):
    x = MARGIN + i * (col_w + 24)
    yy = y
    yy = para(d, x, yy, head, f_h2, col_w, 23)
    yy += 2
    yy = para(d, x, yy, body, f_b2, col_w, 18)
    tops.append(yy)
y = max(tops) + 6
y = rule(d, y, 1)

# --- region grid: 3 columns x 2 rows ---
y += 10
GRID_TOP = y
GUTTER = 18
box_w = (CW - 2 * GUTTER) // 3
box_h = 228
f_boxh = font(SANS_B, 16)
f_item = font(SANS, 12)
for idx, (title, items) in enumerate(BOXES):
    r, c = divmod(idx, 3)
    x = MARGIN + c * (box_w + GUTTER)
    by = GRID_TOP + r * (box_h + 10)
    d.rectangle([x, by, x + box_w, by + box_h], fill=LIGHT,
                outline=INK, width=1)
    d.text((x + 10, by + 7), title, font=f_boxh, fill=RED)
    d.rectangle([x + 10, by + 30, x + box_w - 10, by + 31], fill=RED)
    iy = by + 38
    for it in items:
        words = it.split()
        lines = []
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f_item) <= box_w - 20:
                cur = t
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        for j, ln in enumerate(lines):
            d.text((x + 10, iy), "\u2022 " + ln if j == 0 else "    " + ln,
                   font=f_item, fill=INK)
            iy += 14
        iy += 2
        if iy > by + box_h - 14:
            break

y = GRID_TOP + 2 * box_h + 10 + 8
y = rule(d, y, 2)

# --- UTC timeline strip ---
y += 8
f_tlh = font(SANS_B, 14)
d.text((MARGIN, y), "THE DAY IN UTC  \u2014  AS REPORTED", font=f_tlh, fill=RED)
y += 22
f_tt = font(SANS_B, 13)
f_tx = font(SANS, 13)
tx = MARGIN
ty = y
col = 0
for t, ev in TIMELINE:
    label = t + "  " + ev
    wlab = d.textlength(label, font=f_tx) + 30
    if tx + wlab > W - MARGIN and col > 0:
        tx = MARGIN
        ty += 19
        col = 0
    d.text((tx, ty), t, font=f_tt, fill=RED)
    d.text((tx + d.textlength(t + "  ", font=f_tt), ty), ev,
           font=f_tx, fill=INK)
    tx += wlab
    col += 1
y = ty + 19 + 6
y = rule(d, y, 1)

# --- sources + footer ---
y += 8
f_src = font(SERIF_I, 12)
y = para(d, MARGIN, y, SOURCES, f_src, CW, 17, fill=GREY)
y += 4
f_foot = font(SANS, 13)
center(d, H - 26, "THE WORLD IN ONE DAY  \u2014  SUNDAY, 29 NOVEMBER 2026",
       f_foot, fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG")
print(f"wrote {out} {os.path.getsize(out)} bytes {img.size} "
      f"(layout ends y={y})")
