# -*- coding: utf-8 -*-
"""Shared inline-text rendering helpers used by every builder.

Keeps escaping and the tiny **bold** convention identical across HTML and
Markdown so the deliverables never diverge.
"""
from __future__ import annotations

import re

_BOLD = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)


def esc(s: str) -> str:
    """Escape for HTML text content."""
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def attr(s: str) -> str:
    """Escape for an HTML attribute value (e.g. alt="...")."""
    return esc(s).replace('"', "&quot;")


def inline_html(s: str) -> str:
    """Escape, then render the **bold** convention as <strong>."""
    return _BOLD.sub(r"<strong>\1</strong>", esc(s))


def inline_md(s: str) -> str:
    """Markdown inline text. **bold** is already native Markdown.

    Escapes a leading '[' so a verbatim bracket like "[Drugs] make..." at the
    start of a blockquote line is never parsed as a reference link.
    """
    return re.sub(r"^\[", r"\\[", s)
