#!/usr/bin/env python3
"""Generate the profile README SVG assets (dark + light variants).

Usage:  python3 scripts/gen_assets.py
Writes to assets/*.svg. Pure stdlib, no dependencies.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(
        bg="#0b0b0d", bg2="#121214", panel="#0f0f12", line="#26262b", grid="#1a1a1f",
        text="#f2f0eb", muted="#8d8b86", faint="#5c5a56",
        gold="#e5b45f", gold2="#f7d58c", goldDeep="#a87a2c", chipBg="#16140f",
        glow_op="0.16",
    ),
    "light": dict(
        bg="#fbfaf7", bg2="#f4f1ea", panel="#f6f3ec", line="#e4dfd3", grid="#ece7dc",
        text="#17171a", muted="#6a6760", faint="#a29d92",
        gold="#b17d24", gold2="#d4a24a", goldDeep="#8a5f15", chipBg="#f5eedd",
        glow_op="0.12",
    ),
}


def style(t):
    return f"""<style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
  </style>"""


# ---------------------------------------------------------------- hero ----
def hero(t):
    W, H = 1200, 380
    # viewfinder panel geometry
    px, py, pw, ph = 770, 44, 386, 292

    # target path (local coords inside the panel)
    pts = [(96, 104), (250, 78), (300, 176), (196, 222), (92, 192), (96, 104)]
    vals = ";".join(f"{x} {y}" for x, y in pts)
    n = len(pts) - 1
    key_times = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    splines = ";".join(["0.45 0 0.55 1"] * n)
    dur = "9s"

    # grid dots inside panel
    dots = []
    for gx in range(24, pw - 10, 26):
        for gy in range(24, ph - 10, 26):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="1"/>')
    dots = "".join(dots)

    chips = ["Computer Vision", "Embedded C", "Quant · Python", "Web3 · BNB Chain"]
    chip_svg, cx = [], 64
    for c in chips:
        w = 18 + len(c) * 8.4
        chip_svg.append(
            f'<g transform="translate({cx:.1f},284)">'
            f'<rect width="{w:.1f}" height="32" rx="16" fill="{t["chipBg"]}" stroke="{t["line"]}"/>'
            f'<text x="{w / 2:.1f}" y="21" text-anchor="middle" class="mono" font-size="13" fill="{t["text"]}">{escape(c)}</text>'
            f"</g>"
        )
        cx += w + 10
    chip_svg = "".join(chip_svg)

    # corner brackets for the viewfinder
    def brackets(x, y, w, h, s=18, col=None, sw=2):
        col = col or t["gold"]
        d = (f"M{x},{y + s} V{y} H{x + s} "
             f"M{x + w - s},{y} H{x + w} V{y + s} "
             f"M{x + w},{y + h - s} V{y + h} H{x + w - s} "
             f"M{x + s},{y + h} H{x} V{y + h - s}")
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="square"/>'

    pumpkin = f"""
      <g>
        <ellipse cx="-9" cy="0" rx="8" ry="10" fill="{t['goldDeep']}"/>
        <ellipse cx="9" cy="0" rx="8" ry="10" fill="{t['goldDeep']}"/>
        <ellipse cx="0" cy="0" rx="10" ry="11" fill="{t['gold']}"/>
        <path d="M0,-10 Q2,-16 7,-16" fill="none" stroke="{t['gold2']}" stroke-width="2.4" stroke-linecap="round"/>
      </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hi, I'm Pumpkin — machine vision engineer. Computer vision, embedded C, Python quant, Web3.">
  {style(t)}
  <defs>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{t['gold']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['gold']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['gold']}" stop-opacity="0"/>
      <stop offset="1" stop-color="{t['gold']}" stop-opacity="0.22"/>
    </linearGradient>
    <linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['gold2']}"/>
      <stop offset="1" stop-color="{t['gold']}"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <clipPath id="vf"><rect width="{pw}" height="{ph}" rx="14"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{t['bg']}"/>
    <circle cx="960" cy="190" r="340" fill="url(#glow)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{t['line']}"/>

  <!-- left: intro -->
  <text x="64" y="86" class="mono" font-size="15" fill="{t['gold']}">~/pumpkin <tspan fill="{t['faint']}">$</tspan> <tspan fill="{t['muted']}">whoami</tspan><tspan fill="{t['gold']}">▍<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></tspan></text>
  <text x="62" y="162" class="sans" font-size="64" font-weight="800" letter-spacing="-1.5" fill="{t['text']}">Hi, I'm <tspan fill="url(#title)">Pumpkin</tspan>.</text>
  <text x="64" y="212" class="sans" font-size="21" fill="{t['muted']}">Machine vision engineer — I teach cameras to</text>
  <text x="64" y="242" class="sans" font-size="21" fill="{t['muted']}">see, track and <tspan fill="{t['text']}" font-weight="600">follow</tspan> things in real time.</text>
  {chip_svg}

  <!-- right: viewfinder -->
  <g transform="translate({px},{py})">
    <rect width="{pw}" height="{ph}" rx="14" fill="{t['panel']}" stroke="{t['line']}"/>
    <g clip-path="url(#vf)">
      <g fill="{t['grid']}">{dots}</g>
      <line x1="{pw / 2}" y1="0" x2="{pw / 2}" y2="{ph}" stroke="{t['grid']}" stroke-dasharray="3 5"/>
      <line x1="0" y1="{ph / 2}" x2="{pw}" y2="{ph / 2}" stroke="{t['grid']}" stroke-dasharray="3 5"/>
      <rect x="0" y="-60" width="{pw}" height="60" fill="url(#scan)">
        <animateTransform attributeName="transform" type="translate" values="0 0;0 {ph + 60}" dur="3.6s" repeatCount="indefinite"/>
      </rect>

      <!-- target (leads) -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{key_times}" calcMode="spline" keySplines="{splines}" dur="{dur}" begin="-0.35s" repeatCount="indefinite"/>
        {pumpkin}
      </g>

      <!-- tracker box (lags slightly behind) -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{key_times}" calcMode="spline" keySplines="{splines}" dur="{dur}" repeatCount="indefinite"/>
        {brackets(-34, -30, 68, 60, s=12, sw=2)}
        <rect x="-34" y="-30" width="68" height="60" fill="{t['gold']}" fill-opacity="0.06" stroke="{t['gold']}" stroke-opacity="0.35" stroke-dasharray="2 4"/>
        <g transform="translate(-34,-50)">
          <rect width="104" height="18" rx="3" fill="{t['gold']}"/>
          <text x="7" y="13" class="mono" font-size="11" font-weight="700" fill="{t['bg']}">pumpkin <tspan font-weight="400">0.98</tspan></text>
        </g>
      </g>
    </g>
    {brackets(10, 10, pw - 20, ph - 20, s=20, col=t['muted'], sw=1.5)}
    <g class="mono" font-size="11" fill="{t['muted']}">
      <circle cx="30" cy="32" r="4" fill="#e5484d"><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
      <text x="40" y="36">REC</text>
      <text x="{pw - 30}" y="36" text-anchor="end">TRACKING · 60 FPS</text>
      <text x="30" y="{ph - 24}">cam0 · 1280×720</text>
      <text x="{pw - 30}" y="{ph - 24}" text-anchor="end">id #01 · locked</text>
    </g>
  </g>
</svg>
"""


# --------------------------------------------------------------- focus ----
FOCUS = [
    ("01", "Machine Vision", ["Object detection & tracking,", "real-time edge deployment."]),
    ("02", "Embedded & Robotics", ["C on the metal — target", "tracking & motion control."]),
    ("03", "Markets", ["Python quant scanners that", "hunt long-side setups."]),
    ("04", "Web3", ["Solidity, BNB Chain & AI", "agents on-chain."]),
]


def focus(t):
    W, H = 1200, 176
    cw, gap = (W - 3 * 16) / 4, 16
    cards = []
    for i, (num, title, lines) in enumerate(FOCUS):
        x = i * (cw + gap)
        body = "".join(
            f'<text x="24" y="{108 + j * 22}" class="sans" font-size="15" fill="{t["muted"]}">{escape(l)}</text>'
            for j, l in enumerate(lines)
        )
        cards.append(f"""
  <g transform="translate({x:.1f},0.5)">
    <rect x="0.5" width="{cw - 1:.1f}" height="{H - 1}" rx="16" fill="{t['bg']}" stroke="{t['line']}"/>
    <text x="24" y="40" class="mono" font-size="13" fill="{t['gold']}">{num}</text>
    <line x1="52" y1="35.5" x2="{cw - 24:.1f}" y2="35.5" stroke="{t['line']}"/>
    <text x="24" y="76" class="sans" font-size="21" font-weight="700" letter-spacing="-0.4" fill="{t['text']}">{escape(title)}</text>
    {body}
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + 1}" width="{W}" height="{H + 1}" role="img" aria-label="Focus areas: machine vision, embedded and robotics, markets, Web3">
  {style(t)}{''.join(cards)}
</svg>
"""


# ------------------------------------------------------------ projects ----
PROJECTS = [
    dict(slug="vision", name="vision-based-active-following-system", short="vision-following-system",
         desc=["Camera-driven active following: detection,", "tracking and autonomous motion control."],
         lang="C", color="#8a8f98", tag="FEATURED"),
    dict(slug="longscan", name="longscan", short="longscan",
         desc=["Python market scanner that surfaces", "long-side setups before they move."],
         lang="Python", color="#3572A5", tag="QUANT"),
    dict(slug="gang", name="gang-launchpad", short="gang-launchpad",
         desc=["Agent-only launchpad on BNB Chain —", "bonding curve gated by Agent ID."],
         lang="Solidity", color="#AA6746", tag="WEB3"),
    dict(slug="desk", name="agenticwallet-desk", short="agenticwallet-desk",
         desc=["Local BSC trading desk + Four.meme sniper", "monitor; keys never touch the panel."],
         lang="JavaScript", color="#e3c94a", tag="WEB3"),
]


def card(t, p, idx):
    W, H = 600, 184
    tag_w = 18 + len(p["tag"]) * 7.6
    desc = "".join(
        f'<text x="32" y="{104 + j * 24}" class="sans" font-size="16" fill="{t["muted"]}">{escape(l)}</text>'
        for j, l in enumerate(p["desc"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(p['name'])} — {escape(' '.join(p['desc']))}">
  {style(t)}
  <defs>
    <radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{W}" cy="0" r="300">
      <stop offset="0" stop-color="{t['gold']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['gold']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="{t['bg']}"/>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="url(#g)" stroke="{t['line']}"/>
  <text x="32" y="42" class="mono" font-size="13" fill="{t['gold']}">{idx:02d}</text>
  <g transform="translate({W - 32 - tag_w:.1f},26)">
    <rect width="{tag_w:.1f}" height="22" rx="11" fill="none" stroke="{t['line']}"/>
    <text x="{tag_w / 2:.1f}" y="15" text-anchor="middle" class="mono" font-size="11" letter-spacing="1" fill="{t['muted']}">{p['tag']}</text>
  </g>
  <text x="32" y="74" class="sans" font-size="24" font-weight="700" letter-spacing="-0.5" fill="{t['text']}">{escape(p['short'])}</text>
  {desc}
  <circle cx="38" cy="{H - 30}" r="6" fill="{p['color']}"/>
  <text x="52" y="{H - 25}" class="mono" font-size="13" fill="{t['muted']}">{p['lang']}</text>
  <text x="{W - 32}" y="{H - 25}" text-anchor="end" class="mono" font-size="13" fill="{t['gold']}">view repo →</text>
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(t))
        (OUT / f"focus-{name}.svg").write_text(focus(t))
        for i, p in enumerate(PROJECTS, 1):
            (OUT / f"card-{p['slug']}-{name}.svg").write_text(card(t, p, i))
    print("assets written to", OUT)


if __name__ == "__main__":
    main()
