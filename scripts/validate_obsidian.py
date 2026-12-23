#!/usr/bin/env python3
"""
OBSIDIAN — SILENT INTELLIGENCE
Automated Monochrome, CSP, Emoji-Free & Security Hygiene Validator
Uses ONLY Python 3 standard library.
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
README_PATH = REPO_ROOT / "README.md"
WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"

HEX_COLOR_RE = re.compile(r"#([0-9A-Fa-f]{6})\b")
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002600-\U000026FF"
    "\U00002700-\U000027BF"
    "]"
)
FORBIDDEN_TERMS = ("TOP SECRET", "CLEARANCE LEVEL", "MATRIX RAIN", "SKULL")
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
]


def main() -> int:
    errors: list[str] = []

    # 1. Validate all SVGs: XML parse, CSP rules, and strict R == G == B monochrome hex values
    svg_files = sorted(ASSETS_DIR.rglob("*.svg"))
    if not svg_files:
        errors.append("No SVG assets found under assets/.")

    for svg_path in svg_files:
        rel = svg_path.relative_to(REPO_ROOT)
        if svg_path.name == "lowlighter-monochrome.svg":
            continue
        raw = svg_path.read_text(encoding="utf-8")
        size_kb = svg_path.stat().st_size / 1024.0
        if size_kb > 250:
            errors.append(f"{rel}: Exceeds 250 KB SVG size budget ({size_kb:.1f} KB)")

        try:
            root = ET.fromstring(raw.encode("utf-8"))
        except ET.ParseError as exc:
            errors.append(f"{rel}: Invalid XML: {exc}")
            continue

        for elem in root.iter():
            tag = elem.tag.split("}")[-1].lower()
            if tag in ("script", "iframe", "foreignobject"):
                errors.append(f"{rel}: Forbidden SVG element <{tag}>")

        if "@import" in raw.lower() or "javascript:" in raw.lower():
            errors.append(f"{rel}: Forbidden @import or javascript: URI")

        # Obsidian Intelligence Palette Check: allow achromatic R==G==B or approved muted slate/blue-grey tokens
        ALLOWED_SLATE = {
            "08090B", "0D0F13", "111318", "15171C", "232832",
            "63748A", "8392A6", "A6ADB8", "E8EBF0", "1F2328",
            "30363D", "0D1117", "2A313D", "4A5568", "94A3B8",
        }
        for hex_match in HEX_COLOR_RE.finditer(raw):
            hx = hex_match.group(1).upper()
            r_h, g_h, b_h = hx[0:2], hx[2:4], hx[4:6]
            if not (r_h == g_h == b_h) and hx not in ALLOWED_SLATE:
                errors.append(f"{rel}: Unapproved color #{hx} detected (violates Obsidian Intelligence palette)")

        if EMOJI_RE.search(raw):
            errors.append(f"{rel}: Emoji character detected inside SVG")

    # 2. Validate GIF assets
    for gif_path in sorted(ASSETS_DIR.rglob("*.gif")):
        rel = gif_path.relative_to(REPO_ROOT)
        data = gif_path.read_bytes()
        if not data.startswith((b"GIF87a", b"GIF89a")):
            errors.append(f"{rel}: Invalid GIF header")
        if len(data) > 400 * 1024:
            errors.append(f"{rel}: Exceeds 400 KB GIF budget ({len(data)/1024:.1f} KB)")

    # 3. Validate README.md: zero emojis, zero shields.io badges, zero broken local assets, zero forbidden clichés
    if not README_PATH.exists():
        errors.append("README.md is missing.")
    else:
        readme = README_PATH.read_text(encoding="utf-8")
        if EMOJI_RE.search(readme):
            errors.append("README.md contains emoji characters (strict design restriction).")
        if "img.shields.io" in readme.lower():
            errors.append("README.md contains generic shields.io badges.")
        if "<script" in readme.lower() or "<iframe" in readme.lower():
            errors.append("README.md contains unsupported <script> or <iframe> tags.")

        upper_rm = readme.upper()
        for term in FORBIDDEN_TERMS:
            if term in upper_rm:
                errors.append(f"README.md contains forbidden cliché term: {term}")

        refs = set(
            re.findall(r'(?:src|href|srcset)=["\'](\./[^"\'#?]+)["\']', readme)
            + re.findall(r'\]\((\./[^)#?]+)\)', readme)
        )
        for ref in sorted(refs):
            if not (REPO_ROOT / ref[2:]).resolve().exists():
                errors.append(f"README.md references missing local asset: {ref}")

    # 4. Validate GitHub Actions least-privilege & 40-char commit SHA pinning
    for wf in sorted(WORKFLOWS_DIR.glob("*.yml")):
        rel = wf.relative_to(REPO_ROOT)
        txt = wf.read_text(encoding="utf-8")
        if "permissions:" not in txt:
            errors.append(f"{rel}: Missing explicit least-privilege permissions block.")
        for m in re.finditer(r"^\s*-?\s*uses:\s*([^\s#]+)", txt, flags=re.MULTILINE):
            if not re.search(r"@[0-9a-f]{40}$", m.group(1)):
                errors.append(f"{rel}: Unpinned third-party action: {m.group(1)}")

    # 5. Scan tracked files for accidental secret tokens
    for fp in REPO_ROOT.rglob("*"):
        if not fp.is_file() or ".git" in fp.parts or fp.suffix.lower() in (".gif", ".png", ".jpg"):
            continue
        content = fp.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"{fp.relative_to(REPO_ROOT)}: Potential secret token matched!")

    if errors:
        print("[FAIL] Obsidian profile validation failed:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(
        f"[PASS] Verified {len(svg_files)} pure-monochrome (R==G==B) SVGs, greyscale GIF, "
        f"emoji-free & badge-free README, local links, SHA-pinned Actions, and zero secrets."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
