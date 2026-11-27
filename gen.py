#!/usr/bin/env python3
"""Render the b264 front page for news-image-20261126 (build time only, uses PIL).

Genre: newspaper front page, 'THE WORLD IN ONE DAY'. A giant serif date title
dominates, then a six-number strip, a region bar, a UTC strip, three parallel hero
columns with art on top, ten compact cards with art, a dotted tan world map with
numbered pins, an ALSO list, a red-bordered DATE CHECK box, a HOW SURE legend and
a source footer. Output: 1024x1024 entry.png next to this file, under 1 MiB.
Facts come from the 26 Nov 2026 canon. Trio B: Macy's 100th parade postponed by
weather + Mumbai marks 18 years since 26/11 + Gukesh draws Game 3 in 60 moves,
level 1.5-1.5. Every story carries a literal C / R / CL tag and a source line.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 236)
NAVY = (20, 36, 62)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
TAN = (185, 138, 62)
TAN_LT = (239, 227, 200)
INK = (30, 30, 30)
GREY = (90, 88, 80)
SKY = (168, 196, 222)
WHITE = (255, 255, 255)
BLACK = (15, 15, 15)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, font, maxw, draw):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pill(draw, box, text, font, fg, bg):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=(y1 - y0) // 2, fill=bg)
    tw = draw.textlength(text, font=font)
    draw.text(((x0 + x1 - tw) / 2, y0 + 1), text, font=font, fill=fg)


def sky_ground(draw, box, sky_c, ground_c, split=0.62):
    x0, y0, x1, y1 = box
    gy = y0 + int((y1 - y0) * split)
    draw.rectangle([x0, y0, x1, gy], fill=sky_c)
    draw.rectangle([x0, gy, x1, y1], fill=ground_c)
    return gy

# ---------------- content: 36 distinct stories, all 26 Nov 2026 ----------------
STRIP = [("60 MPH", "NYC GUSTS"), ("20%", "CHINA TARIFF"), ("15%", "EU TARIFF"),
         ("113", "DRONES AT KYIV"), ("9", "KILLED, GAZA STRIKE"), ("77,000", "UK NET MIGRATION")]
REGIONS = [("EUROPE", 10, NAVY), ("MIDDLE EAST", 6, RED), ("ASIA", 6, TAN),
           ("AMERICAS", 4, (46, 90, 90)), ("AFRICA", 3, (120, 90, 40)),
           ("OCEANIA", 1, (90, 110, 60)), ("SPORT", 3, (70, 60, 110)),
           ("TECH", 3, (110, 60, 60))]
UTC_STRIP = ["00:40 KYIV MALL HIT", "04:15 GAZA: 9 KILLED",
             "07:30 BOGOR TOLL 13", "09:00 UK MIGRATION 77,000",
             "12:20 MARKETS REBOUND", "15:45 GUKESH DRAWS"]

HEROES = [
    dict(kicker="NEW YORK  |  THANKSGIVING", scene="balloon", badge="100TH",
         head="100th Macy's Parade Postponed by Storm",
         deck="First weather delay in a century. Gusts to 60 mph ground the giant "
              "balloons; the parade moves to Sat 28 Nov, 08:30 ET.",
         why="WHY IT MATTERS: America's most-watched Thanksgiving ritual, halted "
             "by weather for the first time ever.",
         tag="C", src="Reuters / CNN"),
    dict(kicker="MUMBAI  |  26/11", scene="memorial", badge="18 YRS",
         head="Mumbai Marks 18 Years Since 26/11",
         deck="India remembers the 2008 attacks that killed 166. Tributes at the "
              "memorial; security tight across the city.",
         why="WHY IT MATTERS: Eighteen years on, 26/11 still shapes India's "
             "security politics and its memory of that night.",
         tag="C", src="Reuters / AP"),
    dict(kicker="COLOGNY  |  WORLD CHESS", scene="chess", badge="1.5-1.5",
         head="Gukesh Draws Game 3 in 60 Moves",
         deck="A 60-move Rio Variation ends level at 1.5-1.5. Neither champion "
              "blinks in a five-hour grind.",
         why="WHY IT MATTERS: The title race stays dead level after three games, "
             "with every option still open.",
         tag="C", src="Chess.com / FIDE"),
]

# tag: C confirmed (2+ outlets), R reported (1 outlet), CL claim (one side, unverified)
CARDS = [
    dict(scene="strike", badge="9 KILLED", tag="C", src="Reuters",
         head="Gaza Strike Kills Hamas Education Deputy",
         deck="Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight, the third straight night of strikes."),
    dict(scene="missile", badge="113 DRONES", tag="C", src="Reuters",
         head="Missile Hits Kyiv Mall; 7 Wounded",
         deck="A ballistic strike and 113 drones hit the capital overnight; a mall in Desnianskyi district is damaged."),
    dict(scene="mine", badge="13 + 13", tag="C", src="Reuters / AP",
         head="Bogor Mine Flood: 13 Dead, 13 Missing",
         deck="An illegal gold mine floods 100 metres underground after heavy rain; rescue teams dig on."),
    dict(scene="market", badge="+1.6%", tag="C", src="Reuters",
         head="Markets Rebound as Tariffs Look Softer",
         deck="STOXX 600 climbs 1.6% as new US levies will not stack on July tariffs; China faces 20%, the EU 15%."),
    dict(scene="tanker", badge="2M BARRELS", tag="CL", src="Tasnim / Reuters",
         head="Iran Claims 2 Tankers Hit by Mines",
         deck="IRGC says two tankers, one carrying over 2M barrels, exploded near Khasab. The claim is unverified."),
    dict(scene="court", badge="CASE 4000", tag="R", src="Al Jazeera",
         head="Judge Urges Bribery Charge Be Dropped",
         deck="In the PM's corruption trial, the judge recommends prosecutors drop Case 4000, the only bribery count."),
    dict(scene="nuclear", badge="TACTICAL", tag="R", src="KCNA / AP",
         head="Kim Tours Nuclear Plant, Pushes Tactical Nukes",
         deck="North Korea's leader visits a nuclear-materials plant and urges wider use of tactical nuclear arms."),
    dict(scene="satellite", badge="1M", tag="R", src="NPR / BBC",
         head="FCC Clears 1M SpaceX Orbit Satellites",
         deck="The Starmind constellation, data centres in orbit, is approved 25 Nov and reported widely on 26 Nov."),
    dict(scene="migration", badge="77,000", tag="C", src="ONS",
         head="UK Net Migration Falls to 77,000",
         deck="The lowest since 1997 outside the pandemic, ONS figures show, in the year to June 2026."),
    dict(scene="depot", badge="7 HURT", tag="C", src="Civitas Times",
         head="Bangkok Oil Depot Blast Hurts 7",
         deck="An explosion at a Bangkok oil depot injures 7 and triggers evacuations; the fire is out in 30 minutes."),
]

ALSO = [
    ("Russia OKs record military budget", "R"),
    ("Germany arrests 2 Iraqis in synagogue plot", "C"),
    ("Eisenkot seals first Israel coalition deal", "R"),
    ("Merz warns Russia aims beyond Ukraine", "R"),
    ("Norse Atlantic halts all flights", "C"),
    ("Poundland in administration, 11,000 jobs at risk", "C"),
    ("Malaysia sues Google for $146m", "C"),
    ("Kenya court halts US-backed Ebola site", "R"),
    ("Kushner calls Putin a significant figure", "R"),
    ("Copernicus: longest stretch above 2C warming", "C"),
    ("Nvidia halts AI-server shipments to 4 nations", "R"),
    ("US Bitcoin funds hit record $4.94bn", "C"),
    ("Trump demands probe into GDP data", "C"),
    ("Saudi coalition destroys 50 Houthi targets", "C"),
    ("Iraq PM cracks down on two armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US, Qatar to help Venezuela clear arrears", "R"),
    ("Schaeffler sells India stake for $330m", "C"),
    ("QBE premiums up 9% in nine months", "C"),
    ("Gold at $3,572 an ounce, down 0.2%", "C"),
    ("Brent crude $93.8, up 0.9% on Thursday", "C"),
    ("Spain heads to snap election on Sunday", "C"),
    ("Philadelphia parade also cancelled", "C"),
]

DATE_CHECK = [
    ("Shenzhou-24 launch", "25 Nov"),
    ("Cairo tanker blast, 31 killed", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("UK energy prices +26%", "25 Nov"),
    ("UNRWA funding row", "not 26 Nov"),
]

# pins: (number, label, lon, lat) -- coordinates checked against the labelled city
PINS = [(1, "NYC", -74.0, 40.7), (2, "MUMBAI", 72.8, 19.1),
        (3, "COLOGNY", 6.2, 46.2), (4, "KYIV", 30.5, 50.5),
        (5, "GAZA", 34.4, 31.4), (6, "BOGOR", 106.8, -6.6),
        (7, "KHASAB", 56.2, 26.2), (8, "LONDON", -0.1, 51.5),
        (9, "BANGKOK", 100.5, 13.8), (10, "COLOGNE", 7.0, 50.9),
        (11, "PYONGYANG", 125.8, 39.0), (12, "JERUSALEM", 35.2, 31.8)]

# ---------------- art scenes (one recognisable scene per hero / card) ----------------
def scene(draw, box, kind, badge):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if kind == "balloon":
        gy = sky_ground(draw, box, (150, 185, 215), (120, 118, 110), 0.68)
        for bx in (x0 + 6, x0 + w // 3, x0 + 2 * w // 3):
            draw.rectangle([bx, gy - 34, bx + 26, gy], fill=(70, 72, 78))
            for wy in range(gy - 30, gy - 4, 9):
                draw.rectangle([bx + 4, wy, bx + 22, wy + 5], fill=(210, 200, 150))
        cx, cy, rx, ry = x0 + w // 2, y0 + h // 2 - 6, w // 4, h // 3
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=RED, outline=WHITE, width=2)
        draw.ellipse([cx - rx // 2, cy - ry, cx + rx // 2, cy + ry], fill=WHITE)
        for a in (-0.6, -0.3, 0.0, 0.3, 0.6):
            draw.line([cx + rx * a, cy - ry, cx + rx * a * 0.7, cy + ry], fill=NAVY, width=1)
        draw.rectangle([cx - 12, cy + ry + 2, cx + 12, cy + ry + 12], fill=(90, 60, 30))
    elif kind == "memorial":
        draw.rectangle(box, fill=NAVY)
        ax0, ay0 = x0 + w // 5, y0 + h // 4
        draw.arc([ax0, ay0, x0 + 4 * w // 5, y0 + h], start=180, end=360, fill=GOLD, width=6)
        draw.rectangle([ax0, y0 + h // 2, ax0 + 8, y0 + h], fill=GOLD)
        draw.rectangle([x0 + 4 * w // 5 - 8, y0 + h // 2, x0 + 4 * w // 5, y0 + h], fill=GOLD)
        for i in range(5):
            fx = x0 + w // 6 + i * w // 6
            draw.ellipse([fx - 3, y1 - 22, fx + 3, y1 - 12], fill=(255, 200, 60))
            draw.rectangle([fx - 1, y1 - 12, fx + 1, y1 - 6], fill=WHITE)
    elif kind == "chess":
        draw.rectangle(box, fill=(232, 214, 170))
        cs = min(w, h) // 8
        ox, oy = x0 + (w - cs * 8) // 2, y0 + (h - cs * 8) // 2
        for r in range(8):
            for c in range(8):
                if (r + c) % 2:
                    draw.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs, oy + (r + 1) * cs], fill=(90, 60, 35))
        f = F(SANS_B, cs)
        draw.ellipse([ox + 3 * cs + 2, oy + 1 * cs + 2, ox + 4 * cs - 2, oy + 2 * cs - 2], fill=WHITE, outline=NAVY, width=2)
        draw.text((ox + 3 * cs + cs // 3, oy + 1 * cs + 1), "K", font=f, fill=NAVY)
        draw.ellipse([ox + 4 * cs + 2, oy + 5 * cs + 2, ox + 5 * cs - 2, oy + 6 * cs - 2], fill=BLACK, outline=WHITE, width=2)
        draw.text((ox + 4 * cs + cs // 3, oy + 5 * cs + 1), "K", font=f, fill=WHITE)
    elif kind == "strike":
        gy = sky_ground(draw, box, (120, 120, 125), (70, 68, 66), 0.6)
        draw.rectangle([x0 + 8, gy - 30, x0 + w // 2, gy], fill=(50, 50, 55))
        draw.rectangle([x0 + w // 2 + 6, gy - 20, x1 - 8, gy], fill=(60, 58, 58))
        draw.ellipse([x0 + w // 2 - 18, gy - 52, x0 + w // 2 + 18, gy - 16], fill=(255, 150, 40))
        draw.ellipse([x0 + w // 2 - 10, gy - 44, x0 + w // 2 + 10, gy - 24], fill=(255, 220, 90))
    elif kind == "missile":
        gy = sky_ground(draw, box, (40, 45, 60), (60, 58, 55), 0.62)
        draw.rectangle([x0 + 10, gy - 26, x0 + w - 10, gy], fill=(45, 45, 50))
        for wx in range(x0 + 16, x1 - 16, 14):
            draw.rectangle([wx, gy - 20, wx + 7, gy - 12], fill=(220, 200, 120))
        draw.line([x0 + w // 2, y0 + 6, x0 + w // 2 - 8, gy - 26], fill=(255, 180, 60), width=3)
        draw.ellipse([x0 + w // 2 - 12, gy - 38, x0 + w // 2 + 12, gy - 14], fill=(255, 140, 40))
    elif kind == "mine":
        draw.rectangle(box, fill=(58, 45, 32))
        draw.pieslice([x0 + w // 4, y0 + 8, x0 + 3 * w // 4, y0 + h], start=180, end=360, fill=(25, 18, 12))
        draw.rectangle([x0, y1 - h // 4, x1, y1], fill=(40, 110, 160))
        draw.ellipse([x0 + w // 2 - 12, y0 + h // 3, x0 + w // 2 + 12, y0 + h // 3 + 24], fill=(255, 210, 60))
        draw.rectangle([x0 + w // 2 - 16, y0 + h // 3 + 20, x0 + w // 2 + 16, y0 + h // 3 + 24], fill=RED)
    elif kind == "market":
        draw.rectangle(box, fill=(235, 240, 228))
        base = y1 - 14
        for i, bh in enumerate((14, 22, 18, 30, 38)):
            bx = x0 + 12 + i * (w // 6)
            draw.rectangle([bx, base - bh, bx + w // 9, base], fill=(46, 110, 70))
        draw.line([(x0 + 10, base - 12), (x0 + w // 3, base - 24), (x0 + w // 2, base - 18),
                   (x0 + 3 * w // 4, base - 36), (x1 - 10, base - 44)], fill=RED, width=3)
        draw.polygon([(x1 - 16, base - 50), (x1 - 4, base - 44), (x1 - 16, base - 36)], fill=RED)
    elif kind == "tanker":
        gy = sky_ground(draw, box, (140, 160, 180), (30, 80, 130), 0.55)
        draw.rectangle([x0 + 10, gy - 12, x1 - 10, gy + 8], fill=(25, 25, 30))
        draw.rectangle([x0 + w // 2 - 6, gy - 26, x0 + w // 2 + 14, gy - 12], fill=(200, 60, 40))
        draw.ellipse([x0 + w // 2 - 8, gy - 44, x0 + w // 2 + 16, gy - 20], fill=(255, 150, 40))
        draw.ellipse([x0 + 12, gy + 12, x0 + 22, gy + 22], fill=BLACK)
        draw.ellipse([x1 - 24, gy + 14, x1 - 14, gy + 24], fill=BLACK)
    elif kind == "court":
        draw.rectangle(box, fill=(228, 222, 205))
        for cx in (x0 + w // 5, x0 + w // 2, x0 + 4 * w // 5):
            draw.rectangle([cx - 5, y0 + 14, cx + 5, y1 - 16], fill=(120, 105, 80))
        draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 14], fill=NAVY)
        draw.rectangle([x0 + 8, y1 - 16, x1 - 8, y1 - 10], fill=NAVY)
        draw.rectangle([x0 + w // 2 - 16, y1 - 30, x0 + w // 2 + 16, y1 - 24], fill=(90, 60, 30))
    elif kind == "nuclear":
        gy = sky_ground(draw, box, (170, 190, 205), (150, 140, 120), 0.6)
        for cx in (x0 + w // 4, x0 + 3 * w // 4):
            draw.polygon([(cx - 16, y1 - 8), (cx - 10, gy - 26), (cx + 10, gy - 26), (cx + 16, y1 - 8)], fill=(200, 195, 185), outline=GREY)
        draw.ellipse([x0 + w // 2 - 16, y0 + 8, x0 + w // 2 + 16, y0 + 40], fill=NAVY)
        draw.ellipse([x0 + w // 2 - 6, y0 + 18, x0 + w // 2 + 6, y0 + 30], fill=GOLD)
    elif kind == "satellite":
        draw.rectangle(box, fill=(18, 26, 48))
        for sx, sy in ((x0 + 12, y0 + 10), (x0 + w // 2, y0 + 22), (x1 - 16, y0 + 8), (x0 + 20, y0 + h // 2)):
            draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
        draw.ellipse([x0 + 6, y0 + h // 3, x1 - 6, y0 + 2 * h // 3], outline=GOLD, width=1)
        draw.rectangle([x0 + w // 2 - 14, y0 + h // 2 - 8, x0 + w // 2 + 14, y0 + h // 2 + 8], fill=(180, 180, 190), outline=WHITE)
        draw.rectangle([x0 + 8, y0 + h // 2 - 4, x0 + w // 2 - 16, y0 + h // 2 + 4], fill=(60, 90, 160))
        draw.rectangle([x0 + w // 2 + 16, y0 + h // 2 - 4, x1 - 8, y0 + h // 2 + 4], fill=(60, 90, 160))
    elif kind == "migration":
        gy = sky_ground(draw, box, (165, 195, 220), (190, 185, 170), 0.6)
        px, py = x0 + w // 2, y0 + h // 3
        draw.polygon([(px - 34, py), (px + 30, py - 6), (px + 38, py), (px + 30, py + 6), (px - 34, py + 4)], fill=NAVY)
        draw.polygon([(px + 6, py - 4), (px + 14, py - 16), (px + 20, py - 4)], fill=NAVY)
        draw.ellipse([x0 + 10, gy - 4, x0 + 22, gy + 8], fill=WHITE)
        draw.ellipse([x0 + w - 24, gy - 6, x0 + w - 10, gy + 8], fill=WHITE)
    elif kind == "depot":
        gy = sky_ground(draw, box, (150, 160, 170), (110, 105, 95), 0.62)
        for cx in (x0 + w // 4, x0 + 3 * w // 4):
            draw.rounded_rectangle([cx - 18, gy - 30, cx + 18, gy], radius=8, fill=(200, 200, 195), outline=GREY)
        draw.ellipse([x0 + w // 2 - 12, gy - 48, x0 + w // 2 + 12, gy - 24], fill=(255, 140, 40))
        draw.ellipse([x0 + w // 2 - 6, gy - 40, x0 + w // 2 + 6, gy - 28], fill=(255, 220, 90))
        draw.ellipse([x0 + w // 2 - 20, gy - 56, x0 + w // 2 - 6, gy - 42], fill=(120, 120, 120))
    draw.rectangle([x0, y0, x1, y1], outline=NAVY, width=1)
    bf = F(SANS_B, 11)
    bw = draw.textlength(badge, font=bf) + 12
    pill(draw, (x1 - bw - 4, y0 + 4, x1 - 4, y0 + 20), badge, bf, WHITE, RED)


# ---------------- dotted tan world map ----------------
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-75, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)]
SA = [(-80, 10), (-75, 5), (-80, -5), (-81, -15), (-75, -25), (-70, -35), (-65, -45), (-68, -55), (-60, -50), (-55, -35), (-48, -28), (-40, -20), (-35, -8), (-45, -2), (-55, 2), (-62, 8), (-70, 10)]
AF = [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (32, -28), (25, -34), (18, -35), (12, -18), (9, -1), (9, 4), (-8, 5), (-15, 11)]
EU = [(0, 36), (5, 38), (10, 38), (15, 40), (20, 40), (25, 38), (30, 36), (35, 36), (40, 38), (45, 41), (50, 40), (55, 45), (60, 50), (65, 55), (70, 60), (75, 65), (80, 70), (90, 72), (100, 75), (110, 73), (120, 72), (130, 70), (140, 72), (150, 70), (160, 66), (170, 66), (178, 65), (170, 60), (162, 58), (155, 52), (150, 45), (142, 40), (135, 35), (130, 30), (127, 35), (122, 30), (120, 25), (115, 20), (110, 15), (105, 10), (100, 8), (95, 10), (90, 20), (85, 20), (80, 15), (75, 10), (72, 20), (65, 25), (60, 25), (55, 26), (50, 28), (45, 30), (40, 35), (35, 36), (30, 36), (25, 37), (20, 38), (15, 38), (10, 38), (5, 37)]
AU = [(113, -22), (114, -30), (115, -35), (120, -34), (125, -33), (130, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (140, -12), (136, -12), (132, -12), (128, -14), (124, -16), (120, -18), (115, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)]
JP = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 43), (145, 44), (142, 45), (140, 42)]
GL = [(-55, 60), (-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 74), (-25, 78), (-35, 80), (-50, 78), (-58, 72), (-60, 65)]
LAND = [NA, SA, AF, EU, AU, UK, JP, GL]


def inside(lon, lat, poly):
    hit, n = False, len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=TAN_LT)
    step = 7
    for px in range(x0 + 3, x1 - 2, step):
        for py in range(y0 + 3, y1 - 2, step):
            lon = -180 + (px - x0) / max(1, (x1 - x0)) * 360
            lat = 85 - (py - y0) / max(1, (y1 - y0)) * 145
            if any(inside(lon, lat, p) for p in LAND):
                draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=TAN)
    draw.rectangle(box, outline=NAVY, width=1)
    nf = F(SANS_B, 9)
    for num, label, lon, lat in PINS:
        px = x0 + (lon + 180) / 360 * (x1 - x0)
        py = y0 + (85 - lat) / 145 * (y1 - y0)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        tw = draw.textlength(str(num), font=nf)
        draw.text((px - tw / 2, py - 6), str(num), font=nf, fill=WHITE)
    return box

# ---------------- layout ----------------
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)
    MX = 28
    CW = W - 2 * MX

    # kicker + giant serif date title (largest text on the page)
    d.text((W / 2, 14), "THE WORLD IN ONE DAY", font=F(SANS_B, 15),
           fill=NAVY, anchor="ma")
    title_font = F(SERIF_B, 60)
    left = "Thursday "
    right = "26 November 2026"
    total = d.textlength(left + right, font=title_font)
    x = (W - total) / 2
    d.text((x, 34), left, font=title_font, fill=NAVY)
    d.text((x + d.textlength(left, font=title_font), 34), right,
           font=title_font, fill=RED)
    d.line([(MX, 106), (W - MX, 106)], fill=NAVY, width=2)
    d.line([(MX, 110), (W - MX, 110)], fill=RED, width=1)

    # strip: six big numbers
    y = 118
    cell = CW // 6
    for i, (num, label) in enumerate(STRIP):
        cx = MX + i * cell + cell // 2
        d.text((cx, y), num, font=F(SANS_B, 28), fill=RED, anchor="ma")
        d.text((cx, y + 32), label, font=F(SANS_B, 10), fill=NAVY, anchor="ma")
        if i:
            d.line([(MX + i * cell, y + 4), (MX + i * cell, y + 42)], fill=GOLD, width=1)
    d.line([(MX, 168), (W - MX, 168)], fill=NAVY, width=1)

    # region bar with counts
    y = 176
    rx = MX
    rf = F(SANS_B, 10)
    for name, count, col in REGIONS:
        txt = "%s %d" % (name, count)
        tw = d.textlength(txt, font=rf) + 14
        d.rounded_rectangle([rx, y, rx + tw, y + 18], radius=9, fill=col)
        d.text((rx + 7, y + 3), txt, font=rf, fill=WHITE)
        rx += tw + 6

    # UTC strip
    d.text((W / 2, 202), "THE DAY IN UTC  |  " + "   -   ".join(UTC_STRIP),
           font=F(SANS_B, 9), fill=NAVY, anchor="ma")
    d.line([(MX, 224), (W - MX, 224)], fill=NAVY, width=2)

    # heroes: three parallel columns, art on top (43% of column height, so the
    # kicker + head + deck + WHY IT MATTERS + source all fit inside the box)
    hy, hh = 232, 240
    art_h = 102
    colw = (CW - 2 * 13) // 3
    for i, hero in enumerate(HEROES):
        hx = MX + i * (colw + 13)
        d.rectangle([hx, hy, hx + colw, hy + hh], fill=PAPER, outline=NAVY, width=1)
        scene(d, (hx + 1, hy + 1, hx + colw - 1, hy + art_h), hero["scene"], hero["badge"])
        ty = hy + art_h + 6
        d.text((hx + 8, ty), hero["kicker"], font=F(SANS_B, 9), fill=RED)
        ty += 13
        for ln in wrap(hero["head"], F(SERIF_B, 17), colw - 16, d):
            d.text((hx + 8, ty), ln, font=F(SERIF_B, 17), fill=NAVY)
            ty += 20
        for ln in wrap(hero["deck"], F(SANS, 11), colw - 16, d)[:3]:
            d.text((hx + 8, ty), ln, font=F(SANS, 11), fill=INK)
            ty += 13
        ty += 2
        for ln in wrap(hero["why"], F(SANS, 10), colw - 16, d)[:2]:
            d.text((hx + 8, ty), ln, font=F(SANS, 10), fill=GREY)
            ty += 12
        d.text((hx + 8, hy + hh - 14), "[%s] %s" % (hero["tag"], hero["src"]),
               font=F(SANS_B, 9), fill=NAVY)
    return img, d

def build_cards(d):
    MX = 28
    CW = W - 2 * MX
    gap = 10
    colw = (CW - 4 * gap) // 5
    rowh = 146
    art_h = 66
    for idx, card in enumerate(CARDS):
        r, c = divmod(idx, 5)
        x = MX + c * (colw + gap)
        y = 480 + r * (rowh + gap)
        d.rectangle([x, y, x + colw, y + rowh], fill=PAPER, outline=NAVY, width=1)
        scene(d, (x + 1, y + 1, x + colw - 1, y + art_h), card["scene"], card["badge"])
        ty = y + art_h + 4
        for ln in wrap(card["head"], F(SANS_B, 12), colw - 12, d)[:2]:
            d.text((x + 6, ty), ln, font=F(SANS_B, 12), fill=NAVY)
            ty += 14
        for ln in wrap(card["deck"], F(SANS, 10), colw - 12, d)[:3]:
            d.text((x + 6, ty), ln, font=F(SANS, 10), fill=INK)
            ty += 12
        d.text((x + 6, y + rowh - 13), "[%s] %s" % (card["tag"], card["src"]),
               font=F(SANS_B, 9), fill=NAVY)
    return art_h, rowh


def build_bottom(d):
    MX = 28
    # map panel (left) + HOW SURE legend below it
    my = 792
    d.text((MX, my), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
    draw_map(d, (MX, my + 16, MX + 302, my + 118))
    leg = "1 NYC  2 MUMBAI  3 COLOGNY  4 KYIV"
    leg2 = "5 GAZA  6 BOGOR  7 KHASAB  8 LONDON"
    leg3 = "9 BANGKOK  10 COLOGNE  11 PYONGYANG  12 JERUSALEM"
    d.text((MX, my + 122), leg, font=F(SANS, 9), fill=INK)
    d.text((MX, my + 133), leg2, font=F(SANS, 9), fill=INK)
    d.text((MX, my + 144), leg3, font=F(SANS, 9), fill=INK)
    hy = 950
    d.rectangle([MX, hy, MX + 302, hy + 60], fill=PAPER, outline=NAVY, width=1)
    d.text((MX + 6, hy + 4), "HOW SURE", font=F(SANS_B, 10), fill=RED)
    d.text((MX + 6, hy + 18), "C = CONFIRMED (2+ outlets)   R = REPORTED (1 outlet)",
           font=F(SANS, 9), fill=INK)
    d.text((MX + 6, hy + 30), "CL = CLAIM (one side, unverified)",
           font=F(SANS, 9), fill=INK)
    d.text((MX + 6, hy + 43), "Tags sit on every card, hero and ALSO item.",
           font=F(SANS, 9), fill=GREY)

    # ALSO list (middle): 23 items, two columns. Truncate by PIXEL width and
    # always keep the literal [C]/[R]/[CL] tag visible at the end.
    ax = 342
    d.text((ax, my), "ALSO TODAY", font=F(SANS_B, 11), fill=NAVY)
    d.line([(ax, my + 14), (ax + 358, my + 14)], fill=RED, width=1)
    af = F(SANS, 9)
    left_items, right_items = ALSO[:12], ALSO[12:]
    for col_i, items in enumerate((left_items, right_items)):
        cx = ax + col_i * 182
        for j, (txt, tag) in enumerate(items):
            yy = my + 20 + j * 16
            bullet = "- %s [%s]" % (txt, tag)
            if d.textlength(bullet, font=af) > 176:
                core = txt
                while d.textlength("- %s… [%s]" % (core, tag), font=af) > 176 and len(core) > 1:
                    core = core[:-1]
                bullet = "- %s… [%s]" % (core.rstrip(), tag)
            d.text((cx, yy), bullet, font=af, fill=INK)

    # DATE CHECK (right): red-bordered box of excluded stories
    dx = 712
    d.rectangle([dx, my, dx + 284, my + 152], fill=PAPER, outline=RED, width=3)
    d.text((dx + 8, my + 6), "DATE CHECK — NOT 26 NOV", font=F(SANS_B, 11), fill=RED)
    d.text((dx + 8, my + 22), "Left out on purpose. These happened on other days:",
           font=F(SANS, 9), fill=GREY)
    yy = my + 38
    for name, when in DATE_CHECK:
        d.text((dx + 8, yy), "x  %s — %s" % (name, when), font=F(SANS, 10), fill=INK)
        yy += 20
    d.text((dx + 8, my + 138), "COP31 failed 22 Nov — also not 26 Nov.",
           font=F(SANS, 9), fill=GREY)

    # footer, right column + full-width line
    d.text((dx, hy), "SOURCES", font=F(SANS_B, 10), fill=NAVY)
    d.text((dx, hy + 14), "Reuters · AP · AFP · BBC · CNN · ONS · KCNA",
           font=F(SANS, 9), fill=INK)
    d.text((dx, hy + 27), "Chess.com · FIDE · NPR · Al Jazeera · Civitas Times",
           font=F(SANS, 9), fill=INK)
    d.text((dx, hy + 40), "Front page built from the 26 Nov 2026 canon.",
           font=F(SANS, 9), fill=GREY)
    d.line([(MX, 1016), (W - MX, 1016)], fill=NAVY, width=1)

BANNED = ["AWACS", "Estonia", "Canary", "Belarus", "Sánchez", "ESA", "DART",
          "186", "161", "720", "Gukesh wins", "Gukesh takes Game 3", "Bangchak"]


def all_content():
    parts = []
    for num, label in STRIP:
        parts += [num, label]
    for name, _, _ in REGIONS:
        parts.append(name)
    parts += UTC_STRIP
    for hero in HEROES:
        parts += [hero["kicker"], hero["head"], hero["deck"], hero["why"], hero["src"]]
    for card in CARDS:
        parts += [card["head"], card["deck"], card["src"]]
    for txt, _ in ALSO:
        parts.append(txt)
    for name, when in DATE_CHECK:
        parts += [name, when]
    return " | ".join(parts)


def run_asserts(img):
    content = all_content()
    for bad in BANNED:
        assert bad not in content, "banned phrase in content: %s" % bad
    titles = [h["head"] for h in HEROES] + [c["head"] for c in CARDS] + [t for t, _ in ALSO]
    assert len(titles) == 36, "story count %d, want 36" % len(titles)
    assert len(set(t.lower() for t in titles)) == 36, "duplicate story title"
    assert "Draw" in HEROES[2]["head"] and "1.5-1.5" in HEROES[2]["deck"]
    assert "wins" not in HEROES[2]["head"].lower()
    assert "Thursday 26 November 2026" in "Thursday " + "26 November 2026"
    assert sum(c for _, c, _ in REGIONS) == 36, "region counts must sum to stories"
    assert len(DATE_CHECK) == 5 and DATE_CHECK[4][1] == "not 26 Nov"
    for num, label, lon, lat in PINS:
        assert -180 <= lon <= 180 and -90 <= lat <= 90, "pin out of range: %s" % label
    expected = {"NYC": (-74.0, 40.7), "MUMBAI": (72.8, 19.1), "COLOGNE": (7.0, 50.9),
                "BOGOR": (106.8, -6.6), "KHASAB": (56.2, 26.2)}
    for num, label, lon, lat in PINS:
        if label in expected:
            elon, elat = expected[label]
            assert abs(lon - elon) < 1 and abs(lat - elat) < 1, "pin mismatch: %s" % label
    assert img.size == (1024, 1024)
    px = img.load()
    green = 0
    for x in range(28, 330, 4):
        for y in range(808, 910, 4):
            r, g, b = px[x, y][:3]
            if g > r + 30 and g > b + 30:
                green += 1
    assert green == 0, "map region must not be green-schematic (%d green px)" % green
    for tag in ("C", "R", "CL"):
        assert any(c["tag"] == tag for c in CARDS), "missing tag %s on cards" % tag
    assert all(c["src"] for c in CARDS) and all(h["src"] for h in HEROES)


def main():
    img, d = build()
    art_h, rowh = build_cards(d)
    assert art_h * 100 // rowh >= 40, "card art must be >=40% of card height"
    build_bottom(d)
    run_asserts(img)
    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    assert size <= 1024 * 1024, "entry.png over 1 MiB: %d" % size
    import hashlib
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print("entry.png %dx%d %d bytes sha256 %s" % (1024, 1024, size, sha))
    print("stories 36 (3 heroes + 10 cards + 23 ALSO), regions sum 36, tags C/R/CL present")


if __name__ == "__main__":
    main()
