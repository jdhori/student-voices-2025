# -*- coding: utf-8 -*-
"""WCAG 2.1 contrast audit of the real foreground/background token pairings.

Reads tokens.TOKENS + tokens.CONTRAST_PAIRS so the audited colours are exactly
the colours build_html.py renders. Exit 0 only if every pair meets its
threshold (4.5 normal text, 3.0 large text / UI per WCAG 1.4.3 & 1.4.11).
"""
from __future__ import annotations

import sys

from tokens import CONTRAST_PAIRS, TOKENS


def _lin(c: float) -> float:
    c /= 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_: str) -> float:
    h = hex_.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(fg: str, bg: str) -> float:
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    print(f"{'fg':16} {'bg':16} {'ratio':>6} {'min':>4}  result  context")
    print("-" * 78)
    fails, lowest = [], (999.0, "")
    for fg, bg, need, label in CONTRAST_PAIRS:
        r = ratio(TOKENS[fg], TOKENS[bg])
        ok = r >= need
        if not ok:
            fails.append((fg, bg, r, need, label))
        if r < lowest[0]:
            lowest = (r, f"{fg} on {bg}")
        print(f"{fg:16} {bg:16} {r:6.2f} {need:4.1f}  "
              f"{'PASS' if ok else 'FAIL':6}  {label}")
    print("-" * 78)
    print(f"lowest ratio: {lowest[0]:.2f}  ({lowest[1]})")
    if fails:
        print(f"\n{len(fails)} FAILING pair(s):")
        for fg, bg, r, need, label in fails:
            print(f"  ✗ {fg} on {bg}: {r:.2f} < {need} — {label}")
        return 1
    print(f"\nAll {len(CONTRAST_PAIRS)} pairs pass. ✓")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
