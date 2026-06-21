# -*- coding: utf-8 -*-
"""Accessible demographic figures for the Methodology page.

Pattern (WCAG 2.1 AA + PDF/UA-1 safe):
  * The visual layer is purely DECORATIVE (aria-hidden): a donut drawn from
    stroke-dasharray arcs, or CSS bar fills. It contains NO <text>, so axe-core
    never raises SVG-text contrast failures, and inline aria-hidden SVG emits no
    /Figure in the tagged PDF.
  * The accessible representation is a real data <table> (caption + th scope).
    For donuts the table doubles as a colour legend (decorative swatches keyed to
    the arc colours); for bars the table rows carry the bar fills.
All numeric/category text sits on a light background -> high contrast.
"""
from __future__ import annotations

from content import CHARTS, METHODOLOGY

CHART_KEYS = ["gender", "grade", "race", "languages"]

# Segment palette — keyed by position; matches the CSS brand tokens. Decorative.
SEG = ["#176f6c", "#c2622d", "#7a5f8e", "#2a9d8a", "#bf8a3d", "#9b7aad"]

_R = 15.91549430918954  # radius so circumference == 100 (percent == arc length)


def _donut_svg(data) -> str:
    """Decorative donut from stacked dash-array arcs. No text inside."""
    segs = []
    offset = 25.0  # start the first arc at 12 o'clock
    for i, (_label, pct) in enumerate(data):
        color = SEG[i % len(SEG)]
        segs.append(
            f'<circle class="donut__seg" cx="21" cy="21" r="{_R:.4f}" '
            f'fill="none" stroke="{color}" stroke-width="7.5" '
            f'stroke-dasharray="{pct} {100 - pct}" '
            f'stroke-dashoffset="{offset:.2f}"/>'
        )
        offset -= pct
    return (
        '<svg class="donut" viewBox="0 0 42 42" aria-hidden="true" '
        'focusable="false" preserveAspectRatio="xMidYMid meet">'
        '<circle cx="21" cy="21" r="15.9155" fill="none" stroke="#e8e0cf" '
        'stroke-width="7.5"/>'
        + "".join(segs)
        + '<circle cx="21" cy="21" r="11.4" fill="#fffdf8"/></svg>'
    )


def _swatch(i: int) -> str:
    return (f'<span class="swatch" aria-hidden="true" '
            f'style="background:{SEG[i % len(SEG)]}"></span>')


def _select_note(select: str) -> str:
    return ("Students could select all that apply, so shares total more than 100%."
            if select == "multi" else
            "Shares are mutually exclusive and total 100%.")


def chart_figure_html(key: str) -> str:
    c = CHARTS[key]
    fid = f"ch-{key}"
    rows = []
    is_bar = c["kind"] == "bar"
    for i, (label, pct) in enumerate(c["data"]):
        if is_bar:
            cell = (f'<td class="bar"><span class="bar__track">'
                    f'<span class="bar__fill" aria-hidden="true" '
                    f'style="width:{pct}%;background:{SEG[i % len(SEG)]}"></span>'
                    f'</span><span class="bar__val">{pct}%</span></td>')
        else:
            cell = (f'<td class="share"><span class="share__in">{_swatch(i)}'
                    f'<span class="share__v">{pct}%</span></span></td>')
        rows.append(f'<tr><th scope="row">{label}</th>{cell}</tr>')

    viz = "" if is_bar else f'<div class="chart__viz">{_donut_svg(c["data"])}</div>'
    note = f'<p class="chart__note">{c["note"]}</p>' if c.get("note") else ""
    col2 = "Share" if not is_bar else "Share of students"

    return (
        f'<figure class="chart chart--{c["kind"]}" role="group" '
        f'aria-labelledby="{fid}-t">\n'
        f'  <figcaption id="{fid}-t" class="chart__title">{c["title"]}</figcaption>\n'
        f'  {viz}\n'
        f'  <table class="chart__data">\n'
        f'    <caption class="chart__caption">'
        f'{_select_note(c["select"])} Based on {METHODOLOGY["survey_n"]} '
        f'students surveyed.</caption>\n'
        f'    <thead><tr><th scope="col">Category</th>'
        f'<th scope="col">{col2}</th></tr></thead>\n'
        f'    <tbody>\n      ' + "\n      ".join(rows) + '\n    </tbody>\n'
        f'  </table>\n'
        f'  {note}\n'
        f'</figure>'
    )


def chart_table_md(key: str) -> str:
    """Markdown data table for a chart (used by the Markdown deliverable)."""
    c = CHARTS[key]
    lines = [
        f'**{c["title"]}** — {_select_note(c["select"])}',
        "",
        "| Category | Share |",
        "| --- | ---: |",
    ]
    for label, pct in c["data"]:
        lines.append(f"| {label} | {pct}% |")
    if c.get("note"):
        lines += ["", c["note"]]
    return "\n".join(lines)


if __name__ == "__main__":  # quick self-check
    for k in CHART_KEYS:
        html = chart_figure_html(k)
        assert 'role="group"' in html and "chart__data" in html
        assert "<text" not in html, f"{k}: SVG must contain no <text>"
        print(f"{k:10s} ok  ({len(html):4d} chars html, "
              f"{len(chart_table_md(k))} chars md)")
    print("charts.py OK")
