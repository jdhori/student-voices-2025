# -*- coding: utf-8 -*-
"""Build the self-contained, accessible HTML edition (the design heart).

One file, zero external requests (strict CSP): fonts + photos are base64
data: URIs, styles are inline. The same render_html() feeds build_pdf.py, so
the tagged PDF inherits this document's structure and accessibility.

Design language mirrors the Canva original — teal / mauve / terracotta on warm
cream, Montserrat display + Work Sans body, layered rounded panels, scattered
dot-grids, oversized theme numbers, and pale-tint quote callouts — while every
piece of real content stays real, semantic text in a clean heading outline.
"""
from __future__ import annotations

import base64
import mimetypes
from pathlib import Path

import charts
import content as C
import inline
from fonts import FONTS_CSS
from tokens import css_vars

ROOT = Path(__file__).resolve().parent.parent
PHOTO_DIR = ROOT / "assets" / "photos"
OUT = ROOT / "document" / "student-voices-2025.html"

_ACCENT_CLASS = {"teal": "acc-teal", "purple": "acc-purple", "terracotta": "acc-terra"}
_data_cache: dict[str, str] = {}


def data_uri(filename: str) -> str:
    if filename not in _data_cache:
        p = PHOTO_DIR / filename
        mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        _data_cache[filename] = f"data:{mime};base64,{b64}"
    return _data_cache[filename]


# --------------------------------------------------------------------------- #
# Fragment renderers
# --------------------------------------------------------------------------- #
def render_quote(q: dict) -> str:
    cls = "pq pq--feature" if q.get("feature") else "pq"
    by = q.get("by")
    cite = (f'<figcaption class="pq__by">— {inline.esc(by)}</figcaption>') if by else ""
    return (
        f'<figure class="{cls}">'
        f'<blockquote><p>{inline.inline_html(q["text"])}</p></blockquote>'
        f'{cite}</figure>'
    )


def render_photo(key: str, variant: str = "") -> str:
    p = C.PHOTOS[key]
    cap = ""
    if p.get("caption") or p.get("credit"):
        bits = []
        if p.get("caption"):
            bits.append(f'<span class="photo__quote">“{inline.esc(p["caption"])}”</span>')
        if p.get("credit"):
            bits.append(f'<span class="photo__credit">{inline.esc(p["credit"])}</span>')
        cap = '<figcaption class="photo__cap">' + "".join(bits) + "</figcaption>"
    cls = ("photo " + variant).strip()
    return (
        f'<figure class="{cls}"><span class="photo__frame">'
        f'<img src="{data_uri(p["file"])}" alt="{inline.attr(p["alt"])}" '
        f'loading="lazy" decoding="async"></span>{cap}</figure>'
    )


def render_blocks(blocks, hlevel: int = 4) -> str:
    out = []
    for kind, payload in blocks:
        if kind == "p":
            out.append(f"<p>{inline.inline_html(payload)}</p>")
        elif kind == "h":
            out.append(f'<h{hlevel} class="subhead">{inline.inline_html(payload)}</h{hlevel}>')
        elif kind == "quote":
            out.append(render_quote(payload))
        elif kind == "photo":
            out.append(render_photo(payload))
    return "\n".join(out)


def two_tone(light: str, bold: str, tag: str = "h2", cls: str = "", hid: str = "") -> str:
    idattr = f' id="{hid}"' if hid else ""
    light_span = f'<span class="t-light">{inline.esc(light)}</span> ' if light else ""
    return (f'<{tag}{idattr} class="h-two {cls}">'
            f'{light_span}<span class="t-bold">{inline.esc(bold)}</span></{tag}>')


def dotgrid(extra: str = "") -> str:
    return f'<span class="dots {extra}" aria-hidden="true"></span>'


# --------------------------------------------------------------------------- #
# Sections
# --------------------------------------------------------------------------- #
def hero() -> str:
    m = C.META
    return f"""
<header class="hero band band--teal" aria-label="Cover">
  <span class="blob blob--a" aria-hidden="true"></span>
  <span class="blob blob--b" aria-hidden="true"></span>
  {dotgrid("dots--hero1")}{dotgrid("dots--hero2")}
  <div class="wrap hero__wrap">
    <p class="hero__kicker">UC&nbsp;Davis Centers for Violence Prevention&nbsp;&times;&nbsp;Impact&nbsp;Sac</p>
    <h1 class="hero__title display">
      <span class="hero__sv">Student Voices</span><span class="hero__year">{m["year"]}</span>
    </h1>
    <p class="hero__tag">{inline.esc(m["tagline"])}</p>
    <p class="hero__lede">{inline.esc(m["lede"])}</p>
    <p class="hero__meta">A qualitative report · Sacramento · {inline.esc(m["source_event_date"])}</p>
  </div>
</header>"""


def about() -> str:
    a = C.ABOUT
    intro = render_blocks(a["intro"])
    b1, b2 = a["about_impact_sac"], a["about_cvp"]
    return f"""
<section id="about" class="band band--teal soft" aria-labelledby="about-h">
  <div class="wrap">
    {two_tone("What is", "Student Voices?", "h2", "on-dark", hid="about-h")}
    <div class="lede-prose on-dark-prose">{intro}</div>
    <div class="about-cards">
      <article class="about-card">
        <h3>{inline.esc(b1["heading"])}</h3>
        <p>{inline.esc(b1["body"])}</p>
        <p><a class="about-card__link" href="{b1['url']}">{inline.esc(b1["link_label"])}</a></p>
      </article>
      <article class="about-card">
        <h3>{inline.esc(b2["heading"])}</h3>
        <p>{inline.esc(b2["body"])}</p>
        <p><a class="about-card__link" href="{b2['url']}">{inline.esc(b2["link_label"])}</a></p>
      </article>
    </div>
    <p class="connect" aria-hidden="true"><span>Connect</span><span>to your</span><span>Power</span></p>
  </div>
</section>"""


def toc() -> str:
    items = "\n".join(
        f'<li><a href="#{anchor}"><span class="toc__n">{i:02d}</span>'
        f'<span class="toc__label">{inline.esc(label)}</span></a></li>'
        for i, (anchor, label) in enumerate(C.TOC, 1)
    )
    return f"""
<nav id="contents" class="band band--cream toc-band" aria-labelledby="toc-h">
  <div class="wrap toc-wrap">
    <div class="toc-head">{two_tone("Table of", "Contents", "h2", hid="toc-h")}</div>
    <ol class="toc">{items}</ol>
  </div>
</nav>"""


def background() -> str:
    b = C.BACKGROUND
    r = b["research"]
    return f"""
<section id="background" class="band band--cream" aria-labelledby="background-h">
  <span class="blob blob--c" aria-hidden="true"></span>
  <div class="wrap prose">
    {two_tone("", b["heading"], "h2", "solo", hid="background-h")}
    {render_blocks(b["blocks"])}
    <h3 class="subsection">{inline.esc(r["heading"])}</h3>
    {render_blocks(r["blocks"])}
  </div>
</section>"""


def takeaways() -> str:
    cards = []
    for i, t in enumerate(C.TAKEAWAYS):
        acc = _ACCENT_CLASS[C.ACCENTS[i % 3]]
        cards.append(
            f'<li class="tk {acc}"><span class="tk__num" aria-hidden="true">{t["num"]}</span>'
            f'<div class="tk__body"><p class="tk__quote">“{inline.esc(t["quote"])}”</p>'
            f'<p class="tk__desc">{inline.esc(t["desc"])}</p></div></li>'
        )
    return f"""
<section id="takeaways" class="band band--cream2 takeaways-band" aria-labelledby="takeaways-h">
  <span class="corner corner--terra" aria-hidden="true"></span>
  <span class="corner corner--purple" aria-hidden="true"></span>
  <div class="wrap">
    {two_tone("Key", "Takeaways", "h2", hid="takeaways-h")}
    <ol class="takeaways">{"".join(cards)}</ol>
  </div>
</section>"""


def themes() -> str:
    out = [f"""
<section id="themes" class="band band--teal theme-intro" aria-labelledby="themes-h">
  {dotgrid("dots--ti")}
  <div class="wrap">
    {two_tone("Theme", "Summaries", "h2", "on-dark", hid="themes-h")}
    <p class="theme-intro__lede on-dark-prose">Six cross-cutting themes lifted up by young people — in their own words.</p>
    {render_photo("event-group-table", "photo--wide photo--onteal")}
  </div>
</section>"""]
    for t in C.THEMES:
        acc = _ACCENT_CLASS[t["accent"]]
        out.append(f"""
<section class="band theme {acc}" aria-labelledby="theme-{t['num']}-h">
  <div class="wrap">
    <header class="theme__head">
      <span class="theme__num" aria-hidden="true">{t['num']}</span>
      <div class="theme__heads">
        <h3 id="theme-{t['num']}-h" class="theme__title">
          <span class="theme__eyebrow">Theme {t['num']}</span>
          “{inline.esc(t['title'])}”
        </h3>
        <p class="theme__subtitle">{inline.esc(t['subtitle'])}</p>
      </div>
    </header>
    <div class="prose theme__body">
      {render_blocks(t['blocks'])}
    </div>
  </div>
</section>""")
    return "\n".join(out)


def methodology() -> str:
    m = C.METHODOLOGY
    figs = "\n".join(charts.chart_figure_html(k) for k in charts.CHART_KEYS)
    return f"""
<section id="methodology" class="band band--cream" aria-labelledby="methodology-h">
  <div class="wrap prose">
    {two_tone("", m["heading"], "h2", "solo", hid="methodology-h")}
    <h3 class="subsection">{inline.esc(m["participants_heading"])}</h3>
    {render_blocks(m["participants"])}
    <div class="charts" role="group" aria-label="{inline.attr(m['survey_caption'])}">
      <p class="charts__cap">{inline.esc(m["survey_caption"])}</p>
      {figs}
    </div>
    <h3 class="subsection">{inline.esc(m["analysis_heading"])}</h3>
    {render_blocks(m["analysis"])}
    {render_photo("event-discussion-1", "photo--wide")}
  </div>
</section>"""


def discussion_guide() -> str:
    g = C.DISCUSSION_GUIDE
    items = []
    for q in g["questions"]:
        if isinstance(q, tuple):
            main, subs = q
            sub = "".join(f"<li>{inline.esc(s)}</li>" for s in subs)
            items.append(f'<li>{inline.esc(main)}<ol class="dg__sub" type="a">{sub}</ol></li>')
        else:
            items.append(f"<li>{inline.esc(q)}</li>")
    return f"""
<section id="discussion-guide" class="band band--purpletint" aria-labelledby="dg-h">
  <div class="wrap">
    {two_tone("Discussion", "Guide", "h2", hid="dg-h")}
    <p class="dg__intro">The semi-structured questions facilitators used at each table.</p>
    <ol class="dg">{"".join(items)}</ol>
  </div>
</section>"""


def acknowledgements() -> str:
    a = C.ACKNOWLEDGEMENTS
    pa = "".join(f"<li>{inline.esc(x)}</li>" for x in a["principal_authors"])
    contrib = "".join(
        f'<div class="contrib"><h4>{inline.esc(c["org"])}</h4><ul>'
        + "".join(f"<li>{inline.esc(p)}</li>" for p in c["people"]) + "</ul></div>"
        for c in a["contributors"]
    )
    thanks = "".join(f'<li class="thanks__chip">{inline.esc(t)}</li>' for t in a["thanks"])
    return f"""
<section id="acknowledgements" class="band band--cream" aria-labelledby="ack-h">
  <div class="wrap prose">
    {two_tone("Authorship &", "Acknowledgements", "h2", hid="ack-h")}
    <h3 class="subsection">{inline.esc(a["principal_authors_heading"])}</h3>
    <p class="org-line">{inline.esc(a["principal_authors_org"])}</p>
    <ul class="people">{pa}</ul>
    <h3 class="subsection">{inline.esc(a["contributors_heading"])}</h3>
    <div class="contribs">{contrib}</div>
    <h3 class="subsection">{inline.esc(a["acknowledgements_heading"])}</h3>
    <p>{inline.esc(a["acknowledgements"])}</p>
    <ul class="thanks" aria-label="Thanks">{thanks}</ul>
    <h3 class="subsection" id="citation">{inline.esc(a["citation_heading"])}</h3>
    <p class="citation">{inline.esc(a["citation"])}</p>
  </div>
</section>"""


def bios() -> str:
    cards = "".join(
        f'<article class="bio"><span class="bio__photo">'
        f'<img src="{data_uri(C.PHOTOS[p["photo"]]["file"])}" '
        f'alt="{inline.attr(C.PHOTOS[p["photo"]]["alt"])}" loading="lazy"></span>'
        f'<div class="bio__body"><h3>{inline.esc(p["name"])}</h3>'
        f'<p>{inline.esc(p["text"])}</p></div></article>'
        for p in C.BIOS["people"]
    )
    return f"""
<section id="bios" class="band band--cream2" aria-labelledby="bios-h">
  <div class="wrap">
    {two_tone("Youth Researcher", "Biographies", "h2", hid="bios-h")}
    <div class="bios">{cards}</div>
  </div>
</section>"""


def closing_photo() -> str:
    return f"""
<section class="band band--teal closing" aria-label="Student Voices participants">
  {dotgrid("dots--close")}
  <div class="wrap">
    {render_photo("event-group-photo", "photo--wide photo--onteal")}
  </div>
</section>"""


def editorial_note() -> str:
    e = C.EDITORIAL_NOTE
    paras = "\n".join(f"<p>{inline.inline_html(p)}</p>" for p in e["paras"])
    return f"""
<section id="about-edition" class="band band--cream note" aria-labelledby="note-h">
  <div class="wrap prose">
    <h2 id="note-h" class="h-two"><span class="t-bold">{inline.esc(e["heading"])}</span></h2>
    {paras}
  </div>
</section>"""


def footer() -> str:
    m = C.META
    return f"""
<footer class="band band--inkfoot" aria-label="About this document">
  <div class="wrap">
    <p class="foot__title display">Student Voices 2025</p>
    <p class="foot__cite">{inline.esc(C.ACKNOWLEDGEMENTS["citation"])}</p>
    <p class="foot__links">
      <a href="{m['impact_sac_url']}">Impact Sac</a> ·
      <a href="{m['cvp_url']}">UC Davis Centers for Violence Prevention</a>
    </p>
    <p class="foot__note">Accessible edition · WCAG&nbsp;2.1&nbsp;AA · tagged PDF/UA-1. Report text and quotes reproduced verbatim from the original.</p>
  </div>
</footer>"""


# --------------------------------------------------------------------------- #
# CSS
# --------------------------------------------------------------------------- #
def build_css(for_print: bool) -> str:
    return (
        FONTS_CSS + "\n" + ":root{\n" + css_vars() + "\n"
        "--maxw:64rem;--radius:28px;--shadow:0 18px 50px -28px rgba(36,31,27,.5);\n"
        "}\n" + BASE_CSS + ("\n" + PRINT_CSS if True else "")
    )


BASE_CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);
  font-family:'Work Sans',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;
  font-size:clamp(1rem,.96rem+.2vw,1.12rem);line-height:1.62;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
.display,h1,h2,h3,.h-two,.theme__num,.tk__num,.foot__title{
  font-family:'Montserrat',system-ui,sans-serif}
img{max-width:100%;height:auto}
a{color:var(--teal-deep);text-underline-offset:3px;text-decoration-thickness:.08em}
a:hover{text-decoration-thickness:.14em}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:6px;
  box-shadow:0 0 0 6px rgba(255,253,248,.85)}
.band--teal :focus-visible,.band--inkfoot :focus-visible{outline-color:#fff;box-shadow:0 0 0 6px rgba(20,87,82,.6)}
.sr-only{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;
  overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.skip{position:absolute;left:1rem;top:-3.5rem;z-index:50;background:var(--surface);
  color:var(--teal-deep);padding:.7rem 1.1rem;border-radius:0 0 12px 12px;
  font-weight:700;transition:top .15s ease}
.skip:focus{top:0}

/* ---- bands & rhythm ---- */
.band{position:relative;overflow:clip;padding:clamp(2.6rem,5.5vw,5.5rem) 1.25rem}
.wrap{max-width:var(--maxw);margin-inline:auto;position:relative;z-index:2}
.band--cream{background:var(--cream)}
.band--cream2{background:var(--cream-2)}
.band--teal{background:var(--teal);color:var(--on-teal)}
.band--purpletint{background:var(--purple-tint)}
.band--inkfoot{background:#1b2422;color:#e9e3d5}
.prose>p,.prose .pq,.prose .photo,.lede-prose>p{margin:0 0 1.1rem}
.prose{max-width:48rem;margin-inline:auto}

/* ---- two-tone headings ---- */
.h-two{font-weight:300;font-size:clamp(2rem,1.2rem+3.4vw,3.5rem);line-height:1.02;
  letter-spacing:-.01em;margin:0 0 1.4rem}
.h-two .t-light{font-weight:300;color:var(--ink)}
.h-two .t-bold{font-weight:700;color:var(--teal-deep)}
.h-two.solo .t-bold{color:var(--teal-deep)}
.h-two.on-dark .t-light{color:var(--on-teal-2)}
.h-two.on-dark .t-bold{color:#fff}
.subsection{font-family:'Montserrat';font-weight:700;color:var(--purple-deep);
  font-size:clamp(1.3rem,1.05rem+1vw,1.7rem);margin:2.2rem 0 .8rem}
.subhead{font-family:'Montserrat';font-weight:600;color:var(--terracotta-text);
  font-size:1.08rem;margin:1.6rem 0 .6rem}

/* ---- hero ---- */
.hero{padding-top:clamp(3rem,7vw,6rem);padding-bottom:clamp(3rem,7vw,6rem)}
.hero__wrap{text-align:left;max-width:42rem}
.hero__kicker{text-transform:uppercase;letter-spacing:.16em;font-weight:600;
  font-size:.82rem;color:var(--on-teal-2);margin:0 0 1.2rem}
.hero__title{margin:0;line-height:.92;display:flex;flex-direction:column;
  align-items:flex-start;gap:.5rem}
.hero__sv{font-weight:700;font-size:clamp(2.8rem,1.5rem+8vw,6.6rem);
  background:var(--purple);color:#fff;padding:.22em .42em .26em;border-radius:.16em;
  letter-spacing:-.02em;box-shadow:var(--shadow)}
.hero__year{font-weight:700;font-size:clamp(1.6rem,1rem+3.6vw,3.2rem);
  background:var(--cream);color:var(--terracotta-text);padding:.28em .85em;
  border-radius:.22em;letter-spacing:.18em}
.hero__tag{font-family:'Montserrat';font-weight:600;font-size:clamp(1.1rem,.9rem+1vw,1.5rem);
  color:#fff;margin:1.6rem 0 .4rem}
.hero__lede{max-width:38rem;color:var(--on-teal);margin:.2rem 0 1rem}
.hero__meta{font-size:.85rem;letter-spacing:.04em;color:var(--on-teal-2);margin:0}

/* decorative blobs + dot grids (aria-hidden) */
.blob{position:absolute;border-radius:50%;z-index:1;pointer-events:none}
.blob--a{width:22rem;height:22rem;background:var(--purple);top:-8rem;right:-7rem}
.blob--b{width:11rem;height:11rem;background:var(--terracotta);bottom:-4rem;right:-3rem;left:auto}
.blob--c{width:16rem;height:16rem;background:rgba(122,95,142,.14);top:2rem;right:-6rem}
.dots{position:absolute;z-index:1;pointer-events:none;opacity:.5;
  background-image:radial-gradient(currentColor 2.1px,transparent 2.2px);
  background-size:17px 17px;color:rgba(255,253,248,.55)}
.dots--hero1{width:8rem;height:6rem;top:2rem;right:11%}
.dots--hero2{width:7rem;height:6rem;bottom:2.5rem;right:4%;color:rgba(255,253,248,.4)}
.dots--ti{width:9rem;height:6rem;top:1.5rem;right:6%}
.dots--close{width:9rem;height:6rem;bottom:1.5rem;left:5%}

/* ---- about ---- */
.band--teal.soft{background:var(--teal)}
.on-dark-prose,.on-dark-prose p{color:var(--on-teal)}
.lede-prose{max-width:46rem;font-size:1.06rem}
.about-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));
  gap:1.2rem;margin:1.8rem 0}
.about-card{background:var(--surface);color:var(--ink);border-radius:22px;
  padding:1.4rem 1.5rem;box-shadow:var(--shadow)}
.about-card h3{margin:0 0 .5rem;color:var(--teal-deep);font-size:1.12rem;font-weight:700}
.about-card p{margin:.2rem 0}
.about-card__link{font-weight:700}
.connect{display:flex;flex-wrap:wrap;gap:.4em;font-family:'Montserrat';font-weight:700;
  font-size:clamp(2rem,1.2rem+4vw,4rem);line-height:.95;margin:2rem 0 0;
  text-transform:uppercase;letter-spacing:-.01em}
.connect span:nth-child(1){color:var(--cream)}
.connect span:nth-child(2){color:var(--on-teal-2);font-weight:300}
.connect span:nth-child(3){color:#fff;background:var(--terracotta-text);
  display:inline-block;padding:.28em .5em;border-radius:.22em}

/* ---- TOC ---- */
.toc-band{padding-block:clamp(2.4rem,4vw,4rem)}
.toc-head{background:var(--purple);color:#fff;border-radius:24px 24px 0 0;
  padding:1.7rem 1.9rem 2.1rem;margin-bottom:-1.2rem;width:min(100%,40rem);box-shadow:var(--shadow)}
.toc-head .h-two{margin:0}
.toc-head .t-light{color:var(--on-teal-2)}.toc-head .t-bold{color:#fff}
.toc{list-style:none;margin:0;padding:1.8rem clamp(1.2rem,3vw,2.4rem);
  background:var(--surface);border-radius:6px 24px 24px 24px;box-shadow:var(--shadow);
  counter-reset:none}
.toc li+li{border-top:1px solid var(--cream-2)}
.toc a{display:flex;align-items:baseline;gap:1.2rem;padding:.85rem .4rem;
  text-decoration:none;color:var(--ink)}
.toc a:hover .toc__label{color:var(--teal-deep);text-decoration:underline}
.toc__n{font-family:'Montserrat';font-weight:700;color:var(--terracotta-text);
  font-size:1.2rem;min-width:2.2rem}
.toc__label{font-family:'Montserrat';font-weight:600;font-size:1.05rem}

/* ---- pull quotes ---- */
.acc-teal{--accent:var(--teal);--accent-tint:var(--teal-tint);--accent-ink:var(--teal-deep)}
.acc-purple{--accent:var(--purple);--accent-tint:var(--purple-tint);--accent-ink:var(--purple-deep)}
.acc-terra{--accent:var(--terracotta);--accent-tint:var(--terracotta-tint);--accent-ink:var(--terracotta-text)}
.pq{--accent-tint:var(--teal-tint);--accent-ink:var(--teal-deep);
  position:relative;background:var(--accent-tint);border-radius:20px;
  padding:1.4rem 1.6rem 1.4rem 2.6rem;margin:1.3rem 0;border-left:5px solid var(--accent-ink)}
.pq::before{content:"\201C";position:absolute;left:.5rem;top:.1rem;
  font-family:'Montserrat';font-weight:700;font-size:2.6rem;line-height:1;
  color:var(--accent-ink);opacity:.5}
.pq blockquote{margin:0}.pq p{margin:0}
.pq--feature p{font-family:'Montserrat';font-weight:600;font-size:clamp(1.1rem,1rem+.6vw,1.4rem);
  line-height:1.4;color:var(--ink)}
.pq__by{margin-top:.6rem;font-weight:700;color:var(--accent-ink);font-size:.95rem}

/* ---- takeaways ---- */
.takeaways-band{padding-block:clamp(2.6rem,5vw,5rem)}
.takeaways{list-style:none;margin:1.6rem 0 0;padding:0;display:grid;
  grid-template-columns:repeat(auto-fit,minmax(16rem,1fr));gap:1.4rem 2.2rem}
.tk{display:flex;gap:1rem;align-items:flex-start;background:var(--surface);
  border-radius:20px;padding:1.3rem 1.4rem;box-shadow:var(--shadow)}
.tk__num{font-weight:700;font-size:clamp(2.4rem,2rem+1.5vw,3.3rem);line-height:.9;
  color:var(--accent-ink);min-width:1.6em}
.tk__quote{font-family:'Montserrat';font-weight:700;color:var(--accent-ink);
  font-size:1.12rem;margin:.1rem 0 .4rem}
.tk__desc{margin:0;color:var(--ink-soft)}
.corner{position:absolute;z-index:1;pointer-events:none}
.corner--terra{width:13rem;height:7rem;background:var(--terracotta);
  border-radius:0 0 0 60px;top:0;right:0;opacity:.92}
.corner--purple{width:100%;height:5rem;background:var(--purple);
  border-radius:60px 60px 0 0;bottom:-1px;left:0;opacity:.9}

/* ---- themes ---- */
.theme-intro{background:var(--teal)}
.theme-intro__lede{font-size:1.1rem;max-width:36rem;margin:.4rem 0 1.8rem}
.theme{padding-block:clamp(2.4rem,4.5vw,4.5rem)}
.theme:nth-of-type(even){background:var(--surface)}
.theme:nth-of-type(odd){background:var(--cream)}
.theme__head{display:flex;gap:1.2rem;align-items:flex-start;margin-bottom:1.4rem;
  border-bottom:3px solid var(--accent-tint);padding-bottom:1.1rem}
.theme__num{font-weight:700;font-size:clamp(3.2rem,2rem+6vw,6rem);line-height:.8;
  color:var(--accent-ink)}
.theme__eyebrow{display:block;text-transform:uppercase;letter-spacing:.18em;
  font-family:'Work Sans';font-weight:700;font-size:.74rem;color:var(--accent-ink);
  margin-bottom:.3rem}
.theme__title{font-weight:700;font-size:clamp(1.5rem,1.1rem+2vw,2.4rem);line-height:1.05;
  margin:.2rem 0 0;color:var(--ink)}
.theme__subtitle{font-family:'Montserrat';font-weight:300;font-size:clamp(1rem,.95rem+.5vw,1.25rem);
  color:var(--accent-ink);margin:.7rem 0 0}
.theme__body .pq{--accent-tint:var(--accent-tint);--accent-ink:var(--accent-ink)}

/* ---- photos ---- */
.photo{margin:1.6rem auto}
.photo__frame{display:block;background:#fff;padding:.55rem;border-radius:20px;
  box-shadow:var(--shadow);line-height:0}
.photo__frame img{width:100%;border-radius:13px;display:block}
.photo--wide{max-width:46rem}
.photo--onteal .photo__cap{color:var(--on-teal)}
.photo__cap{margin:.7rem .2rem 0;font-size:.92rem;line-height:1.5}
.photo__quote{display:block;font-style:italic;color:var(--ink-soft)}
.photo--onteal .photo__quote{color:var(--on-teal)}
.photo__credit{display:block;margin-top:.35rem;font-weight:700;font-size:.82rem;
  text-transform:uppercase;letter-spacing:.06em;color:var(--teal-deep)}
.photo--onteal .photo__credit{color:var(--on-teal-2)}

/* ---- charts ---- */
.charts__cap{font-family:'Montserrat';font-weight:600;color:var(--ink-soft);
  text-align:center;margin:1.4rem 0 .4rem}
.charts{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));
  gap:1.4rem;margin:1rem 0 1.4rem}
.chart{margin:0;background:var(--surface);border-radius:18px;padding:1.2rem 1.3rem;
  box-shadow:var(--shadow)}
.chart__title{font-family:'Montserrat';font-weight:700;color:var(--teal-deep);
  font-size:1.05rem;margin:0 0 .7rem;text-align:center}
.chart__viz{display:flex;justify-content:center;margin:.2rem 0 1rem}
.donut{width:clamp(8rem,40%,11rem);height:auto}
.donut__seg{transition:none}
.chart__data{width:100%;border-collapse:collapse;font-size:.92rem}
.chart__data th,.chart__data td{text-align:left;padding:.32rem .3rem;
  border-bottom:1px solid var(--cream-2)}
.chart__data thead th{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;
  color:var(--ink-soft)}
.chart__data caption{caption-side:bottom;text-align:left;font-size:.74rem;
  color:var(--ink-soft);line-height:1.42;padding:.55rem .1rem 0}
.chart__data th[scope=row]{font-weight:600}
.share{text-align:right}
.share__in{display:inline-flex;align-items:center;gap:.45rem;font-weight:700}
.swatch{width:.85rem;height:.85rem;border-radius:3px;flex:none;display:inline-block}
.bar{vertical-align:middle}
.bar__track{display:inline-block;width:60%;min-width:5rem;height:.7rem;background:var(--cream-2);
  border-radius:999px;vertical-align:middle;overflow:hidden}
.bar__fill{display:block;height:100%;border-radius:999px}
.bar__val{margin-left:.5rem;font-weight:700}
.chart__note{font-size:.78rem;color:var(--ink-soft);margin:.7rem 0 0;line-height:1.45}

/* ---- discussion guide ---- */
.dg__intro{max-width:42rem;color:var(--ink-soft)}
.dg{counter-reset:dg;list-style:none;max-width:50rem;margin:1.4rem 0 0;padding:0;
  display:grid;gap:.7rem}
.dg>li{counter-increment:dg;position:relative;background:var(--surface);
  border-radius:14px;padding:1rem 1.1rem 1rem 3.4rem;box-shadow:0 8px 26px -20px rgba(36,31,27,.5)}
.dg>li::before{content:counter(dg);position:absolute;left:1rem;top:.9rem;
  font-family:'Montserrat';font-weight:700;color:var(--purple-deep);
  background:var(--purple-tint);width:1.7rem;height:1.7rem;border-radius:50%;
  display:grid;place-items:center;font-size:.9rem}
.dg__sub{margin:.6rem 0 0;padding-left:1.2rem;color:var(--ink-soft)}

/* ---- acknowledgements ---- */
.org-line{font-weight:700;color:var(--teal-deep);margin:.2rem 0 .6rem}
.people{margin:.3rem 0;padding-left:1.1rem}
.contribs{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1.2rem}
.contrib h4{font-family:'Montserrat';font-weight:700;color:var(--terracotta-text);margin:.4rem 0 .4rem}
.contrib ul{margin:0;padding-left:1.1rem}
.thanks{list-style:none;display:flex;flex-wrap:wrap;gap:.8rem;margin:1rem 0 0;padding:0}
.thanks__chip{background:var(--teal);color:#fff;font-family:'Montserrat';font-weight:700;
  padding:.7rem 1.2rem;border-radius:999px;font-size:.95rem;text-align:center}
.thanks__chip:nth-child(2){background:var(--purple)}
.citation{background:var(--surface);border-left:5px solid var(--terracotta);
  border-radius:0 14px 14px 0;padding:1rem 1.2rem;color:var(--ink);box-shadow:var(--shadow)}

/* ---- bios ---- */
.bios{display:grid;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));gap:1.6rem;margin-top:1.6rem}
.bio{background:var(--surface);border-radius:22px;padding:1.5rem;box-shadow:var(--shadow);
  display:flex;flex-direction:column;gap:1rem}
.bio__photo{display:block;width:8rem;height:8rem;flex:none}
.bio__photo img{width:8rem;height:8rem;border-radius:50%;object-fit:cover;
  border:5px solid var(--cream-2)}
.bio__body h3{margin:0 0 .5rem;color:var(--purple-deep);font-size:1.3rem;font-weight:700}
.bio__body p{margin:0;color:var(--ink)}

/* ---- editorial note + footer ---- */
.note .h-two{margin-bottom:1rem}
.note p{max-width:46rem}
.closing{background:var(--teal)}
.band--inkfoot{text-align:center}
.foot__title{font-weight:700;font-size:1.6rem;margin:0 0 .6rem;color:#fff}
.foot__cite{max-width:40rem;margin:.4rem auto;color:#cfc8b8;font-size:.9rem}
.foot__links a{color:#ffd9b8;font-weight:700}
.foot__note{color:#a9a294;font-size:.82rem;margin-top:1rem}

@media (max-width:560px){
  .theme__head{flex-direction:column;gap:.3rem}
  .hero__title{gap:.7rem}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
@media (prefers-contrast:more){.pq,.tk,.about-card,.chart,.bio,.dg>li{outline:1px solid var(--ink-soft)}}
"""

PRINT_CSS = r"""
@media print{
  @page{size:Letter;margin:18mm 16mm 20mm;
    @bottom-center{content:counter(page) " / " counter(pages);
      font-family:'Work Sans';font-size:9pt;color:#6b655c}
    @top-right{content:"Student Voices 2025";font-family:'Montserrat';font-size:8pt;
      color:#9a9486;letter-spacing:.08em}}
  html,body{background:#fff}
  .skip,.blob,.dots,.corner{display:none!important}
  .band{padding:0 0 8mm!important;overflow:visible;background:#fff!important;color:var(--ink)!important}
  .band--teal,.band--inkfoot,.theme-intro,.closing,.band--teal.soft{background:#fff!important;color:var(--ink)!important}
  .hero{padding-top:6mm!important}
  .hero__kicker,.hero__lede,.hero__meta{color:var(--ink-soft)!important}
  .hero__tag{color:var(--teal-deep)!important}
  .hero__sv{box-shadow:none}
  .h-two.on-dark .t-light{color:var(--ink)!important}
  .h-two.on-dark .t-bold{color:var(--teal-deep)!important}
  .on-dark-prose,.on-dark-prose p{color:var(--ink)!important}
  .photo--onteal .photo__cap,.photo--onteal .photo__quote{color:var(--ink-soft)!important}
  .photo--onteal .photo__credit{color:var(--teal-deep)!important}
  .connect{display:none}
  .card,.tk,.about-card,.chart,.bio,.dg>li,.citation,.toc,.toc-head,.photo__frame{box-shadow:none!important}
  .about-card,.tk,.chart,.bio,.dg>li{border:1px solid #ded6c4}
  h1,h2,h3{break-after:avoid}
  .theme__head,.subsection,.subhead{break-after:avoid}
  .pq,.photo,figure,.tk,.chart,.bio,.about-card,table,tr{break-inside:avoid}
  .chart__data caption{break-after:avoid}
  section[id]{break-before:page}
  #about{break-before:auto}
  .hero{break-after:page}
  h1{string-set:doctitle content()}
  h2{bookmark-level:1;bookmark-label:content()}
  h3{bookmark-level:2;bookmark-label:content()}
}
"""


# --------------------------------------------------------------------------- #
# Document assembly
# --------------------------------------------------------------------------- #
def render_html(for_print: bool = False) -> str:
    m = C.META
    css = build_css(for_print)
    body_class = "is-print" if for_print else ""
    csp = ("default-src 'none'; img-src data:; style-src 'unsafe-inline'; "
           "font-src data:; base-uri 'none'; form-action 'none'")
    sections = "\n".join([
        about(), toc(), background(), takeaways(), themes(),
        methodology(), discussion_guide(), acknowledgements(), bios(),
        closing_photo(), editorial_note(),
    ])
    return f"""<!doctype html>
<html lang="{m['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<title>{inline.esc(m['subtitle'])}</title>
<meta name="description" content="{inline.attr(m['description'])}">
<meta name="author" content="{inline.attr(m['publisher'])}">
<meta name="keywords" content="{inline.attr(', '.join(m['keywords']))}">
<meta name="dcterms.title" content="{inline.attr(m['subtitle'])}">
<style>{css}</style>
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to main content</a>
{hero()}
<main id="main">
{sections}
</main>
{footer()}
</body>
</html>"""


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = render_html(for_print=False)
    OUT.write_text(html, encoding="utf-8")
    kb = len(html.encode("utf-8")) / 1024
    print(f"wrote {OUT}  ({kb:.0f} KB, {html.count('<section')} sections, "
          f"{html.count('<img')} images)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
