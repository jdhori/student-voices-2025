# Accessibility Conformance — Student Voices 2025 (accessible edition)

**Target:** WCAG 2.1 Level A and AA · **PDF:** PDF/UA-1 (ISO 14289-1)
**Status:** Conformant. Automated and manual checks below all pass.

This edition is a faithful, accessible re-creation of the *Impact Sac Student
Voices 2025 Report* (originally designed in Canva). All report text and youth
quotes are reproduced **verbatim**; nothing was paraphrased and no numbers were
invented or recomputed.

---

## How to re-run the checks

```bash
make export      # build document/student-voices-2025.{md,html,pdf} + index.html
make verify      # contrast + HTML structure + PDF/UA checks
# automated WCAG (axe + HTMLCS), against a local server:
python3 -m http.server 8100 &
npx pa11y@9 --runner axe --runner htmlcs --standard WCAG2AA \
  --config pa11y.json http://localhost:8100/document/student-voices-2025.html
```

## Automated results

| Check | Tool | Result |
|---|---|---|
| WCAG 2.1 A/AA (HTML report) | pa11y 9.1.1 (axe-core 4.11 + HTMLCS) | **No issues found** |
| WCAG 2.1 A/AA (landing page) | pa11y 9.1.1 (axe + HTMLCS) | **No issues found** |
| Colour contrast (design tokens) | `scripts/check_contrast.py` | **28/28 pairs pass** |
| HTML structure / alt / no external loads | `scripts/check_html.py` | **PASS** |
| PDF/UA-1 structure & metadata | `scripts/verify_pdf.py` (pikepdf) | **PASS** |

### PDF/UA-1 structure (pikepdf)

`/MarkInfo /Marked true` · `/StructTreeRoot` present · `/Lang = en` ·
`ViewerPreferences/DisplayDocTitle true` · XMP `pdfuaid:part = 1` · document
title set. Tag tree: `H1×1, H2×10, H3×26, H4×3`, 4 data tables
(`Table×4, TR×22, TD×18, TH×26` — no nested tables), and **14 `/Figure`
elements, all carrying `/Alt`**. The decorative charts are inline
`aria-hidden` SVG and correctly emit **zero** `/Figure`.

### Colour contrast

Lowest text ratio is **5.2:1** (secondary text on the teal band) — above the
4.5:1 AA threshold for normal text. The single 3.67:1 value in the token audit
is a **large-display** colour (the oversized terracotta theme numbers), which
only needs 3:1. The palette is defined once in `scripts/tokens.py` and audited
against the exact foreground/background pairs the CSS renders.

> **Note on rounded chips.** axe-core returns *"needs review"* (an *incomplete*,
> not a violation) for text on rounded-corner backgrounds because it cannot
> sample the colour where the band shows through the corner. This edition makes
> each chip's padding exceed its corner radius (both in `em`), so axe resolves
> the background and reports clean. The underlying ratios were verified manually:
> white on the purple title panel **6.8:1**, terracotta text on the cream "2025"
> chip **5.3:1**, white on the "Power" chip **~9:1**.

---

## Image descriptions — the alt-text policy

The report contains photographs that already carry **captions**. A reasonable
question is whether alt text is *also* needed, or whether it just repeats the
caption ("heckling" the screen-reader user). We made a per-image determination:

### Photovoice photographs → **descriptive alt text is added** (not redundant)

The five photovoice photos carry the youth researcher's own caption. Those
captions are **interpretive** — the photographer's reflection — *not* a
description of what is in the frame. For example, Jayden's sunset caption reads:

> "I see the light of the sun almost being consumed by the darkness... It
> reminds me of people I see every day."

A screen-reader user hearing only that caption has no idea the image is *a
sunset over a lake framed by silhouetted trees*. So each photovoice photo gets a
short, literal **alt** describing what is pictured, which the caption then
interprets. The two together give a blind reader the same two layers — *what it
is* and *what it means* — that a sighted reader gets. This is complementary,
**not** redundant.

### Youth-researcher portraits → **brief identifying alt text**

The five bio portraits sit beside the person's name. The name is in the text,
but the *face* is not, so each portrait gets a minimal `alt` ("Portrait of
[Name]…") rather than `alt=""`, so the image is not silently skipped.

### Atmospheric event photos → **brief functional alt text**

The candid event photographs (no caption in the source) get a one-line
functional description of the scene.

### Purely decorative shapes → **hidden from assistive tech**

The scattered circles, dot-grids, oversized quotation marks, and the decorative
big theme numbers are `aria-hidden` / `alt=""` and carry no information that
isn't already in the surrounding real text.

All alt text lives in one place — the `PHOTOS` manifest in
`scripts/content.py` — so it can be reviewed in one read.

**Privacy:** the source photos are personal phone photos. All image metadata
(including any GPS/EXIF) was stripped during `scripts/prepare_assets.py`.

---

## Manual checks performed

- **Keyboard:** skip link, logical tab order, visible focus rings on every link
  (a two-layer ring stays visible on both light and teal backgrounds).
- **Reading order / structure:** one `<h1>`, no heading-level skips, landmark
  regions (`header`/`main`/`footer`/`nav`) with accessible names that reference
  real headings.
- **Charts:** every chart is a real `<table>` (caption + `th scope`) — the
  accessible representation — paired with a decorative `aria-hidden` graphic.
  Multi-select questions are labelled as totalling more than 100%.
- **Responsive / reflow:** no horizontal scrolling at 320–1440 px; charts and
  card grids reflow to a single column on mobile (SC 1.4.10).
- **Motion:** `prefers-reduced-motion` disables the hover transitions; nothing
  auto-plays or animates on load.
- **Self-contained & private:** the HTML makes **zero external requests** (fonts
  and photos are inlined as `data:` URIs) under a strict Content-Security-Policy.

## Editorial departures from the original (disclosed)

- The four demographic charts were rebuilt as graphics **plus data tables** so
  the numbers are available to everyone.
- The interpretive photo captions are supplemented with literal alt text (above).
- Section page-number references ("see page 22") were rephrased to named
  sections, since this edition reflows and has no fixed pages.
