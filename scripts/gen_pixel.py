#!/usr/bin/env python3
"""Pixel-RPG profile README generator (PICO-8 palette).

Usage:  python3 scripts/gen_pixel.py            # writes assets/*.svg
        python3 scripts/gen_pixel.py --static   # same, without reveal animations (for previews)

Everything — including text — is drawn as pixels (a built-in 5x7 bitmap font), so the
look is identical on every OS. Pure stdlib.
"""
import argparse
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
STATIC = False

# ------------------------------------------------------------ PICO-8 palette --
BLK, NAVY, PLUM, DGRN = "#000000", "#1D2B53", "#7E2553", "#008751"
BRN, DGRY, LGRY, WHT = "#AB5236", "#5F574F", "#C2C3C7", "#FFF1E8"
RED, ORG, YEL, GRN = "#FF004D", "#FFA300", "#FFEC27", "#00E436"
BLU, LAV, PNK, PCH = "#29ADFF", "#83769C", "#FF77A8", "#FFCCAA"
PAL = {"k": BLK, "n": NAVY, "p": PLUM, "e": DGRN, "o": ORG, "d": DGRY, "g": LGRY, "w": WHT,
       "r": RED, "y": YEL, "G": GRN, "b": BLU, "l": LAV, "P": PNK, "c": PCH, "B": BRN}

# ------------------------------------------------------------- content ------
NAME, HANDLE = "Luminis", "@PitoLis"
CLASS, MOTTO = "Vision Engineer", "Ad astra per aspera"
STATS = [("VISION", 9, BLU), ("EMBED C", 8, GRN), ("QUANT", 7, YEL), ("WEB3", 7, PNK)]
MARQUEE = ("★ PLAYER 1: LUMINIS  ★ CLASS: MACHINE VISION ENGINEER  ★ SPECIAL MOVE: REAL-TIME TRACKING  "
           "★ SIDE QUESTS: PYTHON QUANT · WEB3 AGENTS  ★ NOW LOADING NEXT LEVEL...  ")
DIALOG = [
    [("I build ", WHT), ("vision systems", YEL), (" that run in the real", WHT)],
    [("world: detection, tracking & motion control", WHT)],
    [("on the edge, mostly in ", WHT), ("C", ORG), (". Off the clock I write", WHT)],
    [("Python", BLU), (" quant scanners & ", WHT), ("on-chain agents", PNK), (".", WHT)],
]
SKILLS = [
    ("VISION", "eye", ["Detect, track &", "follow targets", "in real time."], 5, BLU),
    ("EMBEDDED", "chip", ["C on the metal,", "motion control", "& robotics."], 4, GRN),
    ("MARKETS", "chart", ["Python scanners", "hunting long", "setups."], 4, YEL),
    ("WEB3", "chain", ["Solidity, BNB", "Chain & AI", "agents on-chain."], 3, PNK),
]
INVENTORY = [("C", "c"), ("Python", "python"), ("Solidity", "solidity"), ("JS", "js"),
             ("OpenCV", "opencv"), ("Shell", "shell"), ("Camera", "camera"), ("BNB", "bnb")]
EQUIP = [
    dict(slug="vision", name="vision-following", icon="camera", rarity="LEGENDARY", color=ORG, lang="C",
         desc=["Detection, tracking and", "autonomous motion control."]),
    dict(slug="longscan", name="longscan", icon="chart", rarity="RARE", color=BLU, lang="Python",
         desc=["Python scanner that surfaces", "long-side setups early."]),
    dict(slug="gang", name="gang-launchpad", icon="bnb", rarity="EPIC", color=PNK, lang="Solidity",
         desc=["Agent-only launchpad on BNB", "Chain; Agent ID gated curve."]),
    dict(slug="desk", name="agenticwallet-desk", icon="shell", rarity="UNCOMMON", color=GRN, lang="JavaScript",
         desc=["Local BSC trading desk and", "Four.meme sniper monitor."]),
]

# ---------------------------------------------------------------- 5x7 font --
_F = {
    "A": "01110 10001 10001 10001 11111 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110", "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 10001 11001 10101 10011 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 10001 01010 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
    "a": "00000 00000 01110 00001 01111 10001 01111", "b": "10000 10000 10110 11001 10001 10001 11110",
    "c": "00000 00000 01110 10000 10000 10001 01110", "d": "00001 00001 01101 10011 10001 10001 01111",
    "e": "00000 00000 01110 10001 11111 10000 01110", "f": "00110 01001 01000 11100 01000 01000 01000",
    "g": "01111 10001 10001 10001 01111 00001 01110", "h": "10000 10000 10110 11001 10001 10001 10001",
    "i": "00100 00000 01100 00100 00100 00100 01110", "j": "00010 00000 00110 00010 00010 10010 01100",
    "k": "10000 10000 10010 10100 11000 10100 10010", "l": "01100 00100 00100 00100 00100 00100 01110",
    "m": "00000 00000 11010 10101 10101 10001 10001", "n": "00000 00000 10110 11001 10001 10001 10001",
    "o": "00000 00000 01110 10001 10001 10001 01110", "p": "11110 10001 10001 10001 11110 10000 10000",
    "q": "01111 10001 10001 10001 01111 00001 00001", "r": "00000 00000 10110 11001 10000 10000 10000",
    "s": "00000 00000 01110 10000 01110 00001 11110", "t": "01000 01000 11100 01000 01000 01001 00110",
    "u": "00000 00000 10001 10001 10001 10011 01101", "v": "00000 00000 10001 10001 10001 01010 00100",
    "w": "00000 00000 10001 10001 10101 10101 01010", "x": "00000 00000 10001 01010 00100 01010 10001",
    "y": "10001 10001 10001 10011 01101 00001 01110", "z": "00000 00000 11111 00010 00100 01000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111", "3": "11111 00010 00100 00010 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00010 01100",
    " ": "00000 00000 00000 00000 00000 00000 00000", ".": "00000 00000 00000 00000 00000 01100 01100",
    ",": "00000 00000 00000 00000 01100 00100 01000", ":": "00000 01100 01100 00000 01100 01100 00000",
    ";": "00000 01100 01100 00000 01100 00100 01000", "-": "00000 00000 00000 11111 00000 00000 00000",
    "+": "00000 00100 00100 11111 00100 00100 00000", "/": "00000 00001 00010 00100 01000 10000 00000",
    "!": "00100 00100 00100 00100 00100 00000 00100", "?": "01110 10001 00001 00010 00100 00000 00100",
    "(": "00010 00100 01000 01000 01000 00100 00010", ")": "01000 00100 00010 00010 00010 00100 01000",
    "'": "01100 00100 01000 00000 00000 00000 00000", "&": "01100 10010 10100 01000 10101 10010 01101",
    "#": "01010 01010 11111 01010 11111 01010 01010", "@": "01110 10001 00001 01101 10101 10101 01110",
    "_": "00000 00000 00000 00000 00000 00000 11111", "=": "00000 00000 11111 00000 11111 00000 00000",
    ">": "01000 00100 00010 00001 00010 00100 01000", "<": "00010 00100 01000 10000 01000 00100 00010",
    "[": "01110 01000 01000 01000 01000 01000 01110", "]": "01110 00010 00010 00010 00010 00010 01110",
    "*": "00000 00100 10101 01110 10101 00100 00000", "%": "11000 11001 00010 00100 01000 10011 00011",
    "|": "00100 00100 00100 00100 00100 00100 00100", "·": "00000 00000 00000 01100 01100 00000 00000",
    "▶": "01000 01100 01110 01111 01110 01100 01000", "▼": "00000 11111 11111 01110 00100 00000 00000",
    "★": "00100 01110 11111 01110 01010 10001 00000", "♥": "00000 01010 11111 11111 01110 00100 00000",
}
FONT = {k: v.split() for k, v in _F.items()}
DESC = set("gpqy")  # drawn 2 rows lower so their tails hang below the baseline


def tw(text, s):
    """Pixel width of text at scale s."""
    return len(text) * 6 * s - s


def ptext(text, x, y, s, color, rows=None, extra=""):
    """Render text as a single <path> (or several, when `rows` gives per-row colours)."""
    paths = {}
    for i, ch in enumerate(text):
        g = FONT.get(ch, FONT["?"])
        cx = x + i * 6 * s
        dy = 2 if ch in DESC else 0
        for r, line in enumerate(g):
            col = rows[r] if rows else color
            c = 0
            while c < 5:
                if line[c] == "1":
                    st = c
                    while c < 5 and line[c] == "1":
                        c += 1
                    w = (c - st) * s
                    paths.setdefault(col, []).append(f"M{cx + st * s:g} {y + (r + dy) * s:g}h{w:g}v{s:g}h{-w:g}z")
                else:
                    c += 1
    return "".join(f'<path fill="{c}" d="{"".join(d)}"{extra}/>' for c, d in paths.items())


def psegs(segs, x, y, s):
    out, cx = [], x
    for txt, col in segs:
        out.append(ptext(txt, cx, y, s, col))
        cx += len(txt) * 6 * s
    return "".join(out)


def sprite(rows, x, y, p, extra=""):
    paths = {}
    for r, line in enumerate(rows):
        c = 0
        while c < len(line):
            ch = line[c]
            if ch in PAL:
                st = c
                while c < len(line) and line[c] == ch:
                    c += 1
                w = (c - st) * p
                paths.setdefault(PAL[ch], []).append(f"M{x + st * p:g} {y + r * p:g}h{w:g}v{p:g}h{-w:g}z")
            else:
                c += 1
    return "".join(f'<path fill="{c}" d="{"".join(d)}"{extra}/>' for c, d in paths.items())


def window(x, y, w, h, fill=NAVY, border=WHT, p=4, outer=BLK):
    """JRPG-style window: notched corners, black outline, coloured border, flat fill."""
    def notched(x, y, w, h, col):
        return (f'<rect x="{x + p}" y="{y}" width="{w - 2 * p}" height="{h}" fill="{col}"/>'
                f'<rect x="{x}" y="{y + p}" width="{w}" height="{h - 2 * p}" fill="{col}"/>')
    return notched(x, y, w, h, outer) + notched(x + p, y + p, w - 2 * p, h - 2 * p, border) + \
        notched(x + 2 * p, y + 2 * p, w - 4 * p, h - 4 * p, fill)


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{escape(label)}">\n'
            f'<rect width="{w}" height="{h}" fill="{BLK}"/>\n{body}\n</svg>\n')


def blink(dur="1s", on=0.5):
    return (f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{on};{on};1" dur="{dur}" '
            f'repeatCount="indefinite"/>')


def reveal(delay):
    """Pop in after `delay` seconds. The element is visible by default, so viewers without
    SMIL support (and static renderers) still show the final state."""
    if STATIC:
        return ""
    total = delay + 0.01
    return (f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{delay / total:.4f};1" '
            f'dur="{total:.2f}s" fill="freeze"/>')


def hidden_until_reveal():
    return ""


# ----------------------------------------------------------------- sprites --
def S(txt):
    return [r for r in txt.strip("\n").split("\n")]


ROVER_TOP = S("""
..........kk........
.........krk........
......kkkkkkkkk.....
.....kwgggggggk.....
.....kgggggkkkkk....
.....kgggggkbbbbk...
.....kgggggkbwbbk...
.....kgggggkbbbbk...
.....kdddddkkkkk....
......kkkkkkkkk.....
........kddk........
..kkkkkkkddkkkkkkk..
.kooooooooooooooook.
.kowwooooooooooyook.
.kkkkkkkkkkkkkkkkkk.
""")
WHEELS_A = S("""
..kkkk......kkkk....
.kdggdk....kdggdk...
.kgddgk....kgddgk...
..kkkk......kkkk....
""")
WHEELS_B = S("""
..kkkk......kkkk....
.kgddgk....kgddgk...
.kdggdk....kdggdk...
..kkkk......kkkk....
""")
SLIME_A = S("""
...kkkk...
.kkPPPwkk.
kPPPPPPPwk
kPPkPPkPPk
kPPkPPkPPk
kPPPPPPPPk
kPPPPPPPPk
.kk.kk.kk.
""")
MOON = S("""
...wwww...
.wwwwwwww.
.wwggwwww.
wwwggwwwww
wwwwwwwgww
wwwwwwwggw
wwgwwwwwww
.wwwwwwww.
.wwwwwgww.
...wwww...
""")
ICONS = {
    "eye": S("""
....kkkk....
..kkwwwwkk..
.kwwwbbwwwk.
kwwwbbbbwwwk
kwwbbkkbbwwk
kwwbbkkbbwwk
kwwwbbbbwwwk
.kwwwbbwwwk.
..kkwwwwkk..
....kkkk....
"""),
    "chip": S("""
..k.k.k.k...
.kkkkkkkkk..
kkdddddddkk.
.kdgggggdk..
kkdgyyygdkk.
.kdgyyygdk..
kkdgggggdkk.
.kdddddddk..
kkkkkkkkkkk.
..k.k.k.k...
"""),
    "chart": S("""
........kkk.
........kGk.
....kkk.kGk.
....kGk.kGk.
kkk.kGk.kGk.
kGk.kGk.kGk.
kGk.kGk.kGk.
kGk.kGk.kGk.
kkkkkkkkkkkk
"""),
    "chain": S("""
..kkkk......
.kyyyyk.....
kyk..kyk....
kyk.kkyykk..
kyk.kyykyyk.
.kyyyk..kyk.
..kkyk..kyk.
....kyyyyk..
.....kkkk...
"""),
    "c": S("""
....kkkk....
..kkbbbbkk..
.kbbbbbbbbk.
kbbbwwwwbbbk
kbbwwbbbbbbk
kbbwwbbbbbbk
kbbwwbbbbbbk
kbbbwwwwbbbk
.kbbbbbbbbk.
..kkbbbbkk..
....kkkk....
"""),
    "python": S("""
..kkkkk.....
.kbwbbbk....
.kbbbbbk....
kkkkkbbkkkk.
kbbbbbbkyyyk
kbbbbbkyyyyk
kbbbbkyyyyyk
.kkkkyykkkkk
....kyyyyyk.
....kyyywyk.
....kkkkkk..
"""),
    "solidity": S("""
.....kk.....
....klgk....
...kllggk...
..klllgggk..
.kllllggggk.
kkkkkkkkkkkk
.kddddllllk.
..kdddlllk..
...kddllk...
....kdlk....
.....kk.....
"""),
    "js": S("""
kkkkkkkkkkkk
kyyyyyyyyyyk
kyyyyyyyyyyk
kyyyyyyyyyyk
kyyyyyyyyyyk
kyyyykykkkyk
kyyyykykyyyk
kyyyykykkkyk
kyykykyyykyk
kyyykyykkkyk
kyyyyyyyyyyk
kkkkkkkkkkkk
"""),
    "opencv": S("""
....kkkk....
...krrrrk...
...krkkrk...
...krrrrk...
....kkkk....
.kkkk..kkkk.
kGGGGkkbbbbk
kGkkGkkbkkbk
kGGGGkkbbbbk
.kkkk..kkkk.
"""),
    "shell": S("""
kkkkkkkkkkkk
kddddddddddk
kdkkkkkkkkdk
kdkGkkkkkkdk
kdkkGkkkkkdk
kdkGkkkkkkdk
kdkkkkGGkkdk
kdkkkkkkkkdk
kddddddddddk
kkkkkkkkkkkk
....kddk....
..kkkkkkkk..
"""),
    "camera": S("""
............
...kkkk.....
..kddddk....
kkkkkkkkkkkk
kgggggggggrk
kgggkkkkgggk
kggkbbbbkggk
kggkbwbbkggk
kggkbbbbkggk
kgggkkkkgggk
kkkkkkkkkkkk
"""),
    "bnb": S("""
.....kk.....
....kyyk....
...kykkyk...
..kyk..kyk..
.kyk.kk.kyk.
kyk.kyyk.kyk
kyk.kyyk.kyk
.kyk.kk.kyk.
..kyk..kyk..
...kykkyk...
....kyyk....
.....kk.....
"""),
}


def icon(name, x, y, p, extra=""):
    rows = ICONS[name]
    oy = (12 - len(rows)) * p / 2
    return sprite(rows, x, y + oy, p, extra)


# ------------------------------------------------------------------- hero ---
def hero():
    W, H = 1200, 480
    rnd = random.Random(7)
    out = [f'<rect width="{W}" height="{H}" fill="{BLK}"/>']
    # background stars around the windows
    for grp in range(3):
        pts = "".join(f'<rect x="{rnd.randrange(0, W, 4)}" y="{rnd.randrange(0, H, 4)}" width="4" height="4"/>' for _ in range(26))
        out.append(f'<g fill="{[DGRY, LAV, NAVY][grp]}">{pts}<animate attributeName="opacity" values="0.3;1;0.3" dur="{2.4 + grp}s" begin="-{grp}s" repeatCount="indefinite"/></g>')

    # ---- scene window
    sx, sy, sw, sh = 24, 24, 560, 372
    out.append(window(sx, sy, sw, sh))
    ix, iy, iw, ih = sx + 12, sy + 12, sw - 24, sh - 24
    out.append(f'<clipPath id="scene"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}"/></clipPath><g clip-path="url(#scene)">')
    # sky: navy fading into a plum horizon with dithered bands
    out.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{NAVY}"/>')
    out.append(f'<rect x="{ix}" y="{iy + 196}" width="{iw}" height="8" fill="{PLUM}"/>')
    out.append(f'<rect x="{ix}" y="{iy + 212}" width="{iw}" height="12" fill="{PLUM}"/>')
    out.append(f'<rect x="{ix}" y="{iy + 228}" width="{iw}" height="100" fill="{PLUM}"/>')
    # sky stars
    for grp in range(3):
        pts = "".join(f'<rect x="{rnd.randrange(ix, ix + iw, 4)}" y="{rnd.randrange(iy, iy + 180, 4)}" width="4" height="4"/>' for _ in range(14))
        out.append(f'<g fill="{[WHT, LGRY, PCH][grp]}">{pts}<animate attributeName="opacity" values="1;0.2;1" dur="{1.8 + grp * 0.9}s" begin="-{grp * 0.6}s" repeatCount="indefinite"/></g>')
    out.append(sprite(MOON, ix + 440, iy + 28, 4))
    # shooting star
    out.append(f'<g><rect width="24" height="4" fill="{WHT}"/><rect x="-16" width="16" height="4" fill="{LAV}"/>'
               f'<animateTransform attributeName="transform" type="translate" values="{ix + 40} {iy + 30};{ix + 340} {iy + 130}" dur="5s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.06;0.16;1" dur="5s" repeatCount="indefinite"/></g>')
    # city skyline
    gy = iy + 292  # ground top
    x, sky = ix, []
    while x < ix + iw:
        bw = rnd.choice([28, 36, 44, 52])
        bh = rnd.choice([40, 56, 72, 88, 104])
        sky.append(f'<rect x="{x}" y="{gy - bh}" width="{bw}" height="{bh}"/>')
        for wy in range(gy - bh + 8, gy - 8, 12):
            for wx in range(x + 8, x + bw - 8, 12):
                if rnd.random() < 0.35:
                    col = rnd.choice([YEL, ORG, PCH])
                    dur = rnd.choice([3, 4, 5, 7])
                    sky.append(f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{col}">'
                               f'<animate attributeName="opacity" values="1;1;0.2;1" keyTimes="0;0.7;0.8;1" dur="{dur}s" begin="-{rnd.random() * dur:.1f}s" repeatCount="indefinite"/></rect>')
        x += bw + 4
    out.append(f'<g fill="{BLK}">{"".join(sky)}</g>')
    # ground
    out.append(f'<rect x="{ix}" y="{gy}" width="{iw}" height="8" fill="{GRN}"/>'
               f'<rect x="{ix}" y="{gy + 8}" width="{iw}" height="8" fill="{DGRN}"/>'
               f'<rect x="{ix}" y="{gy + 16}" width="{iw}" height="{ih}" fill="{BRN}"/>')
    specks = "".join(f'<rect x="{rnd.randrange(ix, ix + iw, 4)}" y="{rnd.randrange(gy + 20, iy + ih, 4)}" width="4" height="4"/>' for _ in range(40))
    out.append(f'<g fill="{DGRY}">{specks}</g>')

    # target + tracker share an animation; rover lags behind
    keys = [(300, 0), (360, -64), (420, 0), (468, -52), (430, 0), (360, -60), (300, 0)]
    n = len(keys) - 1
    kt = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    ks = ";".join(["0.4 0 0.6 1"] * n)
    ty0 = gy - 32
    tvals = ";".join(f"{ix + x} {ty0 + y}" for x, y in keys)
    rvals = ";".join(f"{ix + x - 230} {gy - 76}" for x, _ in keys)
    anim = f'keyTimes="{kt}" calcMode="spline" keySplines="{ks}" dur="8s" repeatCount="indefinite"'

    # rover (with FOV beam, wheels and dust)
    beam = (f'<polygon points="68,26 250,-64 250,104" fill="{YEL}" opacity="0.16">'
            f'<animate attributeName="opacity" values="0.10;0.22;0.10" dur="0.8s" repeatCount="indefinite"/></polygon>')
    dust = "".join(
        f'<rect x="{-4 - i * 8}" y="{66 - i * 4}" width="4" height="4" fill="{LGRY}">'
        f'<animate attributeName="opacity" values="0.9;0" dur="0.6s" begin="-{i * 0.2:.1f}s" repeatCount="indefinite"/></rect>'
        for i in range(3))
    rover = (f'<g><animateTransform attributeName="transform" type="translate" values="{rvals}" {anim}/>'
             f'{beam}{sprite(ROVER_TOP, 0, 0, 4)}'
             f'<g>{sprite(WHEELS_A, 0, 60, 4)}<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="0.3s" repeatCount="indefinite"/></g>'
             f'<g opacity="0">{sprite(WHEELS_B, 0, 60, 4)}<animate attributeName="opacity" values="0;1" calcMode="discrete" dur="0.3s" repeatCount="indefinite"/></g>'
             f'{dust}</g>')
    lock_lbl = "LOCK 98%"
    lw = tw(lock_lbl, 2) + 8
    target = (f'<g><animateTransform attributeName="transform" type="translate" values="{tvals}" {anim} begin="-0.6s"/>'
              f'{sprite(SLIME_A, 0, 0, 4)}'
              f'<g fill="{GRN}"><rect x="-12" y="-12" width="16" height="4"/><rect x="-12" y="-12" width="4" height="16"/>'
              f'<rect x="36" y="-12" width="16" height="4"/><rect x="48" y="-12" width="4" height="16"/>'
              f'<rect x="-12" y="40" width="16" height="4"/><rect x="-12" y="28" width="4" height="16"/>'
              f'<rect x="36" y="40" width="16" height="4"/><rect x="48" y="28" width="4" height="16"/></g>'
              f'<g><rect x="-12" y="-32" width="{lw}" height="18" fill="{GRN}"/>{ptext(lock_lbl, -8, -30, 2, BLK)}{blink("0.8s", 0.7)}</g>'
              f'</g>')
    out.append(rover + target)
    # sparkles
    for (spx, spy, d) in [(ix + 120, iy + 70, 0), (ix + 300, iy + 40, 0.7), (ix + 220, iy + 150, 1.4), (ix + 400, iy + 120, 2.1)]:
        out.append(f'<g fill="{YEL}" opacity="0"><rect x="{spx}" y="{spy - 4}" width="4" height="12"/><rect x="{spx - 4}" y="{spy}" width="12" height="4"/>'
                   f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.1;0.2;1" dur="2.8s" begin="{d}s" repeatCount="indefinite"/></g>')
    # HUD
    out.append(f'<rect x="{ix + 8}" y="{iy + 8}" width="8" height="8" fill="{RED}">{blink("1.2s")}</rect>')
    out.append(ptext("REC  CAM0", ix + 24, iy + 8, 2, WHT))
    out.append(ptext("STAGE 1-1", ix + iw - 8 - tw("STAGE 1-1", 2), iy + 8, 2, WHT))
    out.append("</g>")

    # ---- character sheet window
    cx, cy, cw, ch = 604, 24, 572, 372
    out.append(window(cx, cy, cw, ch))
    lx = cx + 32
    title_rows = [YEL, YEL, YEL, ORG, ORG, RED, RED]
    out.append(ptext(NAME, lx + 4, cy + 32, 8, BLK))
    out.append(ptext(NAME, lx, cy + 28, 8, YEL, rows=title_rows))
    out.append(ptext(HANDLE, lx, cy + 100, 3, LAV))
    hearts = "".join(ptext("♥", cx + cw - 36 - (5 - i) * 24, cy + 100, 3, RED if i < 4 else DGRY) for i in range(5))
    out.append(hearts)
    out.append(f'<g fill="{LAV}">' + "".join(f'<rect x="{x}" y="{cy + 136}" width="4" height="4"/>' for x in range(lx, cx + cw - 32, 8)) + "</g>")
    out.append(ptext("CLASS", lx, cy + 156, 3, ORG) + ptext(CLASS, lx + 108, cy + 156, 3, WHT))
    out.append(ptext("MOTTO", lx, cy + 188, 3, ORG) + ptext(MOTTO, lx + 108, cy + 188, 3, WHT))
    out.append(ptext("STATS", lx, cy + 228, 2, LAV))
    for r, (lbl, val, col) in enumerate(STATS):
        yy = cy + 250 + r * 26
        out.append(ptext(lbl, lx, yy + 1, 2, WHT))
        segs = []
        for sgi in range(10):
            filled = sgi < val
            fill = col if filled else NAVY
            stroke = "" if filled else f' stroke="{DGRY}" stroke-width="2"'
            ext = hidden_until_reveal() if filled else ""
            rv = reveal(0.4 + r * 0.25 + sgi * 0.06) if filled else ""
            segs.append(f'<rect x="{lx + 108 + sgi * 30}" y="{yy}" width="26" height="16" fill="{fill}"{stroke}{ext}>{rv}</rect>')
        out.append("".join(segs))
        lv = f"LV{val}"
        out.append(ptext(lv, lx + 108 + 300 + 12, yy + 1, 2, col))
    out.append(f'<g>{ptext("▶ P1", cx + cw - 32 - tw("▶ P1", 2), cy + 32, 2, GRN)}{blink("1s")}</g>')

    # ---- marquee
    mx, my, mw, mh = 24, 412, 1152, 56
    out.append(window(mx, my, mw, mh, fill=BLK, border=DGRY))
    mt = MARQUEE * 2
    unit = tw(MARQUEE, 3) + 18
    out.append(f'<clipPath id="mq"><rect x="{mx + 12}" y="{my}" width="{mw - 24}" height="{mh}"/></clipPath>'
               f'<g clip-path="url(#mq)"><g><animateTransform attributeName="transform" type="translate" values="0 0;{-unit} 0" '
               f'dur="{unit / 70:.1f}s" repeatCount="indefinite"/>{ptext(mt, mx + 16, my + 18, 3, YEL)}</g></g>')
    return svg(W, H, f"Pixel RPG banner: {NAME} ({HANDLE}), class {CLASS}. A camera rover tracks a target in a pixel city.",
               "".join(out))


# ----------------------------------------------------------------- dialog ---
def dialog():
    W, H = 1200, 200
    out = [window(24, 8, 1152, 184)]
    # portrait
    out.append(window(48, 32, 120, 120, fill=BLK, border=LAV))
    out.append(sprite(ROVER_TOP[:10], 48 + 8, 32 + 30, 5))
    out.append(ptext(NAME.upper(), 108 - tw(NAME.upper(), 2) // 2, 160, 2, YEL))
    tx = 196
    t0 = 0.3
    for i, segs in enumerate(DIALOG):
        y = 40 + i * 32
        txt = "".join(s for s, _ in segs)
        w = tw(txt, 3)
        dur = len(txt) * 0.03
        if STATIC:
            out.append(psegs(segs, tx, y, 3))
        else:
            total = t0 + dur
            out.append(f'<clipPath id="ln{i}"><rect x="{tx}" y="{y - 2}" width="{w + 4}" height="30">'
                       f'<animate attributeName="width" values="0;0;{w + 4}" keyTimes="0;{t0 / total:.4f};1" dur="{total:.2f}s" fill="freeze"/></rect></clipPath>'
                       f'<g clip-path="url(#ln{i})">{psegs(segs, tx, y, 3)}</g>')
        t0 += dur + 0.15
    out.append(f'<g>{ptext("▼", 1176 - 48, 160, 3, WHT)}{blink("0.9s")}</g>')
    alt = " ".join("".join(s for s, _ in segs) for segs in DIALOG)
    return svg(W, H, f"{NAME}: {alt}", "".join(out))


# ----------------------------------------------------------------- skills ---
def title_bar(text, sub=None, W=1200):
    out = ptext(text, 28, 12, 4, BLK) + ptext(text, 24, 8, 4, YEL)
    x2 = 24 + tw(text, 4) + 16
    out += f'<g fill="{DGRY}">' + "".join(f'<rect x="{x}" y="20" width="4" height="4"/>' for x in range(x2, W - 24 - (tw(sub, 2) + 16 if sub else 0), 8)) + "</g>"
    if sub:
        out += ptext(sub, W - 24 - tw(sub, 2), 16, 2, LAV)
    return out


def skills():
    W, H = 1200, 296
    out = [title_bar("SKILLS", "4 UNLOCKED")]
    cw, gap = 276, 16
    for i, (name, ic, lines, lv, col) in enumerate(SKILLS):
        x, y = 24 + i * (cw + gap), 52
        out.append(window(x, y, cw, 232))
        out.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" calcMode="discrete" dur="1.2s" begin="-{i * 0.3:.1f}s" repeatCount="indefinite"/>'
                   f'{icon(ic, x + 24, y + 24, 4)}</g>')
        out.append(ptext(f"SKILL {i + 1}", x + cw - 24 - tw(f"SKILL {i + 1}", 2), y + 28, 2, LAV))
        out.append(ptext(name, x + 24, y + 88, 3, col))
        for j, l in enumerate(lines):
            out.append(ptext(l, x + 24, y + 124 + j * 20, 2, WHT))
        out.append(ptext("LV", x + 24, y + 194, 2, LAV))
        for k in range(5):
            filled = k < lv
            stroke = "" if filled else f' stroke="{DGRY}" stroke-width="2"'
            out.append(f'<rect x="{x + 56 + k * 18}" y="{y + 194}" width="14" height="14" fill="{col if filled else NAVY}"{stroke}/>')
    return svg(W, H, "Skills: " + ", ".join(f"{n} — {' '.join(l)}" for n, _, l, _, _ in SKILLS), "".join(out))


# -------------------------------------------------------------- inventory ---
def inventory():
    W, H = 1200, 244
    out = [title_bar("INVENTORY", "8/8 ITEMS")]
    sw, gap = 128, 16
    x0 = (W - (8 * sw + 7 * gap)) // 2
    y = 56
    for i, (label, ic) in enumerate(INVENTORY):
        x = x0 + i * (sw + gap)
        out.append(window(x, y, sw, sw, fill=BLK, border=DGRY))
        out.append(icon(ic, x + 16, y + 16, 8))
        out.append(ptext(label, x + sw // 2 - tw(label, 2) // 2, y + sw + 14, 2, LGRY))
    # moving selection cursor
    vals = ";".join(f"{x0 + i * (sw + gap)} {y}" for i in range(8))
    c = YEL
    cur = (f'<g fill="{c}"><rect x="-8" y="-8" width="24" height="6"/><rect x="-8" y="-8" width="6" height="24"/>'
           f'<rect x="{sw - 16}" y="-8" width="24" height="6"/><rect x="{sw + 2}" y="-8" width="6" height="24"/>'
           f'<rect x="-8" y="{sw + 2}" width="24" height="6"/><rect x="-8" y="{sw - 16}" width="6" height="24"/>'
           f'<rect x="{sw - 16}" y="{sw + 2}" width="24" height="6"/><rect x="{sw + 2}" y="{sw - 16}" width="6" height="24"/></g>')
    out.append(f'<g><animateTransform attributeName="transform" type="translate" values="{vals}" calcMode="discrete" dur="8s" repeatCount="indefinite"/>{cur}</g>')
    return svg(W, H, "Inventory: " + ", ".join(l for l, _ in INVENTORY), "".join(out))


def equip_title():
    return svg(1200, 40, "Equipment", title_bar("EQUIPMENT", "SELECT A REPO"))


def equip_card(e, idx):
    W, H = 600, 236
    col = e["color"]
    out = [window(12, 8, 576, 220, border=col)]
    out.append(window(36, 36, 112, 112, fill=BLK, border=DGRY))
    out.append(icon(e["icon"], 44, 44, 8))
    out.append(ptext(f"★ {e['rarity']}", 172, 40, 2, col))
    out.append(ptext(f"#{idx}", 564 - tw(f"#{idx}", 2), 40, 2, LAV))
    out.append(ptext(e["name"], 172, 66, 3, WHT))
    for j, l in enumerate(e["desc"]):
        out.append(ptext(l, 172, 106 + j * 22, 2, LGRY))
    out.append(ptext("TYPE", 172, 180, 2, LAV) + ptext(e["lang"], 172 + 60, 180, 2, WHT))
    op = "▶ OPEN"
    out.append(f'<g>{ptext(op, 564 - tw(op, 2), 180, 2, YEL)}{blink("1s", 0.6)}</g>')
    out.append(ptext("ITEM", 36 + 56 - tw("ITEM", 2) // 2, 160, 2, DGRY))
    if e["rarity"] in ("LEGENDARY", "EPIC"):
        for k, (sx, sy) in enumerate([(30, 24), (562, 200), (150, 30)]):
            out.append(f'<g fill="{col}" opacity="0"><rect x="{sx}" y="{sy - 4}" width="4" height="12"/><rect x="{sx - 4}" y="{sy}" width="12" height="4"/>'
                       f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.1;0.2;1" dur="2.4s" begin="{k * 0.8}s" repeatCount="indefinite"/></g>')
    return svg(W, H, f"{e['rarity']} item: {e['name']} — {' '.join(e['desc'])} ({e['lang']})", "".join(out))


def footer():
    W, H = 1200, 96
    t1, t2, t3 = "THANKS FOR PLAYING!", "PRESS START", MOTTO
    out = [ptext(t1, W // 2 - tw(t1, 3) // 2, 8, 3, WHT),
           f'<g>{ptext(t2, W // 2 - tw(t2, 2) // 2, 44, 2, YEL)}{blink("1.2s")}</g>',
           ptext(t3, W // 2 - tw(t3, 2) // 2, 72, 2, LAV)]
    return svg(W, H, f"Thanks for playing! {MOTTO}", "".join(out))


def main():
    global STATIC
    ap = argparse.ArgumentParser()
    ap.add_argument("--static", action="store_true")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    STATIC = a.static
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    files = {"hero.svg": hero(), "dialog.svg": dialog(), "skills.svg": skills(), "inventory.svg": inventory(),
             "equipment.svg": equip_title(), "footer.svg": footer()}
    for i, e in enumerate(EQUIP, 1):
        files[f"equip-{e['slug']}.svg"] = equip_card(e, i)
    for name, data in files.items():
        (out / name).write_text(data)
    print("wrote", len(files), "files to", out)


if __name__ == "__main__":
    main()
