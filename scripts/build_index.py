# -*- coding: utf-8 -*-
"""Build the GitHub Pages landing page (index.html) at the project root.

Branded to match the report (teal / mauve / terracotta, Montserrat + Work Sans),
self-contained with a strict CSP, and links the three accessible editions plus
the original Canva PDF.
"""
from __future__ import annotations

from pathlib import Path

import content as C
import inline
from fonts import FONTS_CSS
from tokens import css_vars

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "index.html"

DOCS = "document/student-voices-2025"
ORIGINAL = "document/student-voices-2025-original.pdf"

CARDS = [
    ("html", f"{DOCS}.html", "Read online", "Accessible HTML",
     "The full magazine — screen-reader friendly, keyboard navigable, reflows to "
     "any screen. The best place to read.", True),
    ("pdf", f"{DOCS}.pdf", "Download PDF", "Tagged PDF/UA-1",
     "A print-ready, tagged accessible PDF with a structure tree, bookmarks, and "
     "image descriptions.", False),
    ("md", f"{DOCS}.md", "View Markdown", "Plain Markdown",
     "Every word of the report as portable, copy-friendly Markdown text.", False),
    ("orig", ORIGINAL, "Original PDF", "Source document",
     "The original Student Voices 2025 Report as designed in Canva, included for "
     "reference.", False),
]

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
body{margin:0;background:var(--teal);color:var(--ink);
  font-family:'Work Sans',system-ui,sans-serif;line-height:1.6}
.display{font-family:'Montserrat',system-ui,sans-serif}
a{color:var(--teal-deep)}
:focus-visible{outline:3px solid #fff;outline-offset:3px;border-radius:8px}
.skip{position:absolute;left:1rem;top:-3rem;background:#fff;color:var(--teal-deep);
  padding:.6rem 1rem;border-radius:0 0 10px 10px;font-weight:700}
.skip:focus{top:0}
.hero{position:relative;overflow:clip;padding:clamp(3rem,8vw,6rem) 1.3rem clamp(2rem,5vw,4rem);
  color:var(--on-teal)}
.blob{position:absolute;border-radius:50%;pointer-events:none}
.blob--a{width:20rem;height:20rem;background:var(--purple);top:-7rem;right:-6rem}
.blob--b{width:9rem;height:9rem;background:var(--terracotta);bottom:-3rem;left:-2rem}
.wrap{max-width:54rem;margin-inline:auto;position:relative;z-index:2}
.kicker{text-transform:uppercase;letter-spacing:.15em;font-weight:600;font-size:.8rem;
  color:var(--on-teal-2);margin:0 0 1rem}
h1{margin:0;line-height:.95;display:flex;flex-direction:column;align-items:flex-start;gap:.45rem}
.t-name{font-weight:700;font-size:clamp(2.6rem,1.4rem+6vw,5rem);background:var(--purple);
  color:#fff;padding:.2em .38em .24em;border-radius:.16em;box-shadow:0 18px 50px -28px rgba(0,0,0,.6)}
.t-year{font-weight:700;font-size:clamp(1.4rem,1rem+2.4vw,2.4rem);background:var(--cream);
  color:var(--terracotta-text);padding:.26em .8em;border-radius:.22em;letter-spacing:.18em}
.tag{font-family:'Montserrat';font-weight:600;font-size:clamp(1.1rem,1rem+.8vw,1.5rem);
  color:#fff;margin:1.4rem 0 .3rem}
.lede{max-width:38rem;color:var(--on-teal);margin:.2rem 0 0}
main{background:var(--cream);border-radius:34px 34px 0 0;padding:clamp(2.5rem,5vw,4rem) 1.3rem 1rem;
  position:relative;z-index:2}
.cards{max-width:54rem;margin:0 auto;display:grid;gap:1.1rem;
  grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}
.card{display:flex;flex-direction:column;background:var(--surface);border-radius:20px;
  padding:1.4rem 1.5rem;text-decoration:none;color:var(--ink);
  box-shadow:0 16px 44px -26px rgba(36,31,27,.5);border:2px solid transparent;
  transition:transform .15s ease,border-color .15s ease}
.card:hover,.card:focus-visible{transform:translateY(-3px);border-color:var(--teal)}
.card--primary{border-color:var(--teal)}
.card__kind{font-family:'Montserrat';font-weight:700;font-size:.74rem;text-transform:uppercase;
  letter-spacing:.08em;color:var(--terracotta-text);margin:0 0 .3rem}
.card__title{font-family:'Montserrat';font-weight:700;font-size:1.25rem;color:var(--teal-deep);margin:0 0 .5rem}
.card__desc{margin:0 0 1rem;color:var(--ink-soft);font-size:.95rem;flex:1}
.card__cta{font-weight:700;color:var(--teal-deep)}
.card__cta::after{content:" →"}
.card--primary .card__kind::before{content:"★ ";color:var(--teal)}
.about{max-width:54rem;margin:2.5rem auto 0;padding-top:1.5rem;border-top:1px solid var(--cream-2)}
.about h2{font-family:'Montserrat';font-weight:700;color:var(--purple-deep);font-size:1.3rem;margin:0 0 .6rem}
.about p{color:var(--ink);margin:.4rem 0;max-width:46rem}
.about .cite{background:var(--surface);border-left:5px solid var(--terracotta);border-radius:0 12px 12px 0;
  padding:.9rem 1.1rem;font-size:.92rem;margin-top:1rem}
footer{background:#1b2422;color:#cfc8b8;text-align:center;padding:2rem 1.3rem;font-size:.9rem}
footer a{color:#ffd9b8;font-weight:700}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""


def card_html(kind, href, cta, title, desc, primary):
    cls = "card card--primary" if primary else "card"
    dl = "" if kind in ("html", "md") else ' download'
    return (f'<a class="{cls}" href="{href}"{dl}>'
            f'<p class="card__kind">{title}</p>'
            f'<p class="card__title">{cta}</p>'
            f'<p class="card__desc">{inline.esc(desc)}</p>'
            f'<span class="card__cta">{cta}</span></a>')


def main() -> int:
    m = C.META
    csp = ("default-src 'none'; img-src data:; style-src 'unsafe-inline'; "
           "font-src data:; base-uri 'none'; form-action 'none'")
    cards = "\n".join(card_html(*c) for c in CARDS)
    html = f"""<!doctype html>
<html lang="{m['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<title>Student Voices 2025 — accessible editions</title>
<meta name="description" content="{inline.attr(m['description'])}">
<style>{FONTS_CSS}
:root{{
{css_vars()}
}}
{CSS}</style>
</head>
<body>
<a class="skip" href="#editions">Skip to the editions</a>
<header class="hero">
  <span class="blob blob--a" aria-hidden="true"></span>
  <span class="blob blob--b" aria-hidden="true"></span>
  <div class="wrap">
    <p class="kicker">UC&nbsp;Davis Centers for Violence Prevention &times; Impact&nbsp;Sac</p>
    <h1><span class="t-name display">Student Voices</span><span class="t-year display">{m['year']}</span></h1>
    <p class="tag">{inline.esc(m['tagline'])}</p>
    <p class="lede">{inline.esc(m['description'])}</p>
  </div>
</header>
<main id="editions">
  <div class="cards">
{cards}
  </div>
  <section class="about">
    <h2>About this accessible edition</h2>
    <p>This is a faithful, accessible re-creation of the Impact&nbsp;Sac Student
       Voices 2025 Report. The report text and every youth quote are reproduced
       verbatim. The HTML and PDF editions meet WCAG&nbsp;2.1&nbsp;AA, the PDF is
       tagged PDF/UA-1, and the original Canva PDF is included above for reference.</p>
    <p>Learn more: <a href="{m['impact_sac_url']}">Impact Sac</a> ·
       <a href="{m['cvp_url']}">UC Davis Centers for Violence Prevention</a>.</p>
    <p class="cite">{inline.esc(C.ACKNOWLEDGEMENTS['citation'])}</p>
  </section>
</main>
<footer>
  <p>Accessible edition · WCAG&nbsp;2.1&nbsp;AA · tagged PDF/UA-1 · built from a single
     verbatim source. Report &copy; its authors; see citation above.</p>
</footer>
</body>
</html>"""
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT}  ({len(html.encode())/1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
