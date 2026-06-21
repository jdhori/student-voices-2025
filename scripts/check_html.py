# -*- coding: utf-8 -*-
"""Structural accessibility lint for the generated HTML (stdlib only).

Catches the failure modes a self-contained accessible document can regress on:
heading-outline skips, missing alt attributes, leftover **bold** markers,
external resource loads (everything but human links must be inlined for the
strict CSP), and the presence of charset / CSP / lang / title.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = ROOT / "document" / "student-voices-2025.html"

EXTERNAL = re.compile(r"https?://", re.I)
ALLOW_EXTERNAL = ("http://www.w3.org/",)  # SVG/XML namespaces only


class Lint(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings: list[tuple[int, str]] = []
        self.imgs = 0
        self.imgs_empty_alt = 0
        self.imgs_missing_alt = 0
        self.title = ""
        self.lang = ""
        self.has_charset = False
        self.has_csp = False
        self._in_title = False
        self._in_a = 0
        self.bad_external: list[str] = []
        self._cur_h: int | None = None
        self._h_text = ""

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "html":
            self.lang = d.get("lang", "")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            if d.get("charset"):
                self.has_charset = True
            if (d.get("http-equiv", "").lower() == "content-security-policy"):
                self.has_csp = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._cur_h = int(tag[1])
            self._h_text = ""
        elif tag == "img":
            self.imgs += 1
            if "alt" not in d:
                self.imgs_missing_alt += 1
            elif d["alt"].strip() == "":
                self.imgs_empty_alt += 1
            self._check_external(d.get("src", ""), tag)
        elif tag == "a":
            self._in_a += 1
        elif tag in ("link", "script", "iframe", "source", "audio", "video"):
            self._check_external(d.get("src", "") or d.get("href", ""), tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "a" and self._in_a:
            self._in_a -= 1
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._cur_h:
            self.headings.append((self._cur_h, self._h_text.strip()))
            self._cur_h = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._cur_h is not None:
            self._h_text += data

    def _check_external(self, url: str, tag: str):
        if not url or url.startswith("data:") or url.startswith("#"):
            return
        if EXTERNAL.match(url) and not url.startswith(ALLOW_EXTERNAL):
            # resource loads (img/link/script/...) must be inlined; <a> is fine
            self.bad_external.append(f"<{tag}> {url[:80]}")


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    if not path.exists():
        print(f"SKIP: HTML not found at {path} (build it first: make html)")
        return 2
    html = path.read_text(encoding="utf-8")
    p = Lint()
    p.feed(html)

    results: list[tuple[str, bool, str]] = []

    def check(label, cond, detail=""):
        results.append((label, bool(cond), detail))

    h1s = [t for lvl, t in p.headings if lvl == 1]
    check("exactly one <h1>", len(h1s) == 1, f"{len(h1s)} found")

    # heading levels never jump by more than +1
    skip = None
    prev = 0
    for lvl, txt in p.headings:
        if prev and lvl > prev + 1:
            skip = f"h{prev} -> h{lvl} ({txt[:30]})"
            break
        prev = lvl
    check("no heading-level skips", skip is None, skip or "")

    check("<html lang> present", bool(p.lang.strip()), p.lang)
    check("non-empty <title>", bool(p.title.strip()), p.title.strip()[:40])
    check("<meta charset> present", p.has_charset)
    check("CSP meta present", p.has_csp)
    check("all <img> have alt attribute", p.imgs_missing_alt == 0,
          f"{p.imgs} imgs, {p.imgs_empty_alt} decorative (alt=''), "
          f"{p.imgs_missing_alt} missing")

    # leftover bold markers in rendered text (ignore CSS/style by checking body text)
    body = html.split("</head>", 1)[-1]
    leftover = re.findall(r"\*\*\S", body)
    check("no leftover **bold** markers", not leftover, f"{len(leftover)} found")

    check("no external resource loads", not p.bad_external,
          "; ".join(p.bad_external[:5]))

    print(f"HTML structure check — {path.name}\n" + "=" * 60)
    for label, ok, detail in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}"
              + (f"  ({detail})" if detail else ""))
    outline = " / ".join(f"h{l}:{t[:22]}" for l, t in p.headings[:14])
    print("-" * 60)
    print("outline:", outline)
    if all(ok for _, ok, _ in results):
        print("\nAll HTML checks PASSED ✓")
        return 0
    print(f"\n{sum(1 for _, ok, _ in results if not ok)} check(s) FAILED ✗")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
