#!/usr/bin/env python3
"""Draw the 29 November 2026 front page: 100 real stories, one image.

Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
Reads nothing but this file's own story list; writes entry.png next to it.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 232)
INK = (18, 18, 18)
RED = (163, 18, 18)
GREY = (90, 84, 72)
RULE = (60, 55, 45)
CELL_BG = (255, 253, 245)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_one_line(draw, text, fnt, width):
    """Trim words from the end until the line fits; add ellipsis if trimmed."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    words = text.split()
    while words and draw.textlength(" ".join(words) + " \u2026", font=fnt) > width:
        words.pop()
    return " ".join(words) + " \u2026"


BIG = [
    ("AFGHANISTAN",
     "Blast beside Afghan school kills 10",
     "Mining-explosives depot explodes in Asadabad, Kunar; about 110 "
     "wounded, most of them children."),
    ("SPAIN",
     "Spain votes in snap election",
     "38.7m voters choose 350 Congress seats; final polls put the PP and "
     "Vox ahead of S\u00e1nchez's Socialists."),
    ("TAIWAN",
     "KMT holds Taipei as DPP gains",
     "Chiang Wan-an re-elected mayor; DPP takes at least 9 of 22 races; "
     "the nuclear referendum passes, 62% yes."),
    ("MYANMAR",
     "Airstrike on wedding kills about 20",
     "Military jet hits wedding preparations in Moe Bye; rescuers count "
     "21 dead, five of them children."),
    ("THE GULF",
     "Houthi missile at Riyadh intercepted",
     "Saudi defences down a cruise missile overnight; tankers hit mines "
     "near Khasab as the Iran war widens."),
    ("MARKETS",
     "Wall Street's best Thanksgiving week since 2008",
     "S&P 500 +5.6% on the week to 7,297; Nasdaq +6.7%; OPEC+ meets Sunday."),
]

# Each brief is one line: "KICKER \u2014 text". 94 of them; 6 big + 94 = 100 stories.
BRIEFS = [
    ("UKRAINE", "Russia claims 1,246 drones downed"),
    ("UKRAINE", "Kyiv: 141 of 162 Russian drones downed"),
    ("UKRAINE", "Kyiv proposes a Black Sea ceasefire"),
    ("UKRAINE", "Zelenskyy: sea drones hit corvette"),
    ("UKRAINE", "10 civilians killed in Russian strikes"),
    ("UKRAINE", "Drone hits bus in Bryansk; nine hurt"),
    ("GAZA", "Funerals for two MSF staff killed in Gaza City"),
    ("GAZA", "MSF staff killed in Gaza now stands at 17"),
    ("GAZA", "Hamas: leader's son survives Israeli strike"),
    ("ISRAEL", "Netanyahu offers unity deal to Eisenkot"),
    ("USA", "Hackers breach Air Force cloud Cloud One"),
    ("USA", "Trump calls GDP figures \u201cfake\u201d, demands probe"),
    ("USA", "Q3 growth revised up to 4.3% from 3.4%"),
    ("USA", "Zelenskyy: Putin \u201cfriend\u201d talk echoes Hitler"),
    ("EU", "Leaders fail to agree Ukraine funding; deferred"),
    ("GERMANY", "Record \u20ac556bn budget passes Bundestag"),
    ("GERMANY", "Budget includes \u20ac11.6bn in Ukraine aid"),
    ("UK", "Net migration falls to lowest since 1997"),
    ("UK", "Pensions Dept confirms deliberate cyber attack"),
    ("UK", "Six drones spotted near RAF Lakenheath base"),
    ("ITALY", "Italy bans niqabs in schools"),
    ("RUSSIA", "Bans buckwheat exports for six months"),
    ("RUSSIA", "Extends jet-fuel export ban to March 2027"),
    ("N. KOREA", "Kim vows to build more nuclear weapons"),
    ("NATO", "Five members order 400+ CV9035s"),
    ("POLAND", "Poland signs $300m Palantir AI contract"),
    ("T\u00dcRKIYE", "Erdo\u011fan ratifies Makkah defence treaty"),
    ("ARGENTINA", "Loses bid to halt Sea Lion oil drilling"),
    ("ARGENTINA", "Congress bans money-printing for govt"),
    ("COSTA RICA", "Bars UN rapporteur Albanese at airport"),
    ("INDIA", "97 MPs' seats change in delimitation"),
    ("INDIA", "Global cyber scam ring broken up; 164 rescued"),
    ("KENYA", "Cult leader Mackenzie guilty over 123 deaths"),
    ("PERU", "Army helicopter crash kills eight in VRAEM"),
    ("PERU", "El Ni\u00f1o floods hit Peru and Ecuador"),
    ("UGANDA", "First mRNA Ebola vaccine trial begins"),
    ("S. SUDAN", "Voter registration closes for first elections"),
    ("UN", "Hunger warning for the Middle East deepens"),
    ("UN", "Peacekeepers prepare to leave southern Lebanon"),
    ("YEMEN", "Gulf of Aden ship hijack ends; crew safe"),
    ("N. ZEALAND", "Coalition falls short of a majority"),
    ("CHINA", "Factory profits grow fastest in five months"),
    ("CHINA", "Military tests Taiwan landing tactics in drills"),
    ("CHINA", "Shares soar; Shanghai +3.7%, STAR 50 +15%"),
    ("KUWAIT", "Two Italians killed by drone debris"),
    ("KUWAIT", "A Kuwaiti and a Pakistani also wounded"),
    ("SAUDI", "Coalition strikes Houthi targets in Yemen"),
    ("SAUDI", "Ballistic missile toward Al-Shuqaiq intercepted"),
    ("SAUDI", "Houthis claim Riyadh airport strikes"),
    ("HORMUZ", "IRGC: two tankers hit mines, exploded"),
    ("HORMUZ", "Iran claims drone downed over the strait"),
    ("SPAIN", "Feij\u00f3o could become PM; far right eyes office"),
    ("SPAIN", "100,727 staff mobilised for election security"),
    ("TAIWAN", "Nuclear vote: 7.43m yes, 4.56m no"),
    ("TAIWAN", "DPP wins at least 9 of 22 mayoral races"),
    ("TAIWAN", "China flies 33 warplanes around the island"),
    ("AFGHANISTAN", "Officials blame negligence at depot"),
    ("MYANMAR", "School strike in Magway kills 20+"),
    ("MYANMAR", "Third strike hits Mrauk-U in Rakhine"),
    ("MYANMAR", "Toll tops 60 in three days of strikes"),
    ("USA", "Two American jets clip wingtips in Washington"),
    ("USA", "FAA investigates Reagan airport collision"),
    ("USA", "Thanksgiving storm batters Pennsylvania, N.Y."),
    ("AUSTRALIA", "Labor loses Victoria after 12 years"),
    ("MARKETS", "S&P 7,297; Nasdaq 24,130; Dow 50,775"),
    ("MARKETS", "Dow posts best week since 2022, +5.5%"),
    ("MARKETS", "Gold near $3,650; silver up 7.8%"),
    ("MARKETS", "Bitcoin slips below $60,000"),
    ("MARKETS", "Brent crude nears $97 on Gulf tensions"),
    ("MARKETS", "OPEC+ meets Sunday on 2027 output"),
    ("MARKETS", "Black Friday online sales seen at $12.9bn"),
    ("MARKETS", "US trade deficit widens to $149.5bn"),
    ("MARKETS", "Anthropic shares jump nearly 11%"),
    ("MARKETS", "S&P puts Nvidia on downgrade watch"),
    ("MARKETS", "Micron +7.6%, SanDisk +16% in chip rally"),
    ("MARKETS", "Amazon +4% on Black Friday data"),
    ("MARKETS", "Fed blackout ahead of Dec meeting"),
    ("MARKETS", "US jobs report due Friday, Dec 4"),
    ("SPORT", "Spain beat Britain 2-0, into Davis Cup final"),
    ("SPORT", "Alcaraz beats Fery 6-2, 6-1 in Bologna"),
    ("SPORT", "Davis Cup final: Spain face Italy"),
    ("SPORT", "Gukesh-Sindarov Game 4 drawn; 2-2"),
    ("SPORT", "Pant passes Stokes as top WTC six-hitter"),
    ("SPORT", "Lyon dropped; ends 13-year spin reign"),
    ("SPORT", "Malinin wins NHK Trophy despite early error"),
    ("SPORT", "Macy's 100th parade steps off two days late"),
    ("SPORT", "Macy's honours Fiona the hippo with balloon"),
    ("SPORT", "LL Cool J, Gloria Gaynor join parade lineup"),
    ("SCIENCE", "Hera shows DART's stadium-sized crater"),
    ("SCIENCE", "AI may have cracked encryption maths"),
    ("SCIENCE", "Pakistan leaders call first astronaut in orbit"),
    ("CALIFORNIA", "5.0 quake off Manhattan Beach"),
    ("CALIFORNIA", "Tremors felt across Los Angeles"),
    ("CALIFORNIA", "Smoke seen at El Segundo refinery"),
]

assert len(BRIEFS) == 94, len(BRIEFS)
assert len(BIG) + len(BRIEFS) == 100


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 24  # side margin

    # --- masthead ---
    y = 16
    f_title = font(SERIF_B, 44)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, y), title,
           font=f_title, fill=INK)
    y += 52
    f_date = font(SANS_B, 15)
    date = "SUNDAY 29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, y), date,
           font=f_date, fill=RED)
    y += 22
    f_sub = font(SANS, 11)
    sub = "100 stories from every continent  \u2022  One day, one page"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub,
           font=f_sub, fill=GREY)
    y += 20
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 10

    # --- big six: 2 rows x 3 columns ---
    f_kick = font(SANS_B, 12)
    f_head = font(SERIF_B, 17)
    f_deck = font(SANS, 11.5)
    col_w = (W - 2 * mx - 2 * 10) // 3
    row_h = 104
    for i, (kick, head, deck) in enumerate(BIG):
        r, c = divmod(i, 3)
        x0 = mx + c * (col_w + 10)
        y0 = y + r * (row_h + 8)
        d.rectangle([x0, y0, x0 + col_w, y0 + row_h], fill=CELL_BG,
                    outline=RULE, width=1)
        d.text((x0 + 9, y0 + 7), kick, font=f_kick, fill=RED)
        lines = wrap(d, head, f_head, col_w - 18)
        ly = y0 + 26
        for ln in lines[:2]:
            d.text((x0 + 9, ly), ln, font=f_head, fill=INK)
            ly += 20
        dlines = wrap(d, deck, f_deck, col_w - 18)
        for ln in dlines[:3]:
            d.text((x0 + 9, ly), ln, font=f_deck, fill=INK)
            ly += 14
    y += 2 * row_h + 8 + 12

    # --- briefs header ---
    f_sec = font(SANS_B, 14)
    sec = "THE DAY IN BRIEF \u2014 94 MORE STORIES"
    d.text((mx, y), sec, font=f_sec, fill=INK)
    d.line([(mx, y + 22), (W - mx, y + 22)], fill=RULE, width=1)
    y += 30

    # --- briefs: 3 columns, one line each ---
    f_bkick = font(SANS_B, 10.5)
    f_btext = font(SANS, 10.5)
    bcol_w = (W - 2 * mx - 2 * 14) // 3
    rows = (len(BRIEFS) + 2) // 3
    lh = 17.5
    for i, (kick, text) in enumerate(BRIEFS):
        c, r = divmod(i, rows)
        x0 = mx + c * (bcol_w + 14)
        y0 = y + r * lh
        kw = d.textlength(kick + " \u2014 ", font=f_bkick)
        line = fit_one_line(d, kick + " \u2014 " + text, f_btext, bcol_w - 4)
        # draw kicker bold, rest regular
        d.text((x0, y0), kick + " \u2014 ", font=f_bkick, fill=RED)
        rest = line[len(kick) + 3:]
        d.text((x0 + kw, y0), rest, font=f_btext, fill=INK)
    y += rows * lh + 8

    # --- footer ---
    f_foot = font(SANS, 10)
    foot = ("Sources: AP, Reuters, AFP, BBC and wire reports \u2022 "
            "Every story happened or was first reported 28\u201329 Nov 2026")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, H - 24), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size, "stories:", len(BIG) + len(BRIEFS))


if __name__ == "__main__":
    main()
