# -*- coding: utf-8 -*-
"""Design tokens — the single source of truth for the colour palette.

build_html.py emits these as CSS custom properties; check_contrast.py verifies
the real foreground/background pairings against WCAG 2.1. Defining them once
means the rendered colours and the audited colours can never drift apart.
"""
from __future__ import annotations

# name -> hex. Mirrors the Canva original's teal / mauve / terracotta / cream.
TOKENS = {
    # surfaces
    "cream":            "#f6f1e6",
    "cream-2":          "#efe6d4",
    "surface":          "#fffdf8",
    "ink":              "#241f1b",
    "ink-soft":         "#514a42",
    # brand — display + decorative (saturated)
    "teal":             "#1c6f6b",
    "purple":           "#6a4f80",
    "terracotta":       "#c2622d",
    "gold":             "#bf8a3d",
    # brand — text/link safe (darker, AA on light surfaces)
    "teal-deep":        "#145752",
    "purple-deep":      "#574168",
    "terracotta-text":  "#9c4e22",
    # callout tints (dark ink rides on these)
    "teal-tint":        "#dcebe9",
    "purple-tint":      "#e8e1ef",
    "terracotta-tint":  "#f5e3d3",
    # on-dark
    "on-teal":          "#fffdf8",
    "on-teal-2":        "#e9f1ef",
    "focus":            "#145752",
}

# (foreground, background, min_ratio, context-label). min 4.5 = normal text,
# 3.0 = large-scale text or non-text UI (WCAG 1.4.3 / 1.4.11).
CONTRAST_PAIRS = [
    ("ink", "cream", 4.5, "body text on page"),
    ("ink", "surface", 4.5, "body text on cards"),
    ("ink", "cream-2", 4.5, "body text on alt surface"),
    ("ink-soft", "cream", 4.5, "secondary text on page"),
    ("ink-soft", "surface", 4.5, "secondary text on cards"),
    ("teal-deep", "cream", 4.5, "links/headings on page"),
    ("teal-deep", "surface", 4.5, "links/headings on cards"),
    ("teal-deep", "cream-2", 4.5, "links on alt surface"),
    ("purple-deep", "cream", 4.5, "purple headings on page"),
    ("purple-deep", "surface", 4.5, "purple headings on cards"),
    ("terracotta-text", "cream", 4.5, "terracotta text on page"),
    ("terracotta-text", "surface", 4.5, "terracotta text on cards"),
    ("ink", "teal-tint", 4.5, "quote text on teal callout"),
    ("ink", "purple-tint", 4.5, "quote text on purple callout"),
    ("ink", "terracotta-tint", 4.5, "quote text on terracotta callout"),
    ("on-teal", "teal", 4.5, "white text on teal band"),
    ("on-teal", "purple-deep", 4.5, "white text on purple band"),
    ("on-teal", "teal-deep", 4.5, "white text on deep-teal band"),
    ("on-teal", "purple", 4.5, "white text on purple panel/blob"),
    ("on-teal-2", "teal", 4.5, "secondary text on teal band"),
    ("cream", "teal", 4.5, "cream display word on teal band"),
    ("on-teal-2", "purple", 4.5, "secondary text on purple TOC header"),
    ("teal", "cream", 3.0, "teal large display on page"),
    ("purple", "cream", 3.0, "purple large display on page"),
    ("terracotta", "cream", 3.0, "terracotta large display/number"),
    ("terracotta", "surface", 3.0, "terracotta large display on cards"),
    ("focus", "surface", 3.0, "focus ring on cards"),
    ("focus", "cream", 3.0, "focus ring on page"),
]


def css_vars(indent: str = "  ") -> str:
    """Render the tokens as CSS custom properties for a :root block."""
    return "\n".join(f"{indent}--{name}: {hex_};" for name, hex_ in TOKENS.items())
