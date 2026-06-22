# -*- coding: utf-8 -*-
"""Generate the faithful Markdown edition from the single source of truth.

Quotes and report text are reproduced verbatim (via inline.inline_md); chart
tables come from charts.chart_table_md so numbers never drift. Writes
document/student-voices-2025.md with image paths relative to that file.
"""
from __future__ import annotations

import re
from pathlib import Path

import charts
import content as C
import inline

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "document" / "student-voices-2025.md"
IMG = "../assets/photos/"


def slug(text: str) -> str:
    s = text.lower()
    s = re.sub(r"[^a-z0-9 \-]", "", s)      # drop punctuation incl. & ? ’
    return s.replace(" ", "-")


def render_blocks(blocks) -> list[str]:
    out: list[str] = []
    for kind, payload in blocks:
        if kind == "p":
            out += [inline.inline_md(payload), ""]
        elif kind == "h":
            out += [f"#### {inline.inline_md(payload)}", ""]
        elif kind == "quote":
            lines = inline.inline_md(payload["text"])
            out.append("> " + lines)
            if payload.get("by"):
                out += [">", f"> — {payload['by']}"]
            out.append("")
        elif kind == "photo":
            p = C.PHOTOS[payload]
            out.append(f"![{p['alt']}]({IMG}{p['file']})")
            if p.get("caption"):
                out += ["", f"*“{p['caption']}”*"]
            if p.get("credit"):
                out += ["", f"**{p['credit']}**"]
            out.append("")
    return out


def main() -> int:
    m = C.META
    L: list[str] = []
    L += [f"# {m['title']} {m['year']}", ""]
    L += [f"*{m['subtitle']} — {m['publisher']} with {m['partner']}.*", ""]
    L += [f"**{m['tagline']}**", ""]

    # Editorial note
    e = C.EDITORIAL_NOTE
    L += [f"## {e['heading']}", ""]
    for p in e["paras"]:
        L += [inline.inline_md(p), ""]

    # Table of contents (built from the H2 headings actually emitted below)
    # Matches the original contents page (begins at Background); the
    # "What is Student Voices?" intro precedes the contents, as in the original.
    sections = [
        C.BACKGROUND["heading"], "Key Takeaways",
        "Theme Summaries", C.METHODOLOGY["heading"], C.DISCUSSION_GUIDE["heading"],
        C.ACKNOWLEDGEMENTS["heading"], C.BIOS["heading"],
    ]
    L += ["## Table of Contents", ""]
    L += [f"{i}. [{s}](#{slug(s)})" for i, s in enumerate(sections, 1)]
    L += [""]

    # What is Student Voices?
    a = C.ABOUT
    L += [f"## {a['heading']}", ""]
    L += render_blocks(a["intro"])
    for box in (a["about_impact_sac"], a["about_cvp"]):
        L += [f"### {box['heading']}", "", inline.inline_md(box["body"]), "",
              f"[{box['link_label']}]({box['url']})", ""]

    # Background
    b = C.BACKGROUND
    L += [f"## {b['heading']}", ""]
    L += render_blocks(b["blocks"])
    L += [f"### {b['research']['heading']}", ""]
    L += render_blocks(b["research"]["blocks"])

    # Key Takeaways
    L += ["## Key Takeaways", ""]
    for t in C.TAKEAWAYS:
        L.append(f"{t['num']}. **“{t['quote']}.”** {inline.inline_md(t['desc'])}")
    L += [""]

    # Theme Summaries
    L += ["## Theme Summaries", ""]
    for t in C.THEMES:
        L += [f"### Theme {t['num']} — “{t['title']}”", "",
              f"*{inline.inline_md(t['subtitle'])}*", ""]
        L += render_blocks(t["blocks"])

    # Methodology
    me = C.METHODOLOGY
    L += [f"## {me['heading']}", "", f"### {me['participants_heading']}", ""]
    L += render_blocks(me["participants"])
    L += [f"*{me['survey_caption']}*", ""]
    for k in charts.CHART_KEYS:
        L += [charts.chart_table_md(k), ""]
    L += [f"### {me['analysis_heading']}", ""]
    L += render_blocks(me["analysis"])

    # Discussion Guide
    g = C.DISCUSSION_GUIDE
    L += [f"## {g['heading']}", ""]
    for i, q in enumerate(g["questions"], 1):
        if isinstance(q, tuple):
            main_q, subs = q
            L.append(f"{i}. {inline.inline_md(main_q)}")
            for s in subs:
                L.append(f"   - {inline.inline_md(s)}")
        else:
            L.append(f"{i}. {inline.inline_md(q)}")
    L += [""]

    # Acknowledgements
    ack = C.ACKNOWLEDGEMENTS
    L += [f"## {ack['heading']}", "",
          f"### {ack['principal_authors_heading']}", "",
          f"*{ack['principal_authors_org']}*", ""]
    L += [f"- {x}" for x in ack["principal_authors"]] + [""]
    L += [f"### {ack['contributors_heading']}", ""]
    for c in ack["contributors"]:
        L += [f"**{c['org']}**", ""] + [f"- {p}" for p in c["people"]] + [""]
    L += [f"### {ack['acknowledgements_heading']}", "",
          inline.inline_md(ack["acknowledgements"]), ""]
    L += [f"- {t}" for t in ack["thanks"]] + [""]
    L += [f"### {ack['citation_heading']}", "", f"> {ack['citation']}", ""]

    # Bios
    L += [f"## {C.BIOS['heading']}", ""]
    for p in C.BIOS["people"]:
        L += [f"### {p['name']}", "", inline.inline_md(p["text"]), ""]

    L += ["---", "",
          "*Accessible edition (Markdown) of the Impact Sac Student Voices 2025 "
          "Report. Text and quotes reproduced verbatim from the original; see the "
          "HTML or tagged PDF/UA-1 editions for the designed layout.*", ""]

    text = "\n".join(L).rstrip() + "\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")

    # self-checks
    assert text.count("\n# ") + text.startswith("# ") == 1, "exactly one H1"
    for t in C.THEMES:
        assert f"“{t['title']}”" in text, f"missing theme {t['num']}"
    for p in C.BIOS["people"]:
        assert f"### {p['name']}" in text, f"missing bio {p['name']}"
    for k in charts.CHART_KEYS:
        assert f"**{C.CHARTS[k]['title']}**" in text, f"missing chart {k}"
    print(f"wrote {OUT}  ({len(L)} lines, {len(text)//1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
