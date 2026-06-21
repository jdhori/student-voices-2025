# Student Voices 2025 — accessible edition

A faithful, **accessible** re-creation of the *Impact Sac Student Voices 2025
Report* (UC Davis Centers for Violence Prevention + Impact Sac) — published as a
self-contained accessible **HTML** magazine, a tagged **PDF/UA-1**, and plain
**Markdown**, with a landing page that also links the original.

> **Connect to your power.** A youth-empowerment report in which Sacramento-area
> students speak, in their own words, about violence, substance use, mental
> health, and what it takes to build safer, healthier communities.

- **Conformance:** WCAG 2.1 Level A & AA · tagged PDF/UA-1 — see
  [docs/ACCESSIBILITY.md](docs/ACCESSIBILITY.md).
- **Fidelity:** every word and youth quote is reproduced **verbatim**; no numbers
  were invented. Editorial additions are disclosed in the report and the audit.

## The editions

| File | What |
|---|---|
| `index.html` | Landing page (GitHub Pages root) linking all editions + the original |
| `document/student-voices-2025.html` | Self-contained accessible HTML magazine (recommended) |
| `document/student-voices-2025.pdf` | Tagged, accessible PDF/UA-1 |
| `document/student-voices-2025.md` | Plain Markdown |
| `document/student-voices-2025-original.pdf` | The original Canva PDF, for reference |

## Architecture — one source of truth

All three editions are generated from a single data module, so the verbatim
text, chart numbers, and image alt text can never drift apart.

```
scripts/
  content.py        ← SINGLE SOURCE OF TRUTH (all text, quotes, chart data, alt text)
  tokens.py         ← colour palette (audited by check_contrast.py, rendered by build_html.py)
  inline.py         ← shared inline-text helpers (escaping, **bold**)
  charts.py         ← 4 demographic figures: decorative SVG/CSS + real data tables
  fonts.py          ← Montserrat + Work Sans, base64-embedded (SIL OFL 1.1)
  build_md.py       ← → document/student-voices-2025.md
  build_html.py     ← → document/student-voices-2025.html  (the design system)
  build_pdf.py      ← → document/student-voices-2025.pdf   (WeasyPrint, renders build_html)
  build_index.py    ← → index.html  (landing page)
  prepare_assets.py ← extract + optimize + EXIF-strip photos from the source PDF
  fetch_fonts.py    ← (re)download + embed the brand fonts
  check_contrast.py / check_html.py / verify_pdf.py   ← verification
assets/photos/      ← optimized, metadata-stripped photographs
document/           ← generated deliverables
docs/ACCESSIBILITY.md
Makefile
```

## Build & verify

Requires Python 3 with `weasyprint`, `pikepdf`, `markdown`, and `Pillow`; Node
for `pa11y`.

```bash
make export    # build MD + HTML + PDF + index.html
make verify    # contrast + HTML structure + PDF/UA checks
make assets    # re-extract/optimize photos from the source PDF (optional)
make fonts     # re-embed the brand fonts (optional)
```

Automated WCAG audit (axe + HTMLCS) via `pa11y` — see
[docs/ACCESSIBILITY.md](docs/ACCESSIBILITY.md) for the exact command and results
(**No issues found**).

## Design

The HTML keeps the energy of the Canva original — teal / mauve / terracotta on
warm cream, Montserrat display + Work Sans body, layered rounded panels,
oversized theme numbers, and pull-quote callouts — while every piece of content
stays real, semantic, screen-reader-navigable text. The same HTML feeds the PDF,
so the tagged PDF inherits the document's structure.

## Credits

> Aubel AJ, Lund J, Brown D, James D, Marshall S, Talbot J, Vandenberge A,
> Kravitz-Wirtz N. Impact Sac Student Voices Report, 2025. Sacramento,
> California: University of California, Davis; 2026.

Report content © its authors (UC Davis Centers for Violence Prevention &
Impact Sac). This repository provides an accessible presentation of that public
report. Brand fonts (Montserrat, Work Sans) are licensed under the
[SIL Open Font License 1.1](assets/fonts/OFL-note.txt).

Learn more: [Impact Sac](https://impactsac.org) ·
[UC Davis Centers for Violence Prevention](https://cvp.ucdavis.edu).
