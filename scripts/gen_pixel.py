#!/usr/bin/env python3
"""Minimal 1-bit pixel profile README generator (black & white).

Usage:  python3 scripts/gen_pixel.py      # writes assets/*-dark.svg and assets/*-light.svg

All text is drawn with a built-in 5x7 bitmap font, so it looks identical everywhere.
Pure stdlib.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

MODES = {
    "dark": dict(bg="#000000", fg="#FFFFFF", mute="#7A7A7A"),
    "light": dict(bg="#FFFFFF", fg="#000000", mute="#8A8A8A"),
}

# ------------------------------------------------------------------ content --
NAME, HANDLE = "Luminis", "@PitoLis"
INTRO = ["Machine vision engineer.", "I teach cameras to see,", "track and follow things."]
STACK = "C · Python · Solidity · JS"
PROJECTS = [
    dict(slug="vision", name="vision-following", icon="camera", lang="C",
         desc=["Detection, tracking and", "autonomous motion control."]),
    dict(slug="longscan", name="longscan", icon="chart", lang="Python",
         desc=["Python scanner that surfaces", "long-side setups early."]),
    dict(slug="gang", name="gang-launchpad", icon="diamond", lang="Solidity",
         desc=["Agent-only launchpad on", "BNB Chain."]),
    dict(slug="desk", name="agenticwallet-desk", icon="terminal", lang="JavaScript",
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
    return len(text) * 6 * s - s


def ptext(text, x, y, s, color):
    d = []
    for i, ch in enumerate(text):
        g = FONT.get(ch, FONT["?"])
        cx = x + i * 6 * s
        dy = 2 if ch in DESC else 0
        for r, line in enumerate(g):
            c = 0
            while c < 5:
                if line[c] == "1":
                    st = c
                    while c < 5 and line[c] == "1":
                        c += 1
                    w = (c - st) * s
                    d.append(f"M{cx + st * s:g} {y + (r + dy) * s:g}h{w:g}v{s:g}h{-w:g}z")
                else:
                    c += 1
    return f'<path fill="{color}" d="{"".join(d)}"/>' if d else ""


def sprite(rows, x, y, p, color):
    d = []
    for r, line in enumerate(rows):
        c = 0
        while c < len(line):
            if line[c] == "X":
                st = c
                while c < len(line) and line[c] == "X":
                    c += 1
                w = (c - st) * p
                d.append(f"M{x + st * p:g} {y + r * p:g}h{w:g}v{p:g}h{-w:g}z")
            else:
                c += 1
    return f'<path fill="{color}" d="{"".join(d)}"/>'


def frame(x, y, w, h, m, p=4):
    """1-bit window: notched-corner border."""
    fg, bg = m["fg"], m["bg"]
    def notched(x, y, w, h, col):
        return (f'<rect x="{x + p}" y="{y}" width="{w - 2 * p}" height="{h}" fill="{col}"/>'
                f'<rect x="{x}" y="{y + p}" width="{w}" height="{h - 2 * p}" fill="{col}"/>')
    return notched(x, y, w, h, fg) + notched(x + p, y + p, w - 2 * p, h - 2 * p, bg)


def dots(x1, x2, y, color, step=8):
    return f'<g fill="{color}">' + "".join(f'<rect x="{x}" y="{y}" width="4" height="4"/>' for x in range(x1, x2, step)) + "</g>"


def svg(w, h, label, m, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{escape(label)}">\n'
            f'<rect width="{w}" height="{h}" fill="{m["bg"]}"/>\n{body}\n</svg>\n')


def blink(dur="1s"):
    return f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="{dur}" repeatCount="indefinite"/>'


def S(t):
    return t.strip("\n").split("\n")


ROVER = S("""
.........XX.........
.........XX.........
......XXXXXXXXX.....
.....XXXXXXXXXXX....
.....XX.XXXXXXXXXX..
.....XXXXXXX....XX..
.....XXXXXXX.XX.XX..
.....XXXXXXX....XX..
.....XXXXXXXXXXXXX..
......XXXXXXXXXXX...
........XXX.........
..XXXXXXXXXXXXXXXX..
.XXXXXXXXXXXXXXXXXX.
.XX..XXXXXXXXXX..XX.
.XXXXXXXXXXXXXXXXXX.
""")
WHEEL_A = S("""
..XXXX......XXXX....
.XX..XX....XX..XX...
.XX..XX....XX..XX...
..XXXX......XXXX....
""")
WHEEL_B = S("""
..XXXX......XXXX....
.X.XX.X....X.XX.X...
.X.XX.X....X.XX.X...
..XXXX......XXXX....
""")
BLOB = S("""
...XXXX...
.XXXXXXXX.
XXXXXXXXXX
XX.XXXX.XX
XX.XXXX.XX
XXXXXXXXXX
XXXXXXXXXX
.XX.XX.XX.
""")
ICONS = {
    "camera": S("""
............
...XXXX.....
..X....X....
XXXXXXXXXXXX
X..........X
X...XXXX...X
X..X....X..X
X..X.XX.X..X
X..X....X..X
X...XXXX...X
XXXXXXXXXXXX
"""),
    "chart": S("""
........XXX.
........X.X.
....XXX.X.X.
....X.X.X.X.
XXX.X.X.X.X.
X.X.X.X.X.X.
X.X.X.X.X.X.
X.X.X.X.X.X.
XXXXXXXXXXXX
"""),
    "diamond": S("""
.....XX.....
....XXXX....
...XX..XX...
..XX....XX..
.XX..XX..XX.
XX..XXXX..XX
XX..XXXX..XX
.XX..XX..XX.
..XX....XX..
...XX..XX...
....XXXX....
.....XX.....
"""),
    "terminal": S("""
XXXXXXXXXXXX
X..........X
X.X........X
X..X.......X
X.X........X
X....XXX...X
X..........X
XXXXXXXXXXXX
.....XX.....
...XXXXXX...
"""),
}


# --------------------------------------------------------------------- hero --
def hero(m):
    W, H = 1200, 360
    fg, mu = m["fg"], m["mute"]
    out = [frame(16, 16, W - 32, H - 32, m)]
    rnd = random.Random(3)

    # scene (left)
    gy = 276  # ground line
    stars = []
    for grp in range(2):
        pts = "".join(f'<rect x="{rnd.randrange(48, 540, 8)}" y="{rnd.randrange(48, 200, 8)}" width="4" height="4"/>' for _ in range(9))
        stars.append(f'<g fill="{fg if grp else mu}">{pts}<animate attributeName="opacity" values="1;0.15;1" dur="{2.2 + grp * 1.3}s" begin="-{grp}s" repeatCount="indefinite"/></g>')
    out += stars
    out.append(dots(44, 556, gy, fg, 8))
    out.append(dots(48, 556, gy + 12, mu, 16))

    keys = [(300, 0), (360, -60), (420, 0), (470, -48), (430, 0), (360, -56), (300, 0)]
    n = len(keys) - 1
    kt = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    ks = ";".join(["0.4 0 0.6 1"] * n)
    anim = f'keyTimes="{kt}" calcMode="spline" keySplines="{ks}" dur="8s" repeatCount="indefinite"'
    tvals = ";".join(f"{x} {gy - 36 + y}" for x, y in keys)
    rvals = ";".join(f"{x - 236} {gy - 80}" for x, _ in keys)

    # dotted field-of-view lines from the lens
    beam = []
    for (ex, ey) in [(250, -60), (250, 100)]:
        for k in range(1, 12):
            t = k / 12
            bx, by = 72 + (ex - 72) * t, 24 + (ey - 24) * t
            beam.append(f'<rect x="{int(bx) // 4 * 4}" y="{int(by) // 4 * 4}" width="4" height="4"/>')
    rover = (f'<g><animateTransform attributeName="transform" type="translate" values="{rvals}" {anim}/>'
             f'<g fill="{mu}">{"".join(beam)}</g>{sprite(ROVER, 0, 0, 4, fg)}'
             f'<g>{sprite(WHEEL_A, 0, 60, 4, fg)}<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="0.3s" repeatCount="indefinite"/></g>'
             f'<g opacity="0">{sprite(WHEEL_B, 0, 60, 4, fg)}<animate attributeName="opacity" values="0;1" calcMode="discrete" dur="0.3s" repeatCount="indefinite"/></g></g>')
    box = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>' for x, y, w, h in [
        (-12, -12, 16, 4), (-12, -12, 4, 16), (36, -12, 16, 4), (48, -12, 4, 16),
        (-12, 40, 16, 4), (-12, 28, 4, 16), (36, 40, 16, 4), (48, 28, 4, 16)])
    target = (f'<g><animateTransform attributeName="transform" type="translate" values="{tvals}" {anim} begin="-0.6s"/>'
              f'{sprite(BLOB, 0, 0, 4, fg)}<g fill="{fg}">{box}</g>'
              f'<g>{ptext("LOCK", -12, -30, 2, fg)}{blink("0.8s")}</g></g>')
    out.append(rover + target)

    # divider
    out.append(f'<g fill="{mu}">' + "".join(f'<rect x="584" y="{y}" width="4" height="4"/>' for y in range(52, H - 48, 12)) + "</g>")

    # text (right)
    tx = 624
    out.append(ptext(NAME, tx, 60, 10, fg))
    out.append(ptext(HANDLE, tx, 150, 3, mu))
    for i, line in enumerate(INTRO):
        out.append(ptext(line, tx, 196 + i * 32, 3, fg))
    last_w = tw(INTRO[-1], 3)
    out.append(f'<rect x="{tx + last_w + 10}" y="{196 + 2 * 32}" width="14" height="21" fill="{fg}">{blink("1s")}</rect>')
    out.append(ptext(STACK, tx, 300, 2, mu))
    return svg(W, H, f"{NAME} ({HANDLE}) — " + " ".join(INTRO), m, "".join(out))


def title(m):
    t = "PROJECTS"
    out = ptext(t, 16, 12, 4, m["fg"]) + dots(16 + tw(t, 4) + 16, 1184, 24, m["mute"])
    return svg(1200, 48, "Projects", m, out)


def card(m, p):
    W, H = 600, 176
    fg, mu = m["fg"], m["mute"]
    out = [frame(8, 8, W - 16, H - 16, m)]
    rows = ICONS[p["icon"]]
    out.append(sprite(rows, 36, 36 + (12 - len(rows)) * 3, 6, fg))
    tx = 140
    out.append(ptext(p["name"], tx, 36, 3, fg))
    for j, l in enumerate(p["desc"]):
        out.append(ptext(l, tx, 76 + j * 22, 2, mu))
    out.append(ptext(p["lang"], tx, 132, 2, fg))
    out.append(ptext("OPEN ▶", W - 36 - tw("OPEN ▶", 2), 132, 2, fg))
    return svg(W, H, f"{p['name']} — {' '.join(p['desc'])} ({p['lang']})", m, "".join(out))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for mode, m in MODES.items():
        (OUT / f"hero-{mode}.svg").write_text(hero(m))
        (OUT / f"projects-{mode}.svg").write_text(title(m))
        for p in PROJECTS:
            (OUT / f"card-{p['slug']}-{mode}.svg").write_text(card(m, p))
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)


if __name__ == "__main__":
    main()
