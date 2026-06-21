# -*- coding: utf-8 -*-
"""Render the accessible HTML to a tagged PDF/UA-1 via WeasyPrint.

PDF accessibility tracks the HTML's structure, so fixes belong upstream in
build_html.py. render_html(for_print=True) supplies the print stylesheet
(@page furniture, bookmarks, page-break hygiene, dark-band -> light overrides).
"""
from __future__ import annotations

from pathlib import Path

from weasyprint import HTML

import build_html

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "document" / "student-voices-2025.pdf"


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = build_html.render_html(for_print=True)
    HTML(string=html, base_url=str(ROOT)).write_pdf(OUT, pdf_variant="pdf/ua-1")
    print(f"wrote {OUT}  ({OUT.stat().st_size/1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
