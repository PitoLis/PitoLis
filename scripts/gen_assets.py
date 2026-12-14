#!/usr/bin/env python3
"""Generate the profile README SVG assets.

Usage:
  python3 scripts/gen_assets.py                 # build the active style into assets/
  python3 scripts/gen_assets.py --style aurora  # build a specific style into assets/
  python3 scripts/gen_assets.py --all DIR       # build every style into DIR/<style>/ (previews)

Pure stdlib, no dependencies. Every asset is produced in a dark and a light variant.
"""
import argparse
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ACTIVE_STYLE = "swiss"

# ------------------------------------------------------------------ content --
NAME = "Luminis"
TAGLINE = ["Machine vision engineer — I teach cameras to", "see, track and follow things in real time."]
CHIPS = ["Computer Vision", "Embedded C", "Quant · Python", "Web3 · BNB Chain"]
FOCUS = [
    ("Machine Vision", ["Object detection & tracking,", "real-time edge deployment."]),
    ("Embedded & Robotics", ["C on the metal — target", "tracking & motion control."]),
    ("Markets", ["Python quant scanners that", "hunt long-side setups."]),
    ("Web3", ["Solidity, BNB Chain & AI", "agents on-chain."]),
]
PROJECTS = [
    dict(slug="vision", name="vision-based-active-following-system", short="vision-following-system",
         desc=["Camera-driven active following: detection,", "tracking and autonomous motion control."],
         lang="C", color="#8a8f98", tag="featured"),
    dict(slug="longscan", name="longscan", short="longscan",
         desc=["Python market scanner that surfaces", "long-side setups before they move."],
         lang="Python", color="#3572A5", tag="quant"),
    dict(slug="gang", name="gang-launchpad", short="gang-launchpad",
         desc=["Agent-only launchpad on BNB Chain —", "bonding curve gated by Agent ID."],
         lang="Solidity", color="#AA6746", tag="web3"),
    dict(slug="desk", name="agenticwallet-desk", short="agenticwallet-desk",
         desc=["Local BSC trading desk + Four.meme sniper", "monitor; keys never touch the panel."],
         lang="JavaScript", color="#e3c94a", tag="web3"),
]

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
STYLE_TAG = f"<style>.sans{{font-family:{SANS};}}.mono{{font-family:{MONO};}}</style>"

# ------------------------------------------------------------------- styles --
# Each style: palettes for dark/light + layout flags shared by focus/cards.
STYLES = {
    "tracker": dict(
        label="Tracker · Cyan",
        dark=dict(bg="#0a0e14", card="#0c1118", panel="#0d131b", line="#1d2834", grid="#17212c",
                  text="#e6edf3", muted="#8b98a8", faint="#4f5b6a",
                  a1="#22d3ee", a2="#67e8f9", a3="#0e7490", chip="#0f1a24", glow="0.14"),
        light=dict(bg="#f7fafc", card="#f7fafc", panel="#eff5f9", line="#d9e3eb", grid="#e1eaf1",
                   text="#0f172a", muted="#5b6b7d", faint="#9aa8b6",
                   a1="#0891b2", a2="#06b6d4", a3="#155e75", chip="#e6f3f7", glow="0.10"),
        radius=16, title_font="sans", body_font="sans", num="{n:02d}", accent="glow", dash=None,
        tag_upper=True, link="view repo →", repo_prefix="",
        snake=("#22d3ee", "#161b22,#0b3a44,#0e5f6e,#1597ad,#22d3ee", "#0891b2", "#ebedf0,#c9eef5,#7fd6e6,#22a9c4,#0e7490"),
    ),
    "terminal": dict(
        label="Terminal · Mono Green",
        dark=dict(bg="#0b0b0b", card="#0e0e0e", panel="#0e0e0e", line="#262626", grid="#1a1a1a",
                  text="#e7e7e7", muted="#8a8a8a", faint="#555555",
                  a1="#4ade80", a2="#86efac", a3="#15803d", chip="#111111", glow="0"),
        light=dict(bg="#fafafa", card="#ffffff", panel="#ffffff", line="#e2e2e2", grid="#efefef",
                   text="#111111", muted="#666666", faint="#a3a3a3",
                   a1="#16a34a", a2="#22c55e", a3="#166534", chip="#f4f4f4", glow="0"),
        radius=8, title_font="mono", body_font="mono", num="[{n}]", accent="none", dash=None,
        tag_upper=False, link="$ open →", repo_prefix="~/",
        snake=("#4ade80", "#161b22,#0f3d22,#166534,#22a04c,#4ade80", "#16a34a", "#ebedf0,#c7f0d5,#86dca3,#38b866,#166534"),
    ),
    "aurora": dict(
        label="Aurora · Violet Gradient",
        dark=dict(bg="#0b0a12", card="#0f0e18", panel="#0f0e18", line="#24203a", grid="#1a1729",
                  text="#f4f3ff", muted="#9d99b8", faint="#5d5978",
                  a1="#a78bfa", a2="#f0abfc", a3="#60a5fa", chip="#15132299", glow="0.18"),
        light=dict(bg="#fbfaff", card="#ffffff", panel="#ffffff", line="#e6e1f5", grid="#efebfa",
                   text="#17152a", muted="#65617c", faint="#a9a4c2",
                   a1="#7c3aed", a2="#db2777", a3="#2563eb", chip="#ffffffb3", glow="0.10"),
        radius=22, title_font="sans", body_font="sans", num="{n:02d}", accent="gradient", dash=None,
        tag_upper=False, link="view repo →", repo_prefix="",
        snake=("#c084fc", "#161b22,#2e1f55,#4c2d8f,#7c4ddb,#c084fc", "#7c3aed", "#ebedf0,#e4d8fd,#c4a8fa,#9a6cf3,#6d28d9"),
    ),
    "blueprint": dict(
        label="Blueprint · Engineering Blue",
        dark=dict(bg="#0a1d36", card="#0b2140", panel="#0b2140", line="#2b5486", grid="#12305a",
                  text="#e8f1ff", muted="#8fb0d6", faint="#4f74a0",
                  a1="#7dd3fc", a2="#bae6fd", a3="#38bdf8", chip="#0d2647", glow="0"),
        light=dict(bg="#f5f8fc", card="#f8fbfe", panel="#f8fbfe", line="#bccde3", grid="#e1e9f4",
                   text="#0b2545", muted="#4a6382", faint="#93a8c3",
                   a1="#1d4ed8", a2="#3b82f6", a3="#1e3a8a", chip="#eef3fa", glow="0"),
        radius=0, title_font="sans", body_font="sans", num="FIG. {n:02d}", accent="ticks", dash="6 5",
        tag_upper=True, link="OPEN REPO →", repo_prefix="",
        snake=("#7dd3fc", "#0d2647,#123b6b,#1b5a96,#3b8ed0,#7dd3fc", "#1d4ed8", "#ebedf0,#cfe0fa,#93b9f2,#4d86e6,#1e3a8a"),
    ),
    "swiss": dict(
        label="Swiss · Signal Red",
        dark=dict(bg="#0a0a0a", card="#0a0a0a", panel="#0a0a0a", line="#2a2a2a", grid="#1a1a1a",
                  text="#f5f5f5", muted="#9a9a9a", faint="#5a5a5a",
                  a1="#ff453a", a2="#ff6961", a3="#c9302c", chip="#0a0a0a", glow="0"),
        light=dict(bg="#ffffff", card="#ffffff", panel="#ffffff", line="#dcdcdc", grid="#f0f0f0",
                   text="#0a0a0a", muted="#6b6b6b", faint="#b0b0b0",
                   a1="#e5261d", a2="#ff3b30", a3="#a3150f", chip="#ffffff", glow="0"),
        radius=0, title_font="sans", body_font="sans", num="({n:02d})", accent="rule", dash=None,
        tag_upper=False, link="Repository →", repo_prefix="",
        snake=("#ff453a", "#161b22,#3d1513,#6e1d19,#b52a22,#ff453a", "#e5261d", "#ebedf0,#fbd0cd,#f59a94,#e9554c,#a3150f"),
    ),
}


# ------------------------------------------------------------------ helpers --
def svg(w, h, label, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">\n{STYLE_TAG}\n<defs>{defs}</defs>\n{body}\n</svg>\n')


def brackets(x, y, w, h, s, col, sw=2):
    d = (f"M{x},{y + s} V{y} H{x + s} M{x + w - s},{y} H{x + w} V{y + s} "
         f"M{x + w},{y + h - s} V{y + h} H{x + w - s} M{x + s},{y + h} H{x} V{y + h - s}")
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"/>'


def chips_row(t, x, y, font="mono", size=13, radius=16, dash=None, center=None, upper=False):
    cw = 0.6 * size if font == "mono" else 0.56 * size
    items = [c.upper() if upper else c for c in CHIPS]
    widths = [22 + len(c) * cw for c in items]
    total = sum(widths) + 10 * (len(items) - 1)
    if center is not None:
        x = center - total / 2
    out = []
    for c, w in zip(items, widths):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<g transform="translate({x:.1f},{y})"><rect x="0.5" y="0.5" width="{w - 1:.1f}" height="31" '
                   f'rx="{radius}" fill="{t["chip"]}" stroke="{t["line"]}"{d}/>'
                   f'<text x="{w / 2:.1f}" y="21" text-anchor="middle" class="{font}" font-size="{size}" '
                   f'fill="{t["text"]}">{escape(c)}</text></g>')
        x += w + 10
    return "".join(out)


def frame(t, W, H, r):
    return (f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="{r}"/></clipPath>',
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="{r}" fill="none" stroke="{t["line"]}"/>')


# rough advance widths (em) of a heavy grotesk, used to size giant display type
_EM = dict(zip("abcdefghijklmnopqrstuvwxyz", [.58,.6,.54,.6,.57,.36,.6,.6,.27,.27,.56,.27,.9,.6,.6,.6,.6,.39,.53,.37,.6,.55,.8,.55,.55,.5]))


def em_width(text):
    return sum(_EM.get(c, 0.3 if c in ".,'" else 0.68) for c in text) - 0.05 * (len(text) - 1)


# -------------------------------------------------------------------- heros --
def hero_tracker(t):
    W, H = 1200, 380
    px, py, pw, ph = 770, 44, 386, 292
    pts = [(96, 112), (250, 84), (300, 180), (196, 224), (92, 196), (96, 112)]
    vals = ";".join(f"{x} {y}" for x, y in pts)
    n = len(pts) - 1
    kt = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    ks = ";".join(["0.45 0 0.55 1"] * n)
    dots = "".join(f'<circle cx="{gx}" cy="{gy}" r="1"/>' for gx in range(24, pw - 10, 26) for gy in range(24, ph - 10, 26))
    drone = f"""<g stroke="{t['a1']}" stroke-width="2" fill="none">
        <line x1="-12" y1="-12" x2="12" y2="12"/><line x1="12" y1="-12" x2="-12" y2="12"/>
        <circle cx="-12" cy="-12" r="6"/><circle cx="12" cy="-12" r="6"/><circle cx="-12" cy="12" r="6"/><circle cx="12" cy="12" r="6"/>
      </g><rect x="-5" y="-5" width="10" height="10" rx="2" fill="{t['a1']}"/>"""
    clip, border = frame(t, W, H, 20)
    defs = f"""<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t['a1']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['a1']}" stop-opacity="0"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0.2"/></linearGradient>
{clip}<clipPath id="vf"><rect width="{pw}" height="{ph}" rx="14"/></clipPath>"""
    body = f"""<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{t['bg']}"/><circle cx="960" cy="190" r="340" fill="url(#glow)"/></g>{border}
<text x="64" y="86" class="mono" font-size="15" fill="{t['a1']}">~/{NAME.lower()} <tspan fill="{t['faint']}">$</tspan> <tspan fill="{t['muted']}">whoami</tspan><tspan>▍<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></tspan></text>
<text x="60" y="166" class="sans" font-size="76" font-weight="800" letter-spacing="-2" fill="{t['text']}">Hi, I'm <tspan fill="{t['a1']}">{NAME}</tspan>.</text>
<text x="64" y="214" class="sans" font-size="21" fill="{t['muted']}">{escape(TAGLINE[0])}</text>
<text x="64" y="244" class="sans" font-size="21" fill="{t['muted']}">see, track and <tspan fill="{t['text']}" font-weight="600">follow</tspan> things in real time.</text>
{chips_row(t, 64, 284)}
<g transform="translate({px},{py})">
  <rect width="{pw}" height="{ph}" rx="14" fill="{t['panel']}" stroke="{t['line']}"/>
  <g clip-path="url(#vf)">
    <g fill="{t['grid']}">{dots}</g>
    <line x1="{pw / 2}" y1="0" x2="{pw / 2}" y2="{ph}" stroke="{t['grid']}" stroke-dasharray="3 5"/>
    <line x1="0" y1="{ph / 2}" x2="{pw}" y2="{ph / 2}" stroke="{t['grid']}" stroke-dasharray="3 5"/>
    <rect x="0" y="-60" width="{pw}" height="60" fill="url(#scan)"><animateTransform attributeName="transform" type="translate" values="0 0;0 {ph + 60}" dur="3.6s" repeatCount="indefinite"/></rect>
    <g><animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{kt}" calcMode="spline" keySplines="{ks}" dur="9s" begin="-0.35s" repeatCount="indefinite"/>{drone}</g>
    <g><animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{kt}" calcMode="spline" keySplines="{ks}" dur="9s" repeatCount="indefinite"/>
      {brackets(-32, -32, 64, 64, 12, t['a1'])}
      <rect x="-32" y="-32" width="64" height="64" fill="{t['a1']}" fill-opacity="0.06" stroke="{t['a1']}" stroke-opacity="0.35" stroke-dasharray="2 4"/>
      <g transform="translate(-32,-52)"><rect width="92" height="18" rx="3" fill="{t['a1']}"/><text x="7" y="13" class="mono" font-size="11" font-weight="700" fill="{t['bg']}">drone <tspan font-weight="400">0.97</tspan></text></g>
    </g>
  </g>
  {brackets(10, 10, pw - 20, ph - 20, 20, t['muted'], 1.5)}
  <g class="mono" font-size="11" fill="{t['muted']}">
    <circle cx="30" cy="32" r="4" fill="#ef4444"><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
    <text x="40" y="36">REC</text><text x="{pw - 30}" y="36" text-anchor="end">TRACKING · 60 FPS</text>
    <text x="30" y="{ph - 24}">cam0 · 1280×720</text><text x="{pw - 30}" y="{ph - 24}" text-anchor="end">id #01 · locked</text>
  </g>
</g>"""
    return svg(W, H, f"Hi, I'm {NAME} — machine vision engineer.", body, defs)


def hero_terminal(t):
    W, H = 1200, 400
    clip, border = frame(t, W, H, 12)
    lines = [
        (100, f'<tspan fill="{t["a1"]}">➜</tspan> <tspan fill="{t["muted"]}">~</tspan> whoami', 17, "400", t["text"]),
        (168, NAME.lower(), 64, "800", t["text"]),
        (204, "machine vision engineer — teaching cameras to see, track &amp; follow.", 17, "400", t["muted"]),
        (252, f'<tspan fill="{t["a1"]}">➜</tspan> <tspan fill="{t["muted"]}">~</tspan> ls ./focus', 17, "400", t["text"]),
        (282, f'<tspan fill="{t["a1"]}" font-weight="700">vision/</tspan>   <tspan fill="{t["a1"]}" font-weight="700">embedded-c/</tspan>   <tspan fill="{t["a1"]}" font-weight="700">quant/</tspan>   <tspan fill="{t["a1"]}" font-weight="700">web3/</tspan>', 17, "400", t["text"]),
        (330, f'<tspan fill="{t["a1"]}">➜</tspan> <tspan fill="{t["muted"]}">~</tspan> ./track --target any', 17, "400", t["text"]),
        (360, f'<tspan fill="{t["a1"]}">[ ok ]</tspan> target locked · 60 fps <tspan fill="{t["a1"]}">█<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></tspan>', 17, "400", t["text"]),
    ]
    rows = []
    for i, (y, txt, size, wt, col) in enumerate(lines):
        ls = ' letter-spacing="-2"' if size > 40 else ""
        rows.append(f'<text x="44" y="{y}" class="mono" font-size="{size}" font-weight="{wt}" fill="{col}"{ls}>{txt}</text>')
    # rotating reticle on the right
    cx, cy = 1000, 230
    reticle = f"""<g transform="translate({cx},{cy})" fill="none" stroke="{t['line']}">
  <circle r="120"/><circle r="80" stroke-dasharray="4 8"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="24s" repeatCount="indefinite"/></circle>
  <circle r="40"/><line x1="-150" y1="0" x2="-50" y2="0"/><line x1="50" y1="0" x2="150" y2="0"/><line x1="0" y1="-150" x2="0" y2="-50"/><line x1="0" y1="50" x2="0" y2="150"/>
  <circle r="4" fill="{t['a1']}" stroke="none"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>
  <path d="M-40,-40 a56,56 0 0 1 80,0" stroke="{t['a1']}" stroke-width="2"><animateTransform attributeName="transform" type="rotate" values="0;-360" dur="6s" repeatCount="indefinite"/></path>
</g>"""
    body = f"""<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{t['panel']}"/>
<rect width="{W}" height="44" fill="{t['bg']}"/><line x1="0" y1="44.5" x2="{W}" y2="44.5" stroke="{t['line']}"/>
<circle cx="26" cy="22" r="6" fill="{t['faint']}"/><circle cx="46" cy="22" r="6" fill="{t['faint']}"/><circle cx="66" cy="22" r="6" fill="{t['faint']}"/>
<text x="{W / 2}" y="27" text-anchor="middle" class="mono" font-size="13" fill="{t['muted']}">{NAME.lower()}@github: ~ — zsh</text>
{reticle}
{''.join(rows)}</g>{border}"""
    return svg(W, H, f"{NAME} — machine vision engineer. Terminal-style intro.", body, f"{clip}")


def hero_aurora(t):
    W, H = 1200, 400
    clip, border = frame(t, W, H, 28)
    op = "0.45" if t["bg"].startswith("#0") else "0.30"
    defs = f"""{clip}<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['text']}"/><stop offset="1" stop-color="{t['a1']}"/></linearGradient>
<linearGradient id="hair" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['a3']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></linearGradient>"""
    blob = lambda cx, cy, r, c, vals, dur: (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" opacity="{op}">'
                                            f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}" repeatCount="indefinite"/></circle>')
    body = f"""<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{t['bg']}"/>
<g filter="url(#blur)">
  {blob(300, 60, 200, t['a1'], "0 0;80 40;0 0", "16s")}
  {blob(900, 40, 220, t['a3'], "0 0;-90 50;0 0", "19s")}
  {blob(640, 420, 210, t['a2'], "0 0;60 -50;0 0", "14s")}
</g>
<line x1="300" y1="0.5" x2="900" y2="0.5" stroke="url(#hair)" stroke-width="1.5"/></g>{border}
<g transform="translate({W / 2},0)" text-anchor="middle">
  <g transform="translate(0,72)"><rect x="-150" y="0" width="300" height="30" rx="15" fill="{t['chip']}" stroke="{t['line']}"/>
    <circle cx="-126" cy="15" r="4" fill="{t['a1']}"><animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="8" y="20" class="sans" font-size="13" fill="{t['muted']}">vision · embedded · quant · web3</text></g>
  <text y="222" class="sans" font-size="128" font-weight="800" letter-spacing="-5" fill="url(#name)">{NAME}</text>
  <text y="270" class="sans" font-size="21" fill="{t['muted']}">Machine vision engineer — I teach cameras to see, track and follow.</text>
</g>
{chips_row(t, 0, 308, font="sans", size=14, radius=16, center=W / 2)}"""
    return svg(W, H, f"{NAME} — machine vision engineer.", body, defs)


def hero_blueprint(t):
    W, H = 1200, 400
    minor = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 20)) + \
            "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 20))
    major = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 100)) + \
            "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 100))
    a, ln, mu = t["a1"], t["text"], t["muted"]
    cam_x, cam_y = 850, 170
    # camera (lens faces right); rotates to follow target
    camera = f"""<g fill="none" stroke="{ln}" stroke-width="1.6">
    <rect x="-70" y="-38" width="104" height="76" rx="6"/>
    <rect x="34" y="-24" width="26" height="48"/>
    <circle cx="60" cy="0" r="0" />
    <line x1="60" y1="-24" x2="72" y2="-30"/><line x1="60" y1="24" x2="72" y2="30"/><line x1="72" y1="-30" x2="72" y2="30"/>
    <circle cx="-18" cy="0" r="22"/><circle cx="-18" cy="0" r="12" stroke-dasharray="3 3"/>
    <line x1="-60" y1="-38" x2="-60" y2="-48"/><line x1="-40" y1="-38" x2="-40" y2="-48"/><line x1="-64" y1="-48" x2="-36" y2="-48"/>
    <path d="M72,-30 L250,-92 M72,30 L250,92" stroke="{a}" stroke-dasharray="6 5"/>
    <path d="M150,-57 A160,160 0 0 1 150,57" stroke="{a}" stroke-width="1"/>
  </g>
  <text x="168" y="4" class="mono" font-size="11" fill="{a}">FOV 78°</text>"""
    target = f"""<g><rect x="-12" y="-12" width="24" height="24" fill="none" stroke="{a}" stroke-width="2"/><circle r="3" fill="{a}"/>
    <line x1="-20" y1="0" x2="-14" y2="0" stroke="{a}"/><line x1="14" y1="0" x2="20" y2="0" stroke="{a}"/></g>"""
    ks = "0.45 0 0.55 1;0.45 0 0.55 1"
    title_block = f"""<g transform="translate(760,316)" class="mono" font-size="11" fill="{mu}">
  <rect width="400" height="52" fill="{t['panel']}" stroke="{t['line']}"/>
  <line x1="170" y1="0" x2="170" y2="52" stroke="{t['line']}"/><line x1="290" y1="0" x2="290" y2="52" stroke="{t['line']}"/><line x1="0" y1="26" x2="400" y2="26" stroke="{t['line']}"/>
  <text x="10" y="17">PROJECT</text><text x="10" y="43" fill="{ln}">github.com/PitoLis</text>
  <text x="180" y="17">DRAWN BY</text><text x="180" y="43" fill="{ln}">{NAME.upper()}</text>
  <text x="300" y="17">REV / SHEET</text><text x="300" y="43" fill="{ln}">2026 · 1/1</text>
</g>"""
    body = f"""<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<g stroke="{t['grid']}" stroke-width="1">{minor}</g><g stroke="{t['line']}" stroke-opacity="0.45" stroke-width="1">{major}</g>
<rect x="12.5" y="12.5" width="{W - 25}" height="{H - 25}" fill="none" stroke="{t['line']}"/>
<text x="64" y="84" class="mono" font-size="13" letter-spacing="2" fill="{a}">DWG NO. PL-001 — MACHINE VISION ENGINEER</text>
<text x="60" y="186" class="sans" font-size="112" font-weight="800" letter-spacing="10" fill="{ln}">{NAME.upper()}</text>
<g stroke="{mu}" stroke-width="1"><line x1="64" y1="206" x2="420" y2="206"/><line x1="64" y1="200" x2="64" y2="212"/><line x1="420" y1="200" x2="420" y2="212"/></g>
<text x="242" y="226" text-anchor="middle" class="mono" font-size="11" fill="{mu}">356 px · NOT TO SCALE</text>
<text x="64" y="262" class="sans" font-size="19" fill="{mu}">I teach cameras to see, track and follow things in real time.</text>
{chips_row(t, 64, 292, size=12, radius=0, dash="4 3", upper=True)}
<g transform="translate({cam_x},{cam_y})">
  <g><animateTransform attributeName="transform" type="rotate" values="-14;14;-14" keyTimes="0;0.5;1" calcMode="spline" keySplines="{ks}" dur="6s" repeatCount="indefinite"/>{camera}</g>
  <g transform="translate(270,0)"><g><animateTransform attributeName="transform" type="translate" values="0 -66;0 66;0 -66" keyTimes="0;0.5;1" calcMode="spline" keySplines="{ks}" dur="6s" repeatCount="indefinite"/>{target}</g></g>
  <line x1="-70" y1="62" x2="34" y2="62" stroke="{mu}"/><line x1="-70" y1="56" x2="-70" y2="68" stroke="{mu}"/><line x1="34" y1="56" x2="34" y2="68" stroke="{mu}"/>
  <text x="-18" y="82" text-anchor="middle" class="mono" font-size="11" fill="{mu}">CAM0 · 1280×720</text>
</g>
{title_block}"""
    return svg(W, H, f"{NAME} — machine vision engineer, blueprint style.", body)


def hero_swiss(t):
    W, H = 1200, 420
    a, ln, mu = t["a1"], t["text"], t["muted"]
    fs = min(250, int(660 / em_width(NAME + ".")))
    rows = [("Role", "Machine vision engineer"), ("Focus", "Vision · Embedded C · Quant · Web3"),
            ("Now", "Real-time tracking & follow"), ("Motto", "Ad astra per aspera")]
    info = []
    for i, (k, v) in enumerate(rows):
        y = 150 + i * 56
        info.append(f'<line x1="760" y1="{y - 28}" x2="1144" y2="{y - 28}" stroke="{t["line"]}"/>'
                    f'<text x="760" y="{y}" class="sans" font-size="13" fill="{mu}">({i + 1:02d}) {k}</text>'
                    f'<text x="860" y="{y}" class="sans" font-size="16" font-weight="500" fill="{ln}">{escape(v)}</text>')
    body = f"""<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<line x1="56" y1="56" x2="1144" y2="56" stroke="{ln}" stroke-width="2"/>
<text x="56" y="40" class="sans" font-size="13" font-weight="600" fill="{ln}">PitoLis</text>
<text x="600" y="40" text-anchor="middle" class="sans" font-size="13" fill="{mu}">Profile — Index</text>
<text x="1144" y="40" text-anchor="end" class="sans" font-size="13" fill="{mu}">2026</text>
<text x="44" y="{318 + fs * 0.05:.0f}" class="sans" font-size="{fs}" font-weight="800" letter-spacing="{-fs * 0.05:.1f}" fill="{ln}">{NAME}<tspan fill="{a}">.</tspan></text>
{''.join(info)}
<line x1="760" y1="346" x2="1144" y2="346" stroke="{t['line']}"/>
<line x1="56" y1="380" x2="1144" y2="380" stroke="{ln}" stroke-width="2"/>
<text x="56" y="404" class="sans" font-size="13" fill="{mu}">Machine vision engineer — I teach cameras to see, track and follow things in real time.</text>
<text x="1144" y="404" text-anchor="end" class="sans" font-size="13" fill="{a}">↓ Selected work</text>"""
    return svg(W, H, f"{NAME} — machine vision engineer.", body)


HEROS = dict(tracker=hero_tracker, terminal=hero_terminal, aurora=hero_aurora, blueprint=hero_blueprint, swiss=hero_swiss)


# ------------------------------------------------------------- focus/cards --
def accent_layer(t, s, w, h, uid):
    """Returns (defs, overlay) for the style's card accent."""
    r, kind = s["radius"], s["accent"]
    if kind == "glow":
        return (f'<radialGradient id="g{uid}" gradientUnits="userSpaceOnUse" cx="{w}" cy="0" r="{min(w, 300)}">'
                f'<stop offset="0" stop-color="{t["a1"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>',
                f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="url(#g{uid})"/>')
    if kind == "gradient":
        return (f'<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a3"]}"/>'
                f'<stop offset="0.5" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient>'
                f'<radialGradient id="h{uid}" gradientUnits="userSpaceOnUse" cx="{w * 0.2}" cy="0" r="{min(w, 320)}">'
                f'<stop offset="0" stop-color="{t["a1"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>',
                f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="url(#h{uid})"/>'
                f'<rect x="{r}" y="0" width="{w - 2 * r}" height="2" fill="url(#g{uid})"/>')
    if kind == "ticks":
        tk = 10
        return ("", brackets(4, 4, w - 8, h - 8, tk, t["a1"], 2))
    if kind == "rule":
        return ("", f'<rect x="0" y="0" width="{w}" height="3" fill="{t["text"]}"/>')
    return ("", "")


def card_box(t, s, w, h):
    r, dash = s["radius"], s["dash"]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    if s["accent"] == "rule":
        return f'<rect width="{w}" height="{h}" fill="{t["card"]}"/>'
    return f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="{t["card"]}" stroke="{t["line"]}"{d}/>'


def focus(t, s):
    W, H, gap = 1200, 176, 16
    cw = (W - 3 * gap) / 4
    tf, bf = s["title_font"], s["body_font"]
    bsize = 13.5 if bf == "mono" else 15
    defs, cards = [], []
    for i, (title, lines) in enumerate(FOCUS):
        x = i * (cw + gap)
        d, overlay = accent_layer(t, s, cw, H, f"f{i}")
        defs.append(d)
        body = "".join(f'<text x="24" y="{110 + j * 22}" class="{bf}" font-size="{bsize}" fill="{t["muted"]}">{escape(l)}</text>'
                       for j, l in enumerate(lines))
        num = s["num"].format(n=i + 1)
        tsize = 19 if tf == "mono" else 21
        title_txt = title.lower().replace(" & ", "-").replace(" ", "-") if tf == "mono" else title
        cards.append(f"""<g transform="translate({x:.1f},0)">{card_box(t, s, cw, H)}{overlay}
  <text x="24" y="42" class="mono" font-size="12.5" letter-spacing="0.5" fill="{t['a1']}">{escape(num)}</text>
  <text x="24" y="78" class="{tf}" font-size="{tsize}" font-weight="700" letter-spacing="{-0.4 if tf == 'sans' else 0}" fill="{t['text']}">{escape(title_txt)}</text>
  {body}</g>""")
    return svg(W, H, "Focus: machine vision, embedded & robotics, markets, Web3", "".join(cards), "".join(defs))


def card(t, s, p, idx):
    W, H = 600, 184
    tf, bf = s["title_font"], s["body_font"]
    d, overlay = accent_layer(t, s, W, H, "c")
    tag = p["tag"].upper() if s["tag_upper"] else p["tag"]
    if s["title_font"] == "mono":
        tag = f"#{tag}"
    tag_w = 18 + len(tag) * 7.2
    tr = 0 if s["radius"] == 0 else 11
    bsize = 14.5 if bf == "mono" else 16
    desc = "".join(f'<text x="32" y="{104 + j * 24}" class="{bf}" font-size="{bsize}" fill="{t["muted"]}">{escape(l)}</text>'
                   for j, l in enumerate(p["desc"]))
    name = s["repo_prefix"] + p["short"]
    num = s["num"].format(n=idx)
    body = f"""{card_box(t, s, W, H)}{overlay}
<text x="32" y="44" class="mono" font-size="12.5" letter-spacing="0.5" fill="{t['a1']}">{escape(num)}</text>
<g transform="translate({W - 32 - tag_w:.1f},28)"><rect x="0.5" y="0.5" width="{tag_w - 1:.1f}" height="21" rx="{tr}" fill="none" stroke="{t['line']}"/>
<text x="{tag_w / 2:.1f}" y="15" text-anchor="middle" class="mono" font-size="11" letter-spacing="0.6" fill="{t['muted']}">{escape(tag)}</text></g>
<text x="32" y="76" class="{tf}" font-size="{22 if tf == 'mono' else 24}" font-weight="700" letter-spacing="{-0.5 if tf == 'sans' else 0}" fill="{t['text']}">{escape(name)}</text>
{desc}
<circle cx="38" cy="{H - 30}" r="5.5" fill="{p['color']}"/>
<text x="52" y="{H - 25.5}" class="mono" font-size="12.5" fill="{t['muted']}">{p['lang']}</text>
<text x="{W - 32}" y="{H - 25.5}" text-anchor="end" class="mono" font-size="12.5" fill="{t['a1']}">{escape(s['link'])}</text>"""
    return svg(W, H, f"{p['name']} — {' '.join(p['desc'])}", body, d)


# --------------------------------------------------------------------- main --
def build(style, out: Path):
    s = STYLES[style]
    out.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        t = s[mode]
        (out / f"hero-{mode}.svg").write_text(HEROS[style](t))
        (out / f"focus-{mode}.svg").write_text(focus(t, s))
        for i, p in enumerate(PROJECTS, 1):
            (out / f"card-{p['slug']}-{mode}.svg").write_text(card(t, s, p, i))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--style", default=ACTIVE_STYLE, choices=STYLES)
    ap.add_argument("--all", metavar="DIR")
    a = ap.parse_args()
    if a.all:
        for name in STYLES:
            build(name, Path(a.all) / name)
        print("built", ", ".join(STYLES), "into", a.all)
    else:
        build(a.style, ROOT / "assets")
        print("built", a.style, "into assets/")


if __name__ == "__main__":
    main()
