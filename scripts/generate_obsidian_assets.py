#!/usr/bin/env python3
"""
OBSIDIAN — SILENT INTELLIGENCE
Monochrome Motion Graphics & Swiss Editorial Portfolio Synthesis Engine
Repository: nayefsiddique-eng/nayefsiddique-eng

Strict Visual System (Zero Saturation / Zero RGB / Zero Neon):
  - Obsidian : #050505
  - Graphite : #171717
  - Steel    : #737373
  - Silver   : #C0C0C0
  - Platinum : #F5F5F5

All animations use understated, seamless 6-12s loops with built-in
@media (prefers-reduced-motion: reduce) static fallbacks and strict
GitHub SVG CSP compliance.
"""
from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
PROJECTS_DIR = ASSETS_DIR / "projects"
SECTIONS_DIR = ASSETS_DIR / "sections"
CONTACT_DIR = ASSETS_DIR / "contact"
GENERATED_DIR = ASSETS_DIR / "generated"

for directory in (ASSETS_DIR, PROJECTS_DIR, SECTIONS_DIR, CONTACT_DIR, GENERATED_DIR):
    directory.mkdir(parents=True, exist_ok=True)

# OBSIDIAN INTELLIGENCE Palette
OBSIDIAN = "#08090B"
SURFACE = "#0D0F13"
ELEVATED = "#111318"
GRAPHITE = "#15171C"
RULE_MID = "#232832"
STEEL = "#63748A"
STEEL_LIGHT = "#8392A6"
SILVER = "#A6ADB8"
PLATINUM = "#E8EBF0"

SANS = "'Inter', 'Helvetica Neue', 'Segoe UI', -apple-system, BlinkMacSystemFont, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', Menlo, monospace"

REDUCED_MOTION_CSS = """
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation: none !important;
        transition: none !important;
      }
    }
"""


def write_and_validate_svg(path: Path, content: str) -> None:
    """Parse XML to guarantee validity and write UTF-8 SVG."""
    ET.fromstring(content.encode("utf-8"))
    path.write_text(content, encoding="utf-8")
    print(f"[OK] {path.relative_to(REPO_ROOT)} ({path.stat().st_size / 1024.0:.1f} KB)")


def film_grain_pattern(pid: str) -> str:
    """Subtle monochrome silver-halide stipple grain."""
    pts = [
        (4, 5, 0.04), (19, 11, 0.03), (33, 4, 0.045), (47, 17, 0.03),
        (9, 27, 0.035), (25, 34, 0.045), (41, 29, 0.03), (52, 44, 0.04),
        (14, 49, 0.03), (36, 53, 0.035), (6, 41, 0.03), (29, 21, 0.04),
    ]
    dots = "".join(
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PLATINUM}" fill-opacity="{op}"/>'
        for x, y, op in pts
    )
    return f'<pattern id="{pid}" width="56" height="56" patternUnits="userSpaceOnUse">{dots}</pattern>'


def wireframe_sphere(cx: float, cy: float, r: float, dur: float = 10.0, orbit: bool = True) -> str:
    """Slowly rotating 3D orthographic wireframe sphere (seamless 8-12s loop)."""
    lats = []
    for deg in (-60, -30, 0, 30, 60):
        rad = math.radians(deg)
        ly = cy + r * math.sin(rad)
        lr = r * math.cos(rad)
        lats.append(
            f'<ellipse cx="{cx}" cy="{ly:.1f}" rx="{lr:.1f}" ry="{lr * 0.22:.1f}" '
            f'fill="none" stroke="{STEEL}" stroke-width="0.65" stroke-opacity="0.45"/>'
        )

    meridians = []
    for i in range(6):
        begin = -(i / 6.0) * dur
        meridians.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r:.1f}" ry="{r:.1f}" fill="none" '
            f'stroke="{SILVER}" stroke-width="0.75" stroke-opacity="0.52">'
            f'<animate attributeName="rx" values="{r:.1f};1.2;{r:.1f}" dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'</ellipse>'
        )

    orbit_svg = ""
    if orbit:
        rx_o = r * 1.36
        ry_o = r * 0.36
        orbit_svg = f"""
      <g transform="rotate(-21 {cx} {cy})">
        <ellipse cx="{cx}" cy="{cy}" rx="{rx_o:.1f}" ry="{ry_o:.1f}" fill="none" stroke="{STEEL}" stroke-width="0.8" stroke-dasharray="3 5"/>
        <circle r="2.3" fill="{PLATINUM}">
          <animateMotion dur="{dur:.1f}s" repeatCount="indefinite"
            path="M {cx - rx_o:.1f} {cy} A {rx_o:.1f} {ry_o:.1f} 0 1 1 {cx + rx_o:.1f} {cy} A {rx_o:.1f} {ry_o:.1f} 0 1 1 {cx - rx_o:.1f} {cy}"/>
        </circle>
      </g>"""

    return f"""
    <g>
      <circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{SILVER}" stroke-width="0.9" stroke-opacity="0.68"/>
      {"".join(lats)}
      {"".join(meridians)}
      {orbit_svg}
    </g>"""


def build_hero_svg() -> str:
    """
    1200x450 Master Hero Banner — Selected Design Variation 01:
    OBSIDIAN — MONOCHROME ANONYMOUS (refined after live browser review).
    """
    particles = []
    p_specs = [
        (748, 96, 1.3, 9.0),
        (792, 168, 1.0, 11.0),
        (842, 332, 1.2, 8.5),
        (1078, 112, 1.4, 10.0),
        (1124, 248, 1.1, 9.5),
        (1046, 352, 1.3, 11.5),
        (902, 106, 1.0, 10.5),
    ]
    for px, py, pr, pdur in p_specs:
        particles.append(
            f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{SILVER}" fill-opacity="0.5">'
            f'<animate attributeName="cy" values="{py};{py - 14};{py}" dur="{pdur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="fill-opacity" values="0.18;0.72;0.18" dur="{pdur}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Abstract encrypted monochrome data tick-pattern along top of right chamber
    cipher_bars = []
    widths = [2, 1, 3, 1, 2, 1, 1, 3, 2, 1, 2, 3, 1, 1, 2, 1, 3, 2]
    bx = 1044
    for idx, w in enumerate(widths):
        op = 0.55 if idx % 3 == 0 else 0.25
        cipher_bars.append(f'<rect x="{bx}" y="84" width="{w}" height="10" fill="{SILVER}" fill-opacity="{op}"/>')
        bx += w + 3

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="1200" height="450" role="img" aria-label="Mohammed Nayef Siddique — Cybersecurity, Security Engineering, Applied Research">
  <title>MOHAMMED NAYEF SIDDIQUE — Cybersecurity · Security Engineering · Applied Research</title>
  <defs>
    {film_grain_pattern("heroGrain")}
    <radialGradient id="atmoLight" cx="78%" cy="46%" r="44%">
      <stop offset="0%" stop-color="{SILVER}" stop-opacity="0.15"/>
      <stop offset="50%" stop-color="{GRAPHITE}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{OBSIDIAN}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rimStroke" x1="0%" y1="0%" x2="100%" y2="95%">
      <stop offset="0%" stop-color="{PLATINUM}" stop-opacity="0.72"/>
      <stop offset="48%" stop-color="{SILVER}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{STEEL}" stop-opacity="0.12"/>
    </linearGradient>
    <linearGradient id="silhouetteBody" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#0E0E0E"/>
      <stop offset="65%" stop-color="#080808"/>
      <stop offset="100%" stop-color="{OBSIDIAN}"/>
    </linearGradient>
  </defs>

  <style>
    @keyframes gentleFade {{
      0%, 100% {{ opacity: 0.92; }}
      50% {{ opacity: 1; }}
    }}
    .title-breath {{ opacity: 1; animation: gentleFade 9s ease-in-out infinite; }}
    {REDUCED_MOTION_CSS}
  </style>

  <!-- Deep Obsidian Canvas & Chiaroscuro Rim Spotlight -->
  <rect width="1200" height="450" fill="{OBSIDIAN}"/>
  <rect width="1200" height="450" fill="url(#atmoLight)"/>

  <!-- Swiss Architectural Hairline Grid -->
  <rect x="24" y="24" width="1152" height="402" fill="none" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="24" y1="64" x2="1176" y2="64" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="726" y1="64" x2="726" y2="426" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="24" y1="370" x2="726" y2="370" stroke="{GRAPHITE}" stroke-width="1"/>

  <!-- Precision Corner Crosshairs -->
  <g stroke="{STEEL}" stroke-width="0.9">
    <path d="M 24 34 L 24 24 L 34 24"/>
    <path d="M 1166 24 L 1176 24 L 1176 34"/>
    <path d="M 24 416 L 24 426 L 34 426"/>
    <path d="M 1166 426 L 1176 426 L 1176 416"/>
  </g>

  <!-- Editorial Masthead Bar -->
  <text x="54" y="49" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="11" letter-spacing="2.8">OBSIDIAN  //  RESEARCH &amp; SECURITY ENGINEERING MONOGRAPH</text>
  <text x="1146" y="49" text-anchor="end" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="11" letter-spacing="2.2">EDITION · 2026</text>

  <!-- Right Chamber: Obscured Anonymous Chiaroscuro Silhouette + 3D Wireframe Geometry -->
  <g>
    <!-- Sculpted Tailored Coat / High-Collar Anonymous Silhouette with Chiaroscuro Rim Highlight -->
    <path d="M 814 425 C 822 350, 864 316, 914 302 L 922 282 C 906 266, 900 240, 902 212 C 904 170, 926 144, 954 144 C 982 144, 1004 170, 1006 212 C 1008 240, 1002 266, 986 282 L 994 302 C 1044 316, 1086 350, 1094 425 Z"
          fill="url(#silhouetteBody)" stroke="url(#rimStroke)" stroke-width="1.25"/>
    <!-- Subtle Inner Collar Architecture -->
    <path d="M 914 302 L 954 348 L 994 302" fill="none" stroke="{STEEL}" stroke-width="0.75" stroke-opacity="0.45"/>

    <!-- Obscured Optical Horizon Plane across Visor/Eye Axis -->
    <rect x="884" y="198" width="140" height="18" fill="{OBSIDIAN}" fill-opacity="0.94"/>
    <line x1="866" y1="207" x2="1042" y2="207" stroke="{SILVER}" stroke-width="0.8" stroke-opacity="0.55">
      <animate attributeName="stroke-opacity" values="0.22;0.70;0.22" dur="8s" repeatCount="indefinite"/>
    </line>

    <!-- Subtle Radar Scanning Arc & Orthographic 3D Wireframe Sphere -->
    <g>
      <circle cx="954" cy="222" r="126" fill="none" stroke="{GRAPHITE}" stroke-width="0.9" stroke-dasharray="2 6"/>
      <path d="M 954 222 L 954 96 A 126 126 0 0 1 1062 158 Z" fill="{STEEL}" fill-opacity="0.09">
        <animateTransform attributeName="transform" type="rotate" from="0 954 222" to="360 954 222" dur="12s" repeatCount="indefinite"/>
      </path>
    </g>
    {wireframe_sphere(954, 222, 102, 10.0, orbit=True)}

    <!-- Subtle Horizontal Laser Scanning Plane across Right Chamber (11s seamless loop) -->
    <line x1="744" y1="120" x2="1158" y2="120" stroke="{PLATINUM}" stroke-width="0.55" stroke-opacity="0.26">
      <animate attributeName="y1" values="104;356;104" dur="11s" repeatCount="indefinite"/>
      <animate attributeName="y2" values="104;356;104" dur="11s" repeatCount="indefinite"/>
    </line>

    <!-- Monochrome Particle Field -->
    {"".join(particles)}

    <!-- Abstract Encrypted Pattern & Axis Metadata -->
    <text x="752" y="93" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="1.8">ML-KEM · FIPS 203</text>
    {"".join(cipher_bars)}
    <text x="752" y="404" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="1.8">SILENT INTELLIGENCE  //  VERIFIED SYSTEMS</text>
  </g>

  <!-- Left Chamber: Asymmetric Swiss Editorial Identity -->
  <g>
    <text x="54" y="114" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="11" letter-spacing="3.0">00  —  IDENTITY</text>

    <g class="title-breath">
      <text x="52" y="182" fill="{PLATINUM}" font-family="{SANS}" font-size="38" font-weight="300" letter-spacing="4.6">MOHAMMED</text>
      <text x="52" y="234" fill="{PLATINUM}" font-family="{SANS}" font-size="42" font-weight="700" letter-spacing="3.2">NAYEF SIDDIQUE</text>
    </g>

    <!-- Animated Precision Silver Hairline -->
    <line x1="54" y1="262" x2="148" y2="262" stroke="{PLATINUM}" stroke-width="1.2">
      <animate attributeName="x2" values="112;196;112" dur="9s" repeatCount="indefinite"/>
    </line>

    <text x="54" y="296" fill="{SILVER}" font-family="{SANS}" font-size="15.5" font-weight="400" letter-spacing="2.2">
      Cybersecurity  ·  Security Engineering  ·  Applied Research
    </text>

    <text x="54" y="330" fill="{STEEL_LIGHT}" font-family="{SANS}" font-size="12.5" letter-spacing="0.3">
      Designing stateful cyber-deception architectures, safety-gated cloud &amp; SIEM systems, and post-quantum benchmarks.
    </text>

    <!-- Bottom Three-Pillar Swiss Index -->
    <text x="54" y="403" fill="{SILVER}" font-family="{MONO}" font-size="10.5" letter-spacing="1.6">
      <tspan fill="{STEEL_LIGHT}">01</tspan> CYBER DECEPTION
    </text>
    <text x="272" y="403" fill="{SILVER}" font-family="{MONO}" font-size="10.5" letter-spacing="1.6">
      <tspan fill="{STEEL_LIGHT}">02</tspan> CLOUD &amp; SOC SYSTEMS
    </text>
    <text x="506" y="403" fill="{SILVER}" font-family="{MONO}" font-size="10.5" letter-spacing="1.6">
      <tspan fill="{STEEL_LIGHT}">03</tspan> APPLIED CRYPTOGRAPHY
    </text>
  </g>

  <!-- Silver-Halide Film Grain Finish -->
  <rect width="1200" height="450" fill="url(#heroGrain)" pointer-events="none"/>
</svg>"""


def build_section_rule_svg(index_num: str, title: str, right_caption: str) -> str:
    """1200x56 Asymmetric Swiss Editorial Section Header with subtle gliding monochrome particle."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 56" width="1200" height="56" role="img" aria-label="{escape(index_num)} — {escape(title)}">
  <title>{escape(index_num)} — {escape(title)}</title>
  <rect width="1200" height="56" fill="{OBSIDIAN}"/>
  <line x1="24" y1="10" x2="1176" y2="10" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="24" y1="54" x2="1176" y2="54" stroke="{GRAPHITE}" stroke-width="1"/>
  <!-- Subtle monochrome gliding indicator along top hairline (10s seamless loop) -->
  <line x1="24" y1="10" x2="96" y2="10" stroke="{SILVER}" stroke-width="1.1" stroke-opacity="0.7">
    <animate attributeName="x1" values="24;1104;24" dur="12s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="96;1176;96" dur="12s" repeatCount="indefinite"/>
  </line>
  <text x="36" y="38" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="12" letter-spacing="2.2">{escape(index_num)}</text>
  <line x1="88" y1="22" x2="88" y2="44" stroke="{RULE_MID}" stroke-width="1"/>
  <text x="108" y="38" fill="{PLATINUM}" font-family="{SANS}" font-size="14" font-weight="600" letter-spacing="3.0">{escape(title)}</text>
  <text x="1164" y="37" text-anchor="end" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10.5" letter-spacing="1.8">{escape(right_caption)}</text>
</svg>"""


def build_minimal_terminal_svg() -> str:
    """
    1200x360 Minimal Monochrome Terminal Sequence (12s seamless loop).
    Zero RGB window buttons, zero neon green — pure architectural monochrome console.
    Base opacity is 1 so reduced-motion users see the complete static dossier.
    """
    lines = [
        (2, "m1", 82, f'<tspan fill="{STEEL_LIGHT}">$</tspan> <tspan fill="{PLATINUM}">identity --profile</tspan>'),
        (6, "m2", 106, f'<tspan fill="{SILVER}">Mohammed Nayef Siddique</tspan>  <tspan fill="{STEEL_LIGHT}">·  B.E. Computer Science &amp; Engineering (IoT)  ·  Chair, IEEE-CS Student Branch</tspan>'),

        (14, "m3", 142, f'<tspan fill="{STEEL_LIGHT}">$</tspan> <tspan fill="{PLATINUM}">domains --active</tspan>'),
        (18, "m4", 166, f'<tspan fill="{SILVER}">Adaptive Cyber Deception (CMARL)  ·  Cloud &amp; SIEM Detection (MITRE ATT&amp;CK / OCSF)  ·  AI &amp; Voice Security  ·  Post-Quantum KEM</tspan>'),

        (26, "m5", 202, f'<tspan fill="{STEEL_LIGHT}">$</tspan> <tspan fill="{PLATINUM}">verify --empirical-ledger</tspan>'),
        (30, "m6", 226, f'<tspan fill="{PLATINUM}">PRAETOR</tspan><tspan fill="{STEEL_LIGHT}"> ............ </tspan><tspan fill="{SILVER}">122.83s mean attacker dwell (7.17x static baseline)  ·  68.35 intel points</tspan>'),
        (34, "m7", 248, f'<tspan fill="{PLATINUM}">CLOUDSENTINEL</tspan><tspan fill="{STEEL_LIGHT}"> ...... </tspan><tspan fill="{SILVER}">17 AWS rules across 5 services  ·  3-tier safety gate  ·  72/72 pytest</tspan>'),
        (38, "m8", 270, f'<tspan fill="{PLATINUM}">CYBER RANGE</tspan><tspan fill="{STEEL_LIGHT}"> ........ </tspan><tspan fill="{SILVER}">36 assets across 6 enclaves  ·  0.915 micro-F1  ·  0.0057% false-positive rate</tspan>'),
        (42, "m9", 292, f'<tspan fill="{PLATINUM}">VOXGUARD / PQC</tspan><tspan fill="{STEEL_LIGHT}"> ..... </tspan><tspan fill="{SILVER}">0.9310 degraded ROC-AUC (ASVspoof 2019)  ·  NIST FIPS 203 ML-KEM study</tspan>'),
    ]

    css_rules = []
    svg_rows = []
    for pct, cls, y, markup in lines:
        p0 = max(0, pct - 1)
        css_rules.append(
            f"@keyframes kf_{cls} {{ 0%, {p0}% {{ opacity: 0; }} {pct}%, 94% {{ opacity: 1; }} 98%, 100% {{ opacity: 0; }} }}\n"
            f"    .{cls} {{ opacity: 1; animation: kf_{cls} 12s linear infinite; }}"
        )
        svg_rows.append(f'    <text x="52" y="{y}" class="{cls}" font-family="{MONO}" font-size="12.5">{markup}</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 356" width="1200" height="356" role="img" aria-label="Minimal Monochrome Verification Console">
  <title>Professional Identity &amp; Empirical Verification Console</title>
  <style>
    {chr(10).join(css_rules)}
    @keyframes kf_end {{ 0%, 43% {{ opacity: 0; }} 45%, 94% {{ opacity: 1; }} 98%, 100% {{ opacity: 0; }} }}
    @keyframes curPulse {{ 0%, 49% {{ opacity: 0.9; }} 50%, 100% {{ opacity: 0.15; }} }}
    .m_end {{ opacity: 1; animation: kf_end 12s linear infinite; }}
    .m_cur {{ animation: curPulse 1.2s steps(1) infinite; }}
    {REDUCED_MOTION_CSS}
  </style>

  <rect width="1200" height="356" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="340" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="24" y1="44" x2="1176" y2="44" stroke="{GRAPHITE}" stroke-width="1"/>

  <!-- Pure Monochrome Architectural Window Indicators (Zero RGB) -->
  <rect x="44" y="22" width="7" height="7" fill="none" stroke="{STEEL}" stroke-width="1"/>
  <rect x="58" y="22" width="7" height="7" fill="none" stroke="{STEEL}" stroke-width="1"/>
  <rect x="72" y="22" width="7" height="7" fill="{SILVER}"/>
  <text x="600" y="30" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10.5" letter-spacing="2.0">CONSOLE  //  NAYEF-SIDDIQUE-ENG</text>
  <text x="1154" y="30" text-anchor="end" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="1.5">READ-ONLY BRIEF</text>

  <g>
{chr(10).join(svg_rows)}
    <text x="52" y="324" class="m_end" font-family="{MONO}" font-size="12.5">
      <tspan fill="{STEEL_LIGHT}">$</tspan> <tspan fill="{PLATINUM}" class="m_cur">&#9646;</tspan>
    </text>
  </g>
</svg>"""


def generate_monochrome_terminal_gif(out_path: Path) -> None:
    """
    Generate an optimized monochrome GIF matching terminal/obsidian-brief.tape
    using Pillow (pure greyscale palette: #050505, #171717, #737373, #C0C0C0, #F5F5F5).
    """
    width, height = 960, 340
    obsidian = (5, 5, 5)
    surface = (10, 10, 10)
    graphite = (23, 23, 23)
    steel = (128, 128, 128)
    silver = (192, 192, 192)
    platinum = (245, 245, 245)

    font = None
    for candidate in ("consola.ttf", "CascadiaMono.ttf", "lucon.ttf", "cour.ttf"):
        try:
            font = ImageFont.truetype(candidate, 13)
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default()

    steps = [
        ("cmd", "identity --profile"),
        ("out", [
            (platinum, "Mohammed Nayef Siddique  |  Security Engineering & Applied Research"),
            (silver,   "B.E. Computer Science & Engineering (IoT)  |  Chair, IEEE-CS Branch"),
        ]),
        ("cmd", "domains --active"),
        ("out", [
            (silver, "Cyber Deception (CMARL) · Cloud & SIEM (ATT&CK / OCSF) · AI & PQC"),
        ]),
        ("cmd", "verify --empirical-ledger"),
        ("out", [
            (silver, "PRAETOR        122.83s mean dwell (7.17x static) · 68.35 intel pts"),
            (silver, "CLOUDSENTINEL  17 AWS rules across 5 services · 72/72 pytest"),
            (silver, "CYBER RANGE    36 assets (6 enclaves) · 0.915 F1 · 0.0057% FPR"),
            (silver, "VOXGUARD / PQC 0.9310 degraded ROC-AUC · NIST FIPS 203 ML-KEM"),
        ]),
    ]

    def base() -> tuple[Image.Image, ImageDraw.ImageDraw]:
        img = Image.new("RGB", (width, height), obsidian)
        d = ImageDraw.Draw(img)
        d.rectangle([12, 10, width - 13, height - 11], fill=surface, outline=graphite, width=1)
        d.line([12, 40, width - 13, 40], fill=graphite, width=1)
        d.rectangle([28, 22, 34, 28], outline=steel, width=1)
        d.rectangle([42, 22, 48, 28], fill=silver)
        d.text((350, 18), "CONSOLE // SILENT INTELLIGENCE", fill=steel, font=font)
        return img, d

    frames: list[Image.Image] = []
    durations: list[int] = []
    history: list[tuple[str, object]] = []

    def render_state(d: ImageDraw.ImageDraw, typing_cmd: str | None = None, cursor: bool = True) -> None:
        y = 56
        for kind, val in history:
            if kind == "cmd":
                d.text((32, y), "$ ", fill=steel, font=font)
                d.text((48, y), str(val), fill=platinum, font=font)
                y += 22
            else:
                col, txt = val
                d.text((32, y), txt, fill=col, font=font)
                y += 20
        if typing_cmd is not None:
            d.text((32, y), "$ ", fill=steel, font=font)
            d.text((48, y), typing_cmd, fill=platinum, font=font)
            if cursor:
                cx = 48 + len(typing_cmd) * 7 + 3
                d.rectangle([cx, y + 2, cx + 6, y + 14], fill=platinum)

    for kind, val in steps:
        if kind == "cmd":
            cmd_s = str(val)
            idxs = list(range(0, len(cmd_s) + 1, 3))
            if idxs[-1] != len(cmd_s):
                idxs.append(len(cmd_s))
            for i in idxs:
                img, d = base()
                render_state(d, typing_cmd=cmd_s[:i], cursor=True)
                frames.append(img.convert("L").convert("P", palette=Image.Palette.ADAPTIVE, colors=16))
                durations.append(85)
            history.append(("cmd", cmd_s))
        else:
            for col, txt in val:
                history.append(("out", (col, txt)))
            img, d = base()
            render_state(d, typing_cmd="", cursor=True)
            frames.append(img.convert("L").convert("P", palette=Image.Palette.ADAPTIVE, colors=16))
            durations.append(600)

    for b in range(6):
        img, d = base()
        render_state(d, typing_cmd="", cursor=(b % 2 == 0))
        frames.append(img.convert("L").convert("P", palette=Image.Palette.ADAPTIVE, colors=16))
        durations.append(650)

    frames[0].save(
        out_path,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    print(f"[OK] {out_path.relative_to(REPO_ROOT)} ({out_path.stat().st_size / 1024.0:.1f} KB, pure greyscale GIF)")


def monograph_project_plate(
    *,
    index_str: str,
    domain: str,
    title: str,
    thesis: str,
    metrics: list[str],
    tags: list[str],
    status_note: str,
    visual_caption: str,
    motion_svg: str,
) -> str:
    """
    1200x248 Panoramic Asymmetric Swiss Monograph Entry:
      - Col 1 (x=24..96): Index numeral & vertical hairline
      - Col 2 (x=96..748): Editorial title, architectural thesis, 3 verified metrics, minimal stack tags
      - Col 3 (x=748..1176): Bespoke 8-12s monochrome motion graphic viewport (428x232)
    """
    assert len(thesis) <= 84, f"Thesis too long ({len(thesis)}): {thesis}"
    metric_rows = []
    for idx, m in enumerate(metrics[:3]):
        assert len(m) <= 82, f"Metric too long ({len(m)}) in {title}: {m}"
        my = 136 + idx * 22
        metric_rows.append(
            f'<text x="118" y="{my}" fill="{SILVER}" font-family="{MONO}" font-size="11.2">'
            f'<tspan fill="{STEEL_LIGHT}">—</tspan>  {escape(m)}</text>'
        )

    tag_pills = []
    tx = 118.0
    for tag in tags[:5]:
        tw = len(tag) * 7.0 + 18.0
        if tx + tw > 732:
            break
        tag_pills.append(
            f'<rect x="{tx:.1f}" y="204" width="{tw:.1f}" height="22" fill="{OBSIDIAN}" stroke="{RULE_MID}" stroke-width="0.9"/>'
            f'<text x="{tx + tw/2:.1f}" y="218.5" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9.8" letter-spacing="0.8">{escape(tag)}</text>'
        )
        tx += tw + 8.0

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 248" width="1200" height="248" role="img" aria-label="{escape(index_str)} {escape(title)} — {escape(domain)}">
  <title>{escape(title)} — {escape(domain)}</title>
  <style>
    @keyframes softNode {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 0.95; }} }}
    .s-node {{ animation: softNode 7s ease-in-out infinite; }}
    {REDUCED_MOTION_CSS}
  </style>

  <rect width="1200" height="248" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="232" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="94" y1="8" x2="94" y2="240" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="748" y1="8" x2="748" y2="240" stroke="{GRAPHITE}" stroke-width="1"/>

  <!-- Column 1: Swiss Index Numeral -->
  <text x="59" y="52" text-anchor="middle" fill="{PLATINUM}" font-family="{SANS}" font-size="22" font-weight="300" letter-spacing="1.5">{escape(index_str)}</text>
  <line x1="46" y1="68" x2="72" y2="68" stroke="{RULE_MID}" stroke-width="1"/>
  <text x="59" y="218" text-anchor="middle" fill="{STEEL}" font-family="{MONO}" font-size="9.5" letter-spacing="1.2">SPEC</text>

  <!-- Column 2: Editorial Monograph Narrative & Verified Evidence -->
  <text x="118" y="36" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2.2">{escape(domain)}</text>
  <text x="728" y="36" text-anchor="end" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9.5" letter-spacing="1.6">{escape(status_note)}</text>

  <text x="118" y="70" fill="{PLATINUM}" font-family="{SANS}" font-size="24" font-weight="600" letter-spacing="1.2">{escape(title)}</text>
  <text x="118" y="96" fill="{SILVER}" font-family="{SANS}" font-size="13" letter-spacing="0.2">{escape(thesis)}</text>
  <line x1="118" y1="112" x2="728" y2="112" stroke="{GRAPHITE}" stroke-width="1"/>

  {"".join(metric_rows)}
  {"".join(tag_pills)}

  <!-- Column 3: Bespoke Monochrome Motion Graphic Chamber (origin 748, 8 -> 428x232) -->
  <g transform="translate(748, 8)">
    <rect x="1" y="1" width="426" height="230" fill="#070707"/>
    <text x="18" y="24" fill="{STEEL}" font-family="{MONO}" font-size="9" letter-spacing="1.8">{escape(visual_caption)}</text>
    {motion_svg}
  </g>
</svg>"""


def build_project_plates() -> dict[str, str]:
    plates: dict[str, str] = {}

    # 01 // PRAETOR — Abstract Network Deception Topology & Markov Ring (9s loop)
    praetor_motion = f"""
    <!-- Isolated Production Core (Untouched) -->
    <circle cx="88" cy="80" r="20" fill="none" stroke="{RULE_MID}" stroke-width="1" stroke-dasharray="2 3"/>
    <circle cx="88" cy="80" r="3" fill="{STEEL}"/>
    <text x="88" y="114" text-anchor="middle" fill="{STEEL}" font-family="{MONO}" font-size="8.5" letter-spacing="1">CORE · ISOLATED</text>

    <!-- Deflection Gate -->
    <circle cx="164" cy="134" r="5" fill="{OBSIDIAN}" stroke="{SILVER}" stroke-width="1.1"/>
    <line x1="40" y1="134" x2="164" y2="134" stroke="{STEEL}" stroke-width="0.8"/>
    <path d="M 164 134 C 204 134, 212 124, 246 124" fill="none" stroke="{SILVER}" stroke-width="0.9"/>

    <!-- Adaptive CMARL 4-State Deception Lattice -->
    <circle cx="314" cy="124" r="66" fill="none" stroke="{GRAPHITE}" stroke-width="1"/>
    <circle cx="314" cy="124" r="44" fill="none" stroke="{STEEL}" stroke-width="0.8" stroke-opacity="0.55"/>
    <polygon points="314,80 358,124 314,168 270,124" fill="none" stroke="{SILVER}" stroke-width="0.8" stroke-opacity="0.5"/>
    <circle cx="314" cy="80" r="3.2" fill="{PLATINUM}" class="s-node"/>
    <circle cx="358" cy="124" r="3.2" fill="{SILVER}"/>
    <circle cx="314" cy="168" r="3.2" fill="{PLATINUM}" class="s-node"/>
    <circle cx="270" cy="124" r="3.2" fill="{SILVER}"/>

    <!-- Seamless 9s Probe Deflection & Containment Particle -->
    <circle r="2.6" fill="{PLATINUM}">
      <animateMotion dur="9s" repeatCount="indefinite"
        path="M 40 134 L 164 134 L 270 124 L 314 80 L 358 124 L 314 168 L 270 124 L 314 80"/>
    </circle>
    <text x="314" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">CMARL DWELL · 122.83s (7.17x)</text>
    """
    plates["plate-01-praetor.svg"] = monograph_project_plate(
        index_str="01",
        domain="ADAPTIVE CYBER DECEPTION  ·  REINFORCEMENT LEARNING",
        title="PRAETOR",
        thesis="Stateful multi-protocol honeypot optimizing containment via CMARL Q-learning.",
        metrics=[
            "122.83s mean dwell (95% CI: 111.43–134.22s) vs 17.12s static baseline",
            "68.35 mean threat-intel points captured (69.57% ablation drop without RL)",
            "Ensemble classifier: XGBoost, Random Forest & Isolation Forest (90.1% prec.)",
        ],
        tags=["Python", "FastAPI", "CMARL Q-Learning", "XGBoost", "Docker"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL TOPOLOGY // DECEPTION ROUTING",
        motion_svg=praetor_motion,
    )

    # 02 // CLOUDSENTINEL — Subtle Laser-Scanning Cloud Strata & 3-Tier Safety Prism (10s loop)
    strata = []
    for idx, lbl in enumerate(["S3", "IAM", "EC2", "CTRAIL", "LAMBDA"]):
        sx = 44 + idx * 52
        strata.append(
            f'<rect x="{sx}" y="68" width="40" height="84" fill="{OBSIDIAN}" stroke="{RULE_MID}" stroke-width="0.9"/>'
            f'<line x1="{sx+8}" y1="92" x2="{sx+32}" y2="92" stroke="{STEEL}" stroke-width="0.8"/>'
            f'<line x1="{sx+8}" y1="108" x2="{sx+26}" y2="108" stroke="{GRAPHITE}" stroke-width="1.2"/>'
            f'<text x="{sx+20}" y="138" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="8.2">{lbl}</text>'
        )

    cloud_motion = f"""
    {"".join(strata)}
    <!-- Slow Vertical Laser-Scanning Audit Beam (10s seamless oscillation) -->
    <g>
      <line x1="44" y1="56" x2="44" y2="164" stroke="{PLATINUM}" stroke-width="1.1" stroke-opacity="0.85"/>
      <rect x="38" y="56" width="12" height="108" fill="{SILVER}" fill-opacity="0.08"/>
      <animateTransform attributeName="transform" type="translate" values="0,0; 248,0; 0,0" dur="10s" repeatCount="indefinite"/>
    </g>

    <!-- 3-Tier Safety Gate Column -->
    <line x1="302" y1="110" x2="328" y2="110" stroke="{STEEL}" stroke-width="0.9"/>
    <rect x="328" y="68" width="76" height="84" fill="{OBSIDIAN}" stroke="{SILVER}" stroke-width="0.9"/>
    <text x="366" y="88" text-anchor="middle" fill="{PLATINUM}" font-family="{MONO}" font-size="8.2">AUTO</text>
    <line x1="336" y1="98" x2="396" y2="98" stroke="{GRAPHITE}"/>
    <text x="366" y="114" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="8.2">APPROVAL</text>
    <line x1="336" y1="124" x2="396" y2="124" stroke="{GRAPHITE}"/>
    <text x="366" y="140" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8.2">MANUAL</text>

    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">17 AWS RULES  ·  SNAPSHOT ROLLBACK  ·  72 TESTS</text>
    """
    plates["plate-02-cloudsentinel.svg"] = monograph_project_plate(
        index_str="02",
        domain="CLOUD SECURITY POSTURE  ·  SAFETY-GATED REMEDIATION",
        title="CLOUDSENTINEL",
        thesis="Defense-in-depth AWS security scanner with human-gated remediation and rollback.",
        metrics=[
            "17 boto3 detection rules spanning Amazon S3, IAM, EC2, CloudTrail & AWS Lambda",
            "Authoritative 3-tier safety gate (AUTO_ALLOWED, APPROVAL_REQUIRED, NEVER_AUTO)",
            "PBKDF2-SHA256 (100k iters), Double-Submit CSRF sessions & 72 passing pytest tests",
        ],
        tags=["Python", "FastAPI", "AWS boto3", "React 19", "Pytest (72)"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL SCANNER // 5-SERVICE AUDIT PLANE",
        motion_svg=cloud_motion,
    )

    # 03 // SIEM AI GUARDIAN — Animated Orbital Correlation Diagram (11s loop)
    siem_motion = f"""
    <!-- Concentric Correlation Orbits -->
    <circle cx="220" cy="122" r="68" fill="none" stroke="{RULE_MID}" stroke-width="0.9"/>
    <circle cx="220" cy="122" r="46" fill="none" stroke="{STEEL}" stroke-width="0.8" stroke-dasharray="3 4"/>
    <circle cx="220" cy="122" r="24" fill="none" stroke="{SILVER}" stroke-width="0.9"/>
    <circle cx="220" cy="122" r="4" fill="{PLATINUM}" class="s-node"/>

    <!-- Orbiting Event Telemetry Nodes (11s & 8s seamless loops) -->
    <g>
      <circle cx="220" cy="54" r="2.8" fill="{SILVER}"/>
      <circle cx="220" cy="190" r="2.4" fill="{STEEL_LIGHT}"/>
      <animateTransform attributeName="transform" type="rotate" from="0 220 122" to="360 220 122" dur="11s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="266" cy="122" r="2.8" fill="{PLATINUM}"/>
      <line x1="220" y1="122" x2="266" y2="122" stroke="{SILVER}" stroke-width="0.6" stroke-opacity="0.45"/>
      <animateTransform attributeName="transform" type="rotate" from="360 220 122" to="0 220 122" dur="8.5s" repeatCount="indefinite"/>
    </g>

    <!-- Minimal ATT&CK Technique Index -->
    <g fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8.2">
      <text x="26" y="76">T1110</text>
      <text x="26" y="102">T1046</text>
      <text x="26" y="128">T1071</text>
      <text x="26" y="154">T1078</text>
      <text x="26" y="180" fill="{PLATINUM}">T1068</text>
      <line x1="64" y1="124" x2="152" y2="122" stroke="{RULE_MID}" stroke-width="0.8"/>
    </g>
    <text x="342" y="120" fill="{SILVER}" font-family="{MONO}" font-size="8.5">CORRELATED</text>
    <text x="342" y="134" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8.2">LLM TRIAGE</text>
    <line x1="288" y1="122" x2="334" y2="122" stroke="{SILVER}" stroke-width="0.8"/>
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">1,000-EVENT BULK INGEST  ·  5 ATT&amp;CK RULES</text>
    """
    plates["plate-03-siem.svg"] = monograph_project_plate(
        index_str="03",
        domain="SECURITY OPERATIONS  ·  EVENT CORRELATION & TRIAGE",
        title="SIEM AI GUARDIAN",
        thesis="High-throughput event ingestion, MITRE ATT&CK rule correlation & incident triage.",
        metrics=[
            "Single & 1,000-event bulk JSON log ingestion via FastAPI & Async SQLAlchemy",
            "5 ATT&CK rules: Brute Force, Port Scan, C2 Match, After-Hours & PrivEsc",
            "Tenant-scoped bearer authentication, human-approved playbooks & LLM analysis",
        ],
        tags=["FastAPI", "Async SQLAlchemy", "React", "MITRE ATT&CK", "JWT Auth"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL ORBITAL // EVENT CORRELATION",
        motion_svg=siem_motion,
    )

    # 04 // QUANTUM WATCH — 3D Wireframe Sphere & Lattice Geometry (10s loop, Privacy-Protected!)
    lattice_pts = []
    for gx in range(4):
        for gy in range(3):
            lx = 42 + gx * 28
            ly = 86 + gy * 28
            lattice_pts.append(f'<circle cx="{lx}" cy="{ly}" r="1.8" fill="{STEEL_LIGHT}"/>')

    pqc_motion = f"""
    <!-- Left Module-Lattice Point Array -->
    <path d="M 42 86 L 126 86 M 42 114 L 126 114 M 42 142 L 126 142 M 42 86 L 42 142 M 70 86 L 70 142 M 98 86 L 98 142 M 126 86 L 126 142"
          stroke="{GRAPHITE}" stroke-width="0.9"/>
    {"".join(lattice_pts)}
    <text x="84" y="168" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8.2">LATTICE KEM</text>

    <!-- Right Rotating 3D Wireframe Key-Encapsulation Sphere -->
    {wireframe_sphere(292, 118, 56, 10.0, orbit=True)}

    <line x1="138" y1="114" x2="216" y2="114" stroke="{STEEL}" stroke-width="0.8" stroke-dasharray="2 3"/>
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">X25519 (32 B)  vs  FIPS 203 ML-KEM (1,184–1,568 B)</text>
    """
    plates["plate-04-quantum-watch.svg"] = monograph_project_plate(
        index_str="04",
        domain="APPLIED CRYPTOGRAPHY  ·  POST-QUANTUM KEY ESTABLISHMENT",
        title="QUANTUM WATCH",
        thesis="Reproducible evaluation framework for post-quantum KEMs in constrained IoT.",
        metrics=[
            "Evaluates classical X25519 vs NIST FIPS 203 ML-KEM-768/1024 & X25519MLKEM768",
            "Instruments pyca/cryptography & OpenSSL 3.5+ with isolated L1/L2 timing",
            "Undergraduate study (Dec 2026–Mar 2027); provisional pending supervisor review",
        ],
        tags=["Python 3.11+", "NIST FIPS 203", "ML-KEM", "TLS 1.3", "OpenSSL 3.5+"],
        status_note="ACTIVE RESEARCH · PRIVATE",
        visual_caption="CONCEPTUAL GEOMETRY // MODULE-LATTICE & 3D KEM",
        motion_svg=pqc_motion,
    )

    # 05 // MILITARY NETWORK DIGITAL TWIN CYBER RANGE — 6-Enclave Hexagonal Topology (9.5s loop)
    hex_pts = []
    enclave_names = ["DMZ", "NIPR", "TOC", "SIPR", "EDGE", "SCADA"]
    cx_h, cy_h, r_h = 214, 118, 62
    coords_h = []
    for i, name in enumerate(enclave_names):
        ang = math.radians(-90 + i * 60)
        hx = cx_h + r_h * math.cos(ang)
        hy = cy_h + r_h * math.sin(ang)
        coords_h.append((hx, hy))
        hex_pts.append(
            f'<line x1="{cx_h}" y1="{cy_h}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{GRAPHITE}" stroke-width="1"/>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="13" fill="{OBSIDIAN}" stroke="{SILVER}" stroke-width="0.9"/>'
            f'<text x="{hx:.1f}" y="{hy+3:.1f}" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="7.5">{name}</text>'
        )
    poly_h = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords_h)
    path_h = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in coords_h) + " Z"

    range_motion = f"""
    <polygon points="{poly_h}" fill="none" stroke="{STEEL}" stroke-width="0.8"/>
    {"".join(hex_pts)}
    <circle cx="{cx_h}" cy="{cy_h}" r="5" fill="{PLATINUM}" class="s-node"/>
    <circle r="2.4" fill="{PLATINUM}">
      <animateMotion dur="9.5s" repeatCount="indefinite" path="{path_h}"/>
    </circle>
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">0.915 MICRO-F1  ·  0.0057% FPR  ·  351,138 VECTORS</text>
    """
    plates["plate-05-cyber-range.svg"] = monograph_project_plate(
        index_str="05",
        domain="DIGITAL TWIN CYBER RANGE  ·  OCSF TELEMETRY & ML",
        title="MILITARY NETWORK CYBER RANGE",
        thesis="Multi-enclave defense simulator with OCSF v1.3.0 telemetry and kill-chain ML.",
        metrics=[
            "Simulates 36 assets across 6 enclaves with 11 ATT&CK modules & Scapy PCAPs",
            "0.915 micro-F1 and 0.0057% false-positive rate on 351,138 held-out vectors",
            "0.21 ms p50 per-event inference, 16/16 campaign stages & 67 pytest tests",
        ],
        tags=["Python", "OCSF v1.3.0", "XGBoost", "Scapy PCAP", "Pytest (67)"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL TOPOLOGY // 6-ENCLAVE DIGITAL TWIN",
        motion_svg=range_motion,
    )

    # 06 // PHISHSHIELD AI — Origin Privacy Plane & 3-Layer Lexical/Entropy Inspection (8.5s loop)
    phish_motion = f"""
    <rect x="34" y="84" width="110" height="64" fill="{OBSIDIAN}" stroke="{SILVER}" stroke-width="0.9"/>
    <text x="89" y="110" text-anchor="middle" fill="{PLATINUM}" font-family="{MONO}" font-size="8.6">ORIGIN ONLY</text>
    <text x="89" y="128" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="7.8">Client Boundary</text>

    <line x1="144" y1="116" x2="294" y2="116" stroke="{STEEL}" stroke-width="0.8"/>
    <rect x="174" y="74" width="94" height="84" fill="{OBSIDIAN}" stroke="{RULE_MID}" stroke-width="1"/>
    <text x="221" y="96" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="8">200-TREE RF</text>
    <text x="221" y="118" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8">LEVENSHTEIN</text>
    <text x="221" y="140" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="8">WHOIS AGE</text>

    <circle cx="344" cy="116" r="30" fill="none" stroke="{GRAPHITE}" stroke-width="3"/>
    <circle cx="344" cy="116" r="30" fill="none" stroke="{PLATINUM}" stroke-width="1.5" stroke-dasharray="142 190"/>
    <text x="344" y="120" text-anchor="middle" fill="{PLATINUM}" font-family="{MONO}" font-size="9.5">RISK</text>

    <circle r="2.4" fill="{PLATINUM}">
      <animateMotion dur="8.5s" repeatCount="indefinite" path="M 144 116 L 314 116"/>
    </circle>
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">15 LEXICAL &amp; ENTROPY FEATURES  ·  MANIFEST V3</text>
    """
    plates["plate-06-phishshield.svg"] = monograph_project_plate(
        index_str="06",
        domain="APPLICATION & BROWSER SECURITY  ·  PRIVACY-PRESERVING ML",
        title="PHISHSHIELD AI",
        thesis="Origin-only browser defense pairing lexical Random Forest ML with heuristics.",
        metrics=[
            "Submits origin only; URL paths, queries & credentials stay in the browser",
            "200-tree Random Forest across 15 lexical/entropy signals + WHOIS domain age",
            "Verified end-to-end with Playwright Chromium extension harness & pytest",
        ],
        tags=["Manifest V3", "Python", "FastAPI", "Random Forest", "Playwright"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL PIPELINE // ORIGIN PRIVACY & VERDICT",
        motion_svg=phish_motion,
    )

    # 07 // PROMPTSHIELD — Dual-Layer DataSentinel Canary Gate (8.5s loop)
    prompt_motion = f"""
    <line x1="36" y1="118" x2="392" y2="118" stroke="{RULE_MID}" stroke-width="1"/>
    <rect x="88" y="76" width="96" height="84" fill="{OBSIDIAN}" stroke="{STEEL}" stroke-width="0.9"/>
    <text x="136" y="106" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="8.2">LAYER 01</text>
    <text x="136" y="124" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="7.8">HEURISTICS</text>
    <text x="136" y="142" text-anchor="middle" fill="{STEEL}" font-family="{MONO}" font-size="7.5">3 MiB LIMIT</text>

    <rect x="236" y="76" width="108" height="84" fill="{OBSIDIAN}" stroke="{SILVER}" stroke-width="1"/>
    <text x="290" y="106" text-anchor="middle" fill="{PLATINUM}" font-family="{MONO}" font-size="8.2">LAYER 02</text>
    <text x="290" y="124" text-anchor="middle" fill="{SILVER}" font-family="{MONO}" font-size="7.8">CANARY CHECK</text>
    <text x="290" y="142" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="7.5">DATASENTINEL</text>

    <circle r="2.6" fill="{PLATINUM}">
      <animateMotion dur="8.5s" repeatCount="indefinite" path="M 36 118 L 392 118"/>
    </circle>
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">&lt;1.0 MS LOCAL CHECK  ·  RAG EVALUATION SUITE</text>
    """
    plates["plate-07-promptshield.svg"] = monograph_project_plate(
        index_str="07",
        domain="AI & LLM APPLICATION SECURITY  ·  GAME-THEORETIC FIREWALL",
        title="PROMPTSHIELD",
        thesis="Model-agnostic middleware intercepting direct and indirect prompt injections.",
        metrics=[
            "Dual-layer defense inspired by DataSentinel (IEEE S&P 2025) canary protocol",
            "Combines lexical/delimiter heuristics with known-answer sentinel divergence",
            "Side-by-side Vulnerable vs Protected RAG harness (<1.0 ms local deterministic)",
        ],
        tags=["Python 3.12", "FastAPI", "LLM Security", "RAG Defense", "Pytest"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL PIPELINE // DUAL-LAYER CANARY GATE",
        motion_svg=prompt_motion,
    )

    # 08 // VOXGUARD — Elegant Harmonic Waveform & Challenge Verification (8-11s loop)
    vox_bars = []
    for i in range(34):
        bx = 44 + i * 10.2
        bh = 14 + int(54 * abs(math.sin(i * 0.36)))
        by = 118 - bh // 2
        dur_w = 7.0 + (i % 5) * 1.0
        stroke_c = PLATINUM if i % 6 == 0 else (SILVER if i % 2 == 0 else STEEL)
        vox_bars.append(
            f'<line x1="{bx:.1f}" y1="{by}" x2="{bx:.1f}" y2="{by+bh}" stroke="{stroke_c}" stroke-width="1.6">'
            f'<animate attributeName="y1" values="{by};{118 - max(5, bh//4)};{by}" dur="{dur_w:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="{by+bh};{118 + max(5, bh//4)};{by+bh}" dur="{dur_w:.1f}s" repeatCount="indefinite"/>'
            f'</line>'
        )

    vox_motion = f"""
    <line x1="34" y1="118" x2="394" y2="118" stroke="{GRAPHITE}" stroke-width="1"/>
    {"".join(vox_bars)}
    <text x="214" y="212" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.4">120-D MFCC + WHISPER ASR  ·  0.9310 DEGRADED AUC</text>
    """
    plates["plate-08-voxguard.svg"] = monograph_project_plate(
        index_str="08",
        domain="MULTIMODAL & AUDIO SECURITY  ·  DEEPFAKE CALL VERIFICATION",
        title="VOXGUARD",
        thesis="Speaker-independent voice clone defense pairing 120-D MFCCs & active prompts.",
        metrics=[
            "Built on ASVspoof 2019 inspired by GOTCHA (EuroS&P 2024) challenge-response",
            "Dynamic caller digit/cognitive prompts transcribed offline via OpenAI Whisper",
            "Retains 0.9310 ROC-AUC under simulated GSM & AMR-NB telephony degradation",
        ],
        tags=["Python", "FastAPI", "Whisper ASR", "Librosa", "ASVspoof 2019"],
        status_note="PUBLIC REPOSITORY",
        visual_caption="CONCEPTUAL WAVEFORM // 1.5S SPECTRAL WINDOW",
        motion_svg=vox_motion,
    )

    return plates


def build_research_focus_svg() -> str:
    """1200x268 Research Focus Monograph with Animated Tri-Orbital Diagram."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 268" width="1200" height="268" role="img" aria-label="Research Focus and Methodological Transparency">
  <title>Research Focus — Cyber Deception, Post-Quantum IoT Cryptography, Adversarial ML</title>
  <rect width="1200" height="268" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="252" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="844" y1="8" x2="844" y2="260" stroke="{GRAPHITE}" stroke-width="1"/>

  <!-- Left 3 Research Streams -->
  <g transform="translate(52, 34)">
    <text x="0" y="0" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2">STREAM I  ·  EMPIRICAL PROTOTYPE (PUBLIC REPOSITORY)</text>
    <text x="0" y="22" fill="{PLATINUM}" font-family="{SANS}" font-size="15" font-weight="600">MIRAGE / PRAETOR — Stateful Reinforcement-Learning Cyber Deception</text>
    <text x="0" y="42" fill="{SILVER}" font-family="{SANS}" font-size="12.2">Contextual Multi-Agent Q-Learning &amp; anomaly ensembles extending attacker dwell time 7.17x on synthetic benchmarks.</text>

    <line x1="0" y1="58" x2="762" y2="58" stroke="{GRAPHITE}"/>

    <text x="0" y="80" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2">STREAM II  ·  ACTIVE UNDERGRADUATE STUDY (DEC 2026–MAR 2027 · PROVISIONAL)</text>
    <text x="0" y="102" fill="{PLATINUM}" font-family="{SANS}" font-size="15" font-weight="600">QUANTUM WATCH — Post-Quantum Key Establishment in Constrained IoT</text>
    <text x="0" y="122" fill="{SILVER}" font-family="{SANS}" font-size="12.2">Measuring NIST FIPS 203 ML-KEM vs X25519 &amp; hybrid TLS 1.3 handshake costs. Private pending supervisor review.</text>

    <line x1="0" y1="138" x2="762" y2="138" stroke="{GRAPHITE}"/>

    <text x="0" y="160" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2">STREAM III  ·  LITERATURE-GROUNDED SECURITY EVALUATIONS (PUBLIC REPOSITORIES)</text>
    <text x="0" y="182" fill="{PLATINUM}" font-family="{SANS}" font-size="15" font-weight="600">Adversarial LLM Canaries, Voice Deepfake Verification &amp; Seed-Isolated Cyber Ranges</text>
    <text x="0" y="202" fill="{SILVER}" font-family="{SANS}" font-size="12.2">Reproducible implementations grounded in DataSentinel (IEEE S&amp;P 2025), GOTCHA (EuroS&amp;P 2024), and OCSF v1.3.0.</text>
  </g>

  <!-- Right Chamber: Animated Tri-Orbital Research Convergence Diagram (10s seamless loop) -->
  <g transform="translate(1010, 126)">
    <circle r="76" fill="none" stroke="{GRAPHITE}" stroke-width="1"/>
    <g transform="rotate(0)">
      <ellipse rx="74" ry="26" fill="none" stroke="{STEEL}" stroke-width="0.8"/>
      <circle r="2.3" fill="{PLATINUM}">
        <animateMotion dur="10s" repeatCount="indefinite" path="M -74 0 A 74 26 0 1 1 74 0 A 74 26 0 1 1 -74 0"/>
      </circle>
    </g>
    <g transform="rotate(60)">
      <ellipse rx="74" ry="26" fill="none" stroke="{SILVER}" stroke-width="0.75" stroke-opacity="0.65"/>
      <circle r="2.1" fill="{SILVER}">
        <animateMotion dur="11s" repeatCount="indefinite" path="M -74 0 A 74 26 0 1 1 74 0 A 74 26 0 1 1 -74 0"/>
      </circle>
    </g>
    <g transform="rotate(120)">
      <ellipse rx="74" ry="26" fill="none" stroke="{STEEL}" stroke-width="0.75"/>
    </g>
    <circle r="3.5" fill="{PLATINUM}"/>
    <text x="0" y="106" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9" letter-spacing="1.6">APPLIED RESEARCH</text>
  </g>
</svg>"""


def build_technical_capabilities_svg() -> str:
    """1200x284 Minimalist Brutalist 4-Column Technical Capabilities Matrix."""
    cols = [
        (
            "01 // SECURITY & PROTOCOLS",
            ["MITRE ATT&CK Matrix", "OCSF Schema v1.3.0", "NIST FIPS 203 (ML-KEM)", "TLS 1.3 / OpenSSL 3.5+", "Scapy & PCAP Synthesis", "PBKDF2 / HMAC / CSRF", "1-Way Data Diode Flows"],
        ),
        (
            "02 // AI & DETECTION ML",
            ["CMARL Q-Learning (RL)", "XGBoost & Random Forest", "Isolation Forest Anomaly", "PyTorch & Scikit-Learn", "OpenAI Whisper Offline", "120-D MFCC Acoustics", "FAISS RAG & SHAP"],
        ),
        (
            "03 // SYSTEMS & CLOUD",
            ["Python (3.11 – 3.14)", "TypeScript & JavaScript", "FastAPI & AsyncIO", "AWS SDK (boto3)", "Async SQLAlchemy", "PostgreSQL & SQLite", "Docker & Linux"],
        ),
        (
            "04 // INTERFACES & QA",
            ["React 19 & Next.js 14", "Chrome Manifest V3", "Pytest (270+ Verified)", "Playwright Browser E2E", "GitHub Actions CI/CD", "Deterministic Seeding", "Bootstrap CI Statistics"],
        ),
    ]

    col_w = 288
    col_svgs = []
    for idx, (heading, items) in enumerate(cols):
        cx = 24 + idx * col_w
        divider = f'<line x1="{cx}" y1="8" x2="{cx}" y2="276" stroke="{GRAPHITE}" stroke-width="1"/>' if idx > 0 else ""
        item_lines = "".join(
            f'<text x="{cx + 24}" y="{78 + j * 27}" fill="{SILVER}" font-family="{MONO}" font-size="11.2">'
            f'<tspan fill="{STEEL}">·</tspan>  {escape(it)}</text>'
            for j, it in enumerate(items)
        )
        col_svgs.append(
            f'{divider}'
            f'<text x="{cx + 24}" y="40" fill="{PLATINUM}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.6">{escape(heading)}</text>'
            f'<line x1="{cx + 24}" y1="52" x2="{cx + col_w - 24}" y2="52" stroke="{GRAPHITE}" stroke-width="1"/>'
            f'{item_lines}'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 284" width="1200" height="284" role="img" aria-label="Technical Capabilities Architectural Matrix">
  <title>Technical Capabilities — Security Protocols, Detection ML, Cloud Infrastructure, Verification</title>
  <rect width="1200" height="284" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="268" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  {"".join(col_svgs)}
</svg>"""


def build_affiliations_svg() -> str:
    """1200x184 Professional Affiliations & Academic Leadership Monograph (2-line wrapped copy)."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 184" width="1200" height="184" role="img" aria-label="Professional Affiliations and Leadership">
  <title>Professional Affiliations — Chair, IEEE Computer Society Student Branch</title>
  <rect width="1200" height="184" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="168" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="600" y1="8" x2="600" y2="176" stroke="{GRAPHITE}" stroke-width="1"/>

  <g transform="translate(52, 36)">
    <text x="0" y="0" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2.2">LEADERSHIP  ·  ACADEMIC &amp; TECHNICAL STEWARDSHIP</text>
    <text x="0" y="30" fill="{PLATINUM}" font-family="{SANS}" font-size="18.5" font-weight="600" letter-spacing="0.5">Chair — IEEE Computer Society Student Branch</text>
    <text x="0" y="56" fill="{SILVER}" font-family="{SANS}" font-size="12.2">Directing technical cybersecurity workshops, engineering assessments,</text>
    <text x="0" y="74" fill="{SILVER}" font-family="{SANS}" font-size="12.2">and student research initiatives in systems and network security.</text>
    <text x="0" y="106" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="1.4">B.E. COMPUTER SCIENCE &amp; ENGINEERING (IoT)</text>
  </g>

  <g transform="translate(628, 36)">
    <text x="0" y="0" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2.2">APPLIED EXERCISE ARCHITECTURE  ·  INCIDENT RESPONSE</text>
    <text x="0" y="30" fill="{PLATINUM}" font-family="{SANS}" font-size="18.5" font-weight="600" letter-spacing="0.5">Lead Architect — Operation Blackout Platform</text>
    <text x="0" y="56" fill="{SILVER}" font-family="{SANS}" font-size="12.2">Engineered a live university breach-investigation platform featuring</text>
    <text x="0" y="74" fill="{SILVER}" font-family="{SANS}" font-size="12.2">HMAC-SHA256 HttpOnly organiser authentication and server-side scoring.</text>
    <text x="0" y="106" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="1.4">PUBLIC REPOSITORY  ·  NAYEFSIDDIQUE-ENG/OPERATION-BLACKOUT</text>
  </g>
</svg>"""


def build_contact_card_svg(index_tag: str, channel: str, value: str) -> str:
    """384x92 Minimalist Clickable Contact Plate."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 92" width="384" height="92" role="img" aria-label="{escape(channel)}: {escape(value)}">
  <title>{escape(channel)} — {escape(value)}</title>
  <rect width="384" height="92" fill="{OBSIDIAN}"/>
  <rect x="4" y="4" width="376" height="84" fill="{SURFACE}" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="4" y1="4" x2="56" y2="4" stroke="{SILVER}" stroke-width="1.2"/>
  <text x="26" y="30" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="9.8" letter-spacing="2.0">{escape(index_tag)}</text>
  <text x="26" y="54" fill="{PLATINUM}" font-family="{SANS}" font-size="15.5" font-weight="600" letter-spacing="0.8">{escape(channel)}</text>
  <text x="26" y="74" fill="{SILVER}" font-family="{MONO}" font-size="10.5">{escape(value)}</text>
</svg>"""


def build_closing_monograph_svg() -> str:
    """1200x136 Atmospheric Closing Banner with slow orbital horizon & drifting monochrome dust."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 136" width="1200" height="136" role="img" aria-label="Mohammed Nayef Siddique — Obsidian Silent Intelligence Monograph Footer">
  <title>Mohammed Nayef Siddique — Cybersecurity · Security Engineering · Applied Research</title>
  <defs>
    {film_grain_pattern("footGrain")}
  </defs>
  <rect width="1200" height="136" fill="{OBSIDIAN}"/>
  <rect x="24" y="8" width="1152" height="120" fill="none" stroke="{GRAPHITE}" stroke-width="1"/>
  <line x1="180" y1="36" x2="1020" y2="36" stroke="{GRAPHITE}" stroke-width="1"/>
  <circle r="2" fill="{PLATINUM}">
    <animateMotion dur="11s" repeatCount="indefinite" path="M 180 36 L 1020 36 L 180 36"/>
  </circle>

  <text x="600" y="72" text-anchor="middle" fill="{PLATINUM}" font-family="{SANS}" font-size="13" font-weight="500" letter-spacing="4.2">
    MOHAMMED NAYEF SIDDIQUE
  </text>
  <text x="600" y="98" text-anchor="middle" fill="{STEEL_LIGHT}" font-family="{MONO}" font-size="10" letter-spacing="2.0">
    VERIFIED EMPIRICAL PORTFOLIO  ·  OPEN TO RESEARCH LABORATORIES &amp; SECURITY ENGINEERING TEAMS
  </text>
  <rect width="1200" height="136" fill="url(#footGrain)" pointer-events="none"/>
</svg>"""


def main() -> None:
    write_and_validate_svg(ASSETS_DIR / "hero-obsidian.svg", build_hero_svg())
    write_and_validate_svg(ASSETS_DIR / "terminal-brief.svg", build_minimal_terminal_svg())
    generate_monochrome_terminal_gif(GENERATED_DIR / "terminal-brief.gif")

    section_specs = [
        ("sec-01-identity.svg", "01", "PROFESSIONAL IDENTITY", "VERIFIED DOSSIER"),
        ("sec-02-projects.svg", "02", "SELECTED ENGINEERING PROJECTS", "EMPIRICAL MONOGRAPHS"),
        ("sec-03-research.svg", "03", "RESEARCH FOCUS", "METHODOLOGY & STATUS"),
        ("sec-04-capabilities.svg", "04", "TECHNICAL CAPABILITIES", "ARCHITECTURAL STACK"),
        ("sec-05-activity.svg", "05", "ENGINEERING ACTIVITY", "AUTOMATED TELEMETRY"),
        ("sec-06-affiliations.svg", "06", "PROFESSIONAL AFFILIATIONS", "LEADERSHIP"),
        ("sec-07-contact.svg", "07", "CONTACT INFORMATION", "DIRECT CHANNELS"),
    ]
    for fname, num, title, cap in section_specs:
        write_and_validate_svg(SECTIONS_DIR / fname, build_section_rule_svg(num, title, cap))

    for fname, svg_doc in build_project_plates().items():
        write_and_validate_svg(PROJECTS_DIR / fname, svg_doc)

    write_and_validate_svg(ASSETS_DIR / "research-focus.svg", build_research_focus_svg())
    write_and_validate_svg(ASSETS_DIR / "technical-capabilities.svg", build_technical_capabilities_svg())
    write_and_validate_svg(ASSETS_DIR / "affiliations-monograph.svg", build_affiliations_svg())

    contacts = [
        ("contact-linkedin.svg", "01 // LINKEDIN", "Professional Profile", "in/mohammed-nayef-siddique-a9b291320"),
        ("contact-email.svg", "02 // ELECTRONIC MAIL", "Direct Correspondence", "nayefsiddique42@gmail.com"),
        ("contact-github.svg", "03 // REPOSITORY ARCHIVE", "16 Original Codebases", "github.com/nayefsiddique-eng"),
    ]
    for fname, idx_tag, ch, val in contacts:
        write_and_validate_svg(CONTACT_DIR / fname, build_contact_card_svg(idx_tag, ch, val))

    write_and_validate_svg(ASSETS_DIR / "closing-monograph.svg", build_closing_monograph_svg())


if __name__ == "__main__":
    main()
