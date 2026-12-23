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
ACTIVE_STYLE = "glass"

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


# ============================================================ liquid glass --
# Apple "Liquid Glass"-inspired style: frosted, saturated backdrop blur, edge
# refraction (magnified backdrop on the rim), specular rim light, top sheen and
# a clear magnifying lens drifting over the wallpaper.
SF = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', Inter, 'Segoe UI Variable Display', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
GLASS_STYLE_TAG = f"<style>.sf{{font-family:{SF};}}.mono{{font-family:{MONO};}}</style>"

GLASS = {
    "dark": dict(
        base=("#060814", "#120a2a"), dots=("#ffffff", "0.09"), rings=("#ffffff", "0.10"),
        orbs=[(170, 70, 360, "#2563eb", "0.95"), (620, 470, 380, "#7c3aed", "0.95"), (1090, 30, 330, "#f43f5e", "0.85"),
              (1010, 420, 300, "#06b6d4", "0.85"), (430, 190, 220, "#0ea5e9", "0.45")],
        tint="0.07", chip="0.10", shadow="0.55", hair=None,
        text="#ffffff", muted=("#ffffff", "0.68"), link="#64d2ff", live="#30d158",
        card_base=("#0a0c18", "0.72"), orb_op="0.9",
        hue=dict(blue="#2563eb", cyan="#06b6d4", teal="#14b8a6", green="#22c55e", violet="#7c3aed",
                 pink="#ec4899", coral="#f43f5e", amber="#f59e0b", indigo="#4f46e5"),
    ),
    "light": dict(
        base=("#eef1ff", "#fff0f6"), dots=("#1e1b4b", "0.08"), rings=("#312e81", "0.10"),
        orbs=[(170, 70, 360, "#60a5fa", "0.85"), (620, 470, 380, "#a78bfa", "0.85"), (1090, 30, 330, "#fb7185", "0.75"),
              (1010, 420, 300, "#22d3ee", "0.75"), (430, 190, 220, "#38bdf8", "0.40")],
        tint="0.34", chip="0.45", shadow="0.16", hair="0.07",
        text="#0b0b12", muted=("#3c3c43", "0.80"), link="#007aff", live="#28a745",
        card_base=("#ffffff", "0.55"), orb_op="0.55",
        hue=dict(blue="#60a5fa", cyan="#22d3ee", teal="#2dd4bf", green="#4ade80", violet="#a78bfa",
                 pink="#f472b6", coral="#fb7185", amber="#fbbf24", indigo="#818cf8"),
    ),
}
FOCUS_HUES = [("blue", "cyan"), ("teal", "green"), ("violet", "indigo"), ("coral", "amber")]
PROJECT_HUES = dict(vision=("blue", "cyan"), longscan=("violet", "indigo"), gang=("coral", "amber"), desk=("teal", "violet"))
GP = 12  # outer padding reserved for drop shadows
GPB = 30  # extra bottom padding (shadow falls downwards)


def g_svg(w, h, label, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">\n{GLASS_STYLE_TAG}\n<defs>{defs}</defs>\n{body}\n</svg>\n')


def g_common_defs(g):
    return (f'<filter id="shadow" x="-20%" y="-30%" width="140%" height="170%"><feGaussianBlur stdDeviation="10"/></filter>'
            f'<filter id="mblur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter>'
            f'<linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.22"/>'
            f'<stop offset="0.42" stop-color="#fff" stop-opacity="0.04"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.95"/>'
            f'<stop offset="0.3" stop-color="#fff" stop-opacity="0.18"/><stop offset="0.62" stop-color="#fff" stop-opacity="0.06"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0.6"/></linearGradient>')


def g_frame(uid, g, x, y, w, h, r, fill_body, shadow=True):
    """A glass slab: drop shadow, clipped body (backdrop), tint, sheen, rim light."""
    hair = (f'<rect x="{x - 0.5}" y="{y - 0.5}" width="{w + 1}" height="{h + 1}" rx="{r + 0.5}" fill="none" '
            f'stroke="#000" stroke-opacity="{g["hair"]}"/>') if g["hair"] else ""
    sh = (f'<rect x="{x + 10}" y="{y + 8}" width="{w - 20}" height="{h - 14}" rx="{r}" fill="#000" '
          f'fill-opacity="{g["shadow"]}" filter="url(#shadow)"/>') if shadow else ""
    return f"""{sh}
<clipPath id="c{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<g clip-path="url(#c{uid})">{fill_body}
  <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" fill-opacity="{g['tint']}"/>
  <rect x="{x}" y="{y}" width="{w}" height="{h * 0.6:.1f}" fill="url(#sheen)"/>
</g>
{hair}<rect x="{x + 0.75}" y="{y + 0.75}" width="{w - 1.5}" height="{h - 1.5}" rx="{r - 0.75}" fill="none" stroke="url(#rim)" stroke-width="1.5"/>
<rect x="{x + 2.5}" y="{y + 2.5}" width="{w - 5}" height="{h - 5}" rx="{max(r - 2.5, 0)}" fill="none" stroke="#fff" stroke-opacity="0.08"/>"""


def g_backdrop_glass(uid, g, x, y, w, h, r, frost=22, mag=1.05, edge_mag=1.16):
    """Glass that refracts the shared #bg wallpaper (frosted body + magnified rim)."""
    cx, cy = x + w / 2, y + h / 2
    body = (f'<use href="#bg" filter="url(#frost)" transform="translate({cx} {cy}) scale({mag}) translate({-cx} {-cy})"/>'
            f'<g mask="url(#m{uid})"><use href="#bg" filter="url(#soft)" '
            f'transform="translate({cx} {cy}) scale({edge_mag}) translate({-cx} {-cy})"/></g>')
    mask = (f'<mask id="m{uid}" maskUnits="userSpaceOnUse" x="{x - 20}" y="{y - 20}" width="{w + 40}" height="{h + 40}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#fff" stroke-width="22" filter="url(#mblur)"/></mask>')
    return mask + g_frame(uid, g, x, y, w, h, r, body)


def g_text_muted(g):
    return f'fill="{g["muted"][0]}" fill-opacity="{g["muted"][1]}"'


def g_capsule(g, x, y, label, size=13.5, h=32, dot=None, mono=False):
    cw = (0.6 if mono else 0.56) * size
    w = 26 + len(label) * cw + (16 if dot else 0)
    tx = w / 2 + (8 if dot else 0)
    d = (f'<circle cx="16" cy="{h / 2}" r="4" fill="{dot}"><animate attributeName="opacity" values="1;0.35;1" '
         f'dur="2s" repeatCount="indefinite"/></circle>') if dot else ""
    return (f'<g transform="translate({x:.1f},{y})"><rect width="{w:.1f}" height="{h}" rx="{h / 2}" fill="#fff" fill-opacity="{g["chip"]}"/>'
            f'<rect x="0.6" y="0.6" width="{w - 1.2:.1f}" height="{h - 1.2}" rx="{h / 2 - 0.6}" fill="none" stroke="url(#rim)" stroke-width="1.2"/>'
            f'{d}<text x="{tx:.1f}" y="{h / 2 + size * 0.36:.1f}" text-anchor="middle" class="{"mono" if mono else "sf"}" '
            f'font-size="{size}" font-weight="500" fill="{g["text"]}">{escape(label)}</text></g>'), w


def hero_glass(g):
    W, H = 1200, 430
    x0, y0, w0, h0, r0 = GP, GP, W - 2 * GP, H - GP - GPB, 30
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.2"/>' for x in range(x0 + 14, x0 + w0, 28) for y in range(y0 + 14, y0 + h0, 28))
    rcx, rcy = x0 + 930, y0 + 200
    rings = "".join(f'<circle cx="{rcx}" cy="{rcy}" r="{r}"/>' for r in (50, 100, 150, 200, 250))
    orbs, odefs = [], []
    for i, (ox, oy, rr, col, op) in enumerate(g["orbs"]):
        odefs.append(f'<radialGradient id="o{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
                     f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
        orbs.append(f'<circle cx="{x0 + ox}" cy="{y0 + oy}" r="{rr}" fill="url(#o{i})"/>')
    bg = f"""<g id="bg">
  <rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" fill="url(#base)"/>
  {''.join(orbs)}
  <g fill="{g['dots'][0]}" fill-opacity="{g['dots'][1]}">{dots}</g>
  <g fill="none" stroke="{g['rings'][0]}" stroke-opacity="{g['rings'][1]}">{rings}
    <line x1="{rcx - 270}" y1="{rcy}" x2="{rcx + 270}" y2="{rcy}"/><line x1="{rcx}" y1="{rcy - 270}" x2="{rcx}" y2="{rcy + 270}"/></g>
</g>"""
    defs = (g_common_defs(g) + "".join(odefs) +
            f'<linearGradient id="base" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g["base"][0]}"/><stop offset="1" stop-color="{g["base"][1]}"/></linearGradient>'
            f'<filter id="frost" x="0" y="0" width="1" height="1" filterUnits="objectBoundingBox" color-interpolation-filters="sRGB">'
            f'<feGaussianBlur stdDeviation="22"/><feColorMatrix type="saturate" values="1.8"/></filter>'
            f'<filter id="soft" x="0" y="0" width="1" height="1" filterUnits="objectBoundingBox" color-interpolation-filters="sRGB">'
            f'<feGaussianBlur stdDeviation="3"/><feColorMatrix type="saturate" values="1.5"/></filter>'
            f'<clipPath id="wall"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" rx="{r0}"/></clipPath>'
            f'<clipPath id="lensclip"><circle r="88"/></clipPath>'
            f'<radialGradient id="lensvig"><stop offset="0.82" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.12"/></radialGradient>'
            f'<radialGradient id="lensspec" cx="0.32" cy="0.22" r="0.5"><stop offset="0" stop-color="#fff" stop-opacity="0.45"/><stop offset="0.6" stop-color="#fff" stop-opacity="0.06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            + bg)

    # main panel
    px, py, pw, ph, pr = x0 + 40, y0 + 40, 650, h0 - 80, 34
    panel = g_backdrop_glass("p", g, px, py, pw, ph, pr)
    pill, _ = g_capsule(g, px + 34, py + 34, "github.com/PitoLis", size=13, h=30, dot=g["live"])
    chips, cx = [], px + 34
    for c in CHIPS:
        s, w = g_capsule(g, cx, py + ph - 62, c, size=13.5, h=34)
        chips.append(s)
        cx += w + 10
    sweep = (f'<g clip-path="url(#cp)"><rect x="{px - 260}" y="{py}" width="220" height="{ph}" fill="url(#sweep)" transform="skewX(-18)">'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;{pw + 420} 0;{pw + 420} 0" keyTimes="0;0.45;1" '
             f'dur="8s" repeatCount="indefinite" additive="sum"/></rect></g>')
    text = f"""<text x="{px + 32}" y="{py + 160}" class="sf" font-size="108" font-weight="700" letter-spacing="-4" fill="{g['text']}">{NAME}</text>
<text x="{px + 36}" y="{py + 200}" class="sf" font-size="19" {g_text_muted(g)}>{escape(TAGLINE[0])}</text>
<text x="{px + 36}" y="{py + 226}" class="sf" font-size="19" {g_text_muted(g)}>{escape(TAGLINE[1])}</text>"""

    # small status capsules (frosted)
    st1 = g_backdrop_glass("s1", g, x0 + w0 - 250, y0 + 36, 214, 40, 20, mag=1.0)
    st1_txt = (f'<circle cx="{x0 + w0 - 228}" cy="{y0 + 56}" r="4" fill="{g["live"]}"><animate attributeName="opacity" values="1;0.35;1" dur="1.6s" repeatCount="indefinite"/></circle>'
               f'<text x="{x0 + w0 - 214}" y="{y0 + 61}" class="mono" font-size="12.5" fill="{g["text"]}">TRACKING · 60 FPS</text>')
    st2 = g_backdrop_glass("s2", g, x0 + w0 - 196, y0 + h0 - 76, 160, 40, 20, mag=1.0)
    st2_txt = f'<text x="{x0 + w0 - 116}" y="{y0 + h0 - 51}" text-anchor="middle" class="mono" font-size="12.5" fill="{g["text"]}">lens · 1.35×</text>'

    # drifting magnifier lens (clear glass, no blur)
    s = 1.35
    path = [(x0 + 900, y0 + 150), (x0 + 1030, y0 + 220), (x0 + 940, y0 + 290), (x0 + 820, y0 + 215), (x0 + 900, y0 + 150)]
    n = len(path) - 1
    kt = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    ks = ";".join(["0.45 0 0.55 1"] * n)
    v_out = ";".join(f"{x} {y}" for x, y in path)
    v_in = ";".join(f"{-s * x:.1f} {-s * y:.1f}" for x, y in path)
    anim = f'keyTimes="{kt}" calcMode="spline" keySplines="{ks}" dur="14s" repeatCount="indefinite"'
    lens = f"""<g><animateTransform attributeName="transform" type="translate" values="{v_out}" {anim}/>
  <circle r="88" cy="16" fill="#000" fill-opacity="{g['shadow']}" filter="url(#shadow)"/>
  <g clip-path="url(#lensclip)">
    <g><animateTransform attributeName="transform" type="translate" values="{v_in}" {anim}/><g transform="scale({s})"><use href="#bg"/></g></g>
    <circle r="88" fill="#fff" fill-opacity="0.07"/><circle r="88" fill="url(#lensvig)"/><circle r="88" fill="url(#lensspec)"/>
  </g>
  <circle r="87" fill="none" stroke="url(#rim)" stroke-width="2"/>
  <circle r="85" fill="none" stroke="#64d2ff" stroke-opacity="0.25" transform="translate(-1 0)"/>
  <circle r="85" fill="none" stroke="#ff375f" stroke-opacity="0.18" transform="translate(1 1)"/>
</g>"""

    body = f"""<rect x="{x0 + 14}" y="{y0 + 10}" width="{w0 - 28}" height="{h0 - 14}" rx="{r0}" fill="#000" fill-opacity="{g['shadow']}" filter="url(#shadow)"/>
<g clip-path="url(#wall)">
  <use href="#bg"/>
  {lens}
  {st1}{st1_txt}{st2}{st2_txt}
  {panel}
  <clipPath id="cp"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="{pr}"/></clipPath>{sweep}
  {pill}{text}{''.join(chips)}
</g>
{'<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="none" stroke="#000" stroke-opacity="%s"/>' % (x0 - .5, y0 - .5, w0 + 1, h0 + 1, r0, g['hair']) if g['hair'] else ''}"""
    return g_svg(W, H, f"{NAME} — machine vision engineer. Liquid glass banner.", defs, body)


def g_orb_fill(uid, g, x, y, w, h, hues):
    c1, c2 = g["hue"][hues[0]], g["hue"][hues[1]]
    op = g["orb_op"]
    defs = (f'<radialGradient id="a{uid}"><stop offset="0" stop-color="{c1}" stop-opacity="{op}"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="b{uid}"><stop offset="0" stop-color="{c2}" stop-opacity="{op}"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient>')
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{g["card_base"][0]}" fill-opacity="{g["card_base"][1]}"/>'
            f'<circle cx="{x + w * 0.12:.1f}" cy="{y + h * 0.05:.1f}" r="{max(w, h) * 0.55:.1f}" fill="url(#a{uid})"/>'
            f'<circle cx="{x + w * 0.95:.1f}" cy="{y + h * 1.0:.1f}" r="{max(w, h) * 0.6:.1f}" fill="url(#b{uid})"/>')
    return defs, body


def focus_glass(g):
    W, H = 1200, 176 + GP + GPB
    gap = 16
    cw = (W - 2 * GP - 3 * gap) / 4
    defs, body = [g_common_defs(g)], []
    for i, (title, lines) in enumerate(FOCUS):
        x, y, h = GP + i * (cw + gap), GP, 176
        d, fill = g_orb_fill(f"f{i}", g, x, y, cw, h, FOCUS_HUES[i])
        defs.append(d)
        body.append(g_frame(f"f{i}", g, x, y, cw, h, 26, fill))
        cap, _ = g_capsule(g, x + 22, y + 22, f"{i + 1:02d}", size=12, h=26, mono=True)
        desc = "".join(f'<text x="{x + 24:.1f}" y="{y + 118 + j * 22}" class="sf" font-size="14.5" {g_text_muted(g)}>{escape(l)}</text>'
                       for j, l in enumerate(lines))
        body.append(f'{cap}<text x="{x + 24:.1f}" y="{y + 88}" class="sf" font-size="21" font-weight="650" letter-spacing="-0.4" fill="{g["text"]}">{escape(title)}</text>{desc}')
    return g_svg(W, H, "Focus: machine vision, embedded & robotics, markets, Web3", "".join(defs), "\n".join(body))


def card_glass(g, p, idx):
    W, H = 600, 184 + GP + GPB
    x, y, w, h = GP, GP, W - 2 * GP, 184
    d, fill = g_orb_fill("c", g, x, y, w, h, PROJECT_HUES[p["slug"]])
    num, _ = g_capsule(g, x + 24, y + 22, f"{idx:02d}", size=12, h=26, mono=True)
    tag_w = 26 + len(p["tag"]) * 0.56 * 12.5
    tag, _ = g_capsule(g, x + w - 24 - tag_w, y + 22, p["tag"], size=12.5, h=26)
    desc = "".join(f'<text x="{x + 26}" y="{y + 106 + j * 23}" class="sf" font-size="15.5" {g_text_muted(g)}>{escape(l)}</text>'
                   for j, l in enumerate(p["desc"]))
    body = f"""{g_frame("c", g, x, y, w, h, 28, fill)}
{num}{tag}
<text x="{x + 26}" y="{y + 78}" class="sf" font-size="24" font-weight="650" letter-spacing="-0.5" fill="{g['text']}">{escape(p['short'])}</text>
{desc}
<circle cx="{x + 32}" cy="{y + h - 28}" r="5.5" fill="{p['color']}"/>
<text x="{x + 45}" y="{y + h - 23.5}" class="sf" font-size="13.5" {g_text_muted(g)}>{p['lang']}</text>
<text x="{x + w - 26}" y="{y + h - 23.5}" text-anchor="end" class="sf" font-size="14" font-weight="600" fill="{g['link']}">View repository ›</text>"""
    return g_svg(W, H, f"{p['name']} — {' '.join(p['desc'])}", g_common_defs(g) + d, body)


STYLES["glass"] = dict(label="Liquid Glass", snake=("#0a84ff", "#161b22,#0b2a4d,#0d4a8a,#1f6fd1,#0a84ff", "#007aff", "#ebedf0,#cfe3ff,#8fc1ff,#4a9bff,#0062cc"))


# --------------------------------------------------------------------- main --
def build(style, out: Path):
    s = STYLES[style]
    out.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        if style == "glass":
            g = GLASS[mode]
            (out / f"hero-{mode}.svg").write_text(hero_glass(g))
            (out / f"focus-{mode}.svg").write_text(focus_glass(g))
            for i, p in enumerate(PROJECTS, 1):
                (out / f"card-{p['slug']}-{mode}.svg").write_text(card_glass(g, p, i))
            continue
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
