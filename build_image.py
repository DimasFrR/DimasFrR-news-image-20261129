"""Draw the 29 November 2026 front page for make.fun's news-image-20261129.

One 1024x1024 newspaper page, typeset with PIL: a masthead, the lead
story, two second stories, six regional boxes, a UTC timeline and a
sources line. 39 stories, each checked against reports published on
29 November 2026; the full source notes live in the workspace README
(the file next to this repository, not shipped here).
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
EDGE = 40
INNER = PAGE - 2 * EDGE

CREAM = (250, 246, 236)
BLACK = (17, 17, 17)
CRIMSON = (178, 34, 34)
GREY = (100, 95, 85)
PANEL = (238, 232, 218)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FACES = {
    "serif_b": "DejaVuSerif-Bold.ttf",
    "serif": "DejaVuSerif.ttf",
    "sans_b": "DejaVuSans-Bold.ttf",
    "sans": "DejaVuSans.ttf",
}


def load(face, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, FACES[face]), size)


def shrink_to(draw, text, face, size, limit):
    """Biggest size at or under `size` that fits `text` inside `limit`."""
    while size > 10:
        trial = load(face, size)
        if draw.textlength(text, font=trial) <= limit:
            return trial
        size -= 2
    return load(face, 10)


def split_lines(draw, text, face_obj, limit):
    out, current = [], ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=face_obj) <= limit:
            current = candidate
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


class FrontPage:
    """A drawing cursor that lays the page out top to bottom."""

    def __init__(self):
        self.image = Image.new("RGB", (PAGE, PAGE), CREAM)
        self.pen = ImageDraw.Draw(self.image)
        self.y = 22

    def bar(self, weight=2, colour=BLACK):
        self.pen.rectangle([EDGE, self.y, PAGE - EDGE, self.y + weight - 1],
                           fill=colour)
        self.y += weight

    def centred(self, text, face_obj, colour=BLACK):
        width = self.pen.textlength(text, font=face_obj)
        self.pen.text(((PAGE - width) / 2, self.y), text, font=face_obj,
                      fill=colour)
        self.y += face_obj.size

    def block(self, x, text, face_obj, limit, leading, colour=BLACK):
        top = self.y
        for line in split_lines(self.pen, text, face_obj, limit):
            self.pen.text((x, self.y), line, font=face_obj, fill=colour)
            self.y += leading
        return self.y - top

    def masthead(self):
        self.bar(3)
        self.y += 6
        title = shrink_to(self.pen, "THE WORLD IN ONE DAY", "serif_b", 58,
                          INNER)
        self.centred("THE WORLD IN ONE DAY", title)
        self.y += 8
        self.centred("SUNDAY, 29 NOVEMBER 2026", load("sans_b", 20), CRIMSON)
        self.y += 6
        self.centred("39 STORIES  \u2022  6 REGIONS  \u2022  ALL TIMES UTC",
                     load("sans", 15), GREY)
        self.y += 10
        self.bar(5)
        self.y += 3
        self.bar(2)

    def lead(self):
        self.y += 12
        self.pen.text((EDGE, self.y), "ASIA\u2013PACIFIC  \u2014  THE LEAD",
                      font=load("sans_b", 15), fill=CRIMSON)
        self.y += 22
        head = shrink_to(self.pen, "TAIWAN VOTES, CHINA WARNS", "serif_b",
                         42, INNER)
        self.centred("TAIWAN VOTES, CHINA WARNS", head)
        self.y += 8
        deck = ("The ruling DPP doubles its cities and counties in local "
                "elections; the KMT keeps Taipei as Chiang Wan-an is "
                "re-elected. Beijing says \u2018reunification\u2019 cannot "
                "be stopped.")
        for line in split_lines(self.pen, deck, load("serif", 16), INNER - 40):
            self.centred(line, load("serif", 16))
            self.y += 4
        self.y += 6
        self.bar(2)

    def seconds(self):
        self.y += 10
        width = (INNER - 24) // 2
        stories = [
            ("SPAIN  \u2014  VOTERS HEAD TO THE POLLS",
             "Spaniards vote today with the far right in sight of power; "
             "PM S\u00e1nchez seeks another term against a conservative "
             "challenge."),
            ("GAZA  \u2014  TWO AID WORKERS KILLED",
             "An Israeli strike kills two M\u00e9decins Sans Fronti\u00e8res "
             "staff in Gaza, the charity says; a Hamas chief\u2019s son "
             "survives a dawn airstrike."),
        ]
        bottoms = []
        for i, (head, body) in enumerate(stories):
            x = EDGE + i * (width + 24)
            saved = self.y
            self.block(x, head, load("serif_b", 19), width, 23)
            self.y += 2
            self.block(x, body, load("serif", 13), width, 18)
            bottoms.append(self.y)
            self.y = saved
        self.y = max(bottoms) + 6
        self.bar(1)

    def grid(self):
        self.y += 10
        top = self.y
        gap = 18
        cell_w = (INNER - 2 * gap) // 3
        cell_h = 228
        sections = [
            ("EUROPE", [
                "Ukraine drone attacks escalate; Kyiv and the Kremlin "
                "report new strikes.",
                "Ukraine hits three Russian oil facilities deep inside "
                "Russia.",
                "IAEA chief defends appointing a Russian official "
                "sanctioned by Ukraine.",
                "France airport unions warn of a strike 17\u201320 Dec, "
                "over Christmas.",
                "Two migrants die as more than 1,100 land on Greek "
                "islands in two days.",
                "91,615 first EU residence permits for US nationals in "
                "2025, most since 2013.",
            ]),
            ("MIDDLE EAST", [
                "Hamas chief al-Hayya\u2019s son survives an Israeli dawn "
                "airstrike.",
                "Gaza toll since the Oct 2025 ceasefire: 1,705 killed, "
                "health ministry says.",
                "US disables a 15th ship breaching its Iran port "
                "blockade in the Gulf of Oman.",
                "Houthi strike kills at least 11, including children, "
                "in southwestern Yemen.",
                "Pakistan and Turkey pledge support for Saudi Arabia "
                "against Houthi attacks.",
                "Eight states urge the Palestinian Authority to hold "
                "elections by early 2027.",
            ]),
            ("ASIA\u2013PACIFIC", [
                "Myanmar airstrike hits a village school; at least 30 "
                "killed, opposition says.",
                "Afghanistan school blast kills 7, wounds more than 90 "
                "in Kunar province.",
                "Sarawak: GPS wins a record 29 seats unopposed on "
                "nomination day.",
                "Australia: conservatives win a landslide in Victoria "
                "state.",
                "Thailand to ban chemical exports used in Myanmar "
                "rare-earth mining on Monday.",
                "India widens bottled-water crackdown as a Bisleri "
                "sample shows bacteria.",
            ]),
            ("AMERICAS", [
                "Honduras bus crash kills 9, injures 28 after plunging "
                "into a ravine.",
                "Brazil police arrest a former Banco Master CEO in a "
                "fraud probe.",
                "Thanksgiving storm: East Coast cleanup under way, power "
                "returning.",
                "US Army deploys its first operational Dark Eagle unit.",
                "US Supreme Court weighs a challenge to the "
                "assault-weapons ban.",
                "US investigators seek Kenya refugee records in an "
                "Ilhan Omar probe.",
            ]),
            ("AFRICA", [
                "Guinea-Bissau\u2019s military rulers postpone elections "
                "to November 2028.",
                "Niger: 13 soldiers killed, 20 wounded in an "
                "IS-claimed attack on a guard post.",
                "Johannesburg elects Herman Mashaba as mayor in an "
                "ANC-backed deal.",
                "Kenya court convicts starvation-cult leader Mackenzie "
                "over 123 deaths.",
                "Burundi bars opposition leader Agathon Rwasa from the "
                "2027 presidential race.",
                "Somalia airstrikes kill two senior al-Shabaab "
                "commanders in Hiran.",
            ]),
            ("TECH, MARKETS & SPORT", [
                "Korea Post confirms a data breach affecting at least "
                "113,000 customers.",
                "Wall Street closes its best week since April 2025 as "
                "Trump pauses tariffs.",
                "Russell takes pole for the Qatar Grand Prix; the race "
                "runs today.",
                "Chess: a fourth straight Gukesh\u2013Sindarov draw leaves "
                "the title match 2\u20132.",
                "Cricket: India 206\u20138 replying to New Zealand\u2019s "
                "356, day three of the 2nd Test.",
                "Mets sign left-hander Alex Vesia on a three-year, $39 "
                "million deal.",
            ]),
        ]
        for pos, (title, items) in enumerate(sections):
            row, col = divmod(pos, 3)
            x = EDGE + col * (cell_w + gap)
            box_top = top + row * (cell_h + 10)
            self.pen.rectangle([x, box_top, x + cell_w, box_top + cell_h],
                               fill=PANEL, outline=BLACK, width=1)
            self.pen.text((x + 10, box_top + 7), title,
                          font=load("sans_b", 16), fill=CRIMSON)
            self.pen.rectangle([x + 10, box_top + 30, x + cell_w - 10,
                                box_top + 31], fill=CRIMSON)
            item_y = box_top + 38
            item_font = load("sans", 12)
            for entry in items:
                lines = split_lines(self.pen, entry, item_font, cell_w - 20)
                for j, line in enumerate(lines):
                    prefix = "\u2022 " if j == 0 else "    "
                    self.pen.text((x + 10, item_y), prefix + line,
                                  font=item_font, fill=BLACK)
                    item_y += 14
                item_y += 2
                if item_y > box_top + cell_h - 14:
                    break
        self.y = top + 2 * cell_h + 10 + 8
        self.bar(2)

    def timeline(self):
        self.y += 8
        self.pen.text((EDGE, self.y), "THE DAY IN UTC  \u2014  AS REPORTED",
                      font=load("sans_b", 14), fill=CRIMSON)
        self.y += 22
        marks = [
            ("00:03", "MSF denounces Israeli strike killing two Gaza staff"),
            ("00:18", "India 206\u20138 at lunch, day three, 2nd Test"),
            ("00:55", "Guinea-Bissau postpones elections to 2028"),
            ("01:01", "Ukraine drone attacks escalate"),
            ("01:30", "China: \u2018reunification cannot be stopped\u2019"),
        ]
        tx, ty = EDGE, self.y
        placed = 0
        for stamp, event in marks:
            label = stamp + "  " + event
            width = (self.pen.textlength(label, font=load("sans", 13)) + 30)
            if tx + width > PAGE - EDGE and placed > 0:
                tx, ty = EDGE, ty + 19
                placed = 0
            self.pen.text((tx, ty), stamp, font=load("sans_b", 13),
                          fill=CRIMSON)
            offset = self.pen.textlength(stamp + "  ", font=load("sans_b", 13))
            self.pen.text((tx + offset, ty), event, font=load("sans", 13),
                          fill=BLACK)
            tx += width
            placed += 1
        self.y = ty + 19 + 6
        self.bar(1)

    def footer(self):
        self.y += 8
        note = ("Sources: Reuters, AP, BBC, New Sunday Times, "
                "AfricaFrontPage, PANA, ChessBase India. All stories "
                "happened, or were first reported, on 29 Nov 2026 (see "
                "README for the few late-28-Nov items carried in the "
                "29 Nov morning cycle).")
        self.block(EDGE, note, load("serif", 12), INNER, 17, GREY)
        self.y += 4
        foot = load("sans", 13)
        line = "THE WORLD IN ONE DAY  \u2014  SUNDAY, 29 NOVEMBER 2026"
        width = self.pen.textlength(line, font=foot)
        self.pen.text(((PAGE - width) / 2, PAGE - 26), line, font=foot,
                      fill=GREY)

    def save(self):
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, "entry.png")
        self.image.save(target, "PNG")
        print(f"wrote {target} {os.path.getsize(target)} bytes "
              f"{self.image.size} (layout ends y={self.y})")


if __name__ == "__main__":
    page = FrontPage()
    page.masthead()
    page.lead()
    page.seconds()
    page.grid()
    page.timeline()
    page.footer()
    page.save()
