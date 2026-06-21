# -*- coding: utf-8 -*-
"""PDF/UA-1 conformance spot-check for the tagged PDF (pikepdf).

Verifies the structural + metadata signals a real PDF/UA validator and a
screen reader rely on: marked content, a structure tree, document language,
DisplayDocTitle, the pdfuaid:part=1 XMP claim, a title, and that every tagged
/Figure carries an /Alt (or /ActualText). Exit non-zero on any hard failure.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import pikepdf

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = ROOT / "document" / "student-voices-2025.pdf"


def walk(node, tally: Counter, figures: list, depth=0, seen=None):
    """Recursively walk the structure tree collecting /S types and figures."""
    if depth > 400:
        return
    if seen is None:
        seen = set()
    try:
        obj = node
        oid = getattr(obj, "objgen", None)
        if oid and oid != (0, 0):
            if oid in seen:
                return
            seen.add(oid)
        if isinstance(obj, pikepdf.Dictionary):
            s = obj.get("/S")
            if s is not None:
                name = str(s).lstrip("/")
                tally[name] += 1
                if name == "Figure":
                    has_alt = ("/Alt" in obj) or ("/ActualText" in obj)
                    figures.append(has_alt)
            k = obj.get("/K")
            if k is not None:
                walk(k, tally, figures, depth + 1, seen)
        elif isinstance(obj, pikepdf.Array):
            for item in obj:
                walk(item, tally, figures, depth + 1, seen)
    except Exception:
        pass


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    if not path.exists():
        print(f"SKIP: PDF not found at {path} (build it first: make pdf)")
        return 2
    pdf = pikepdf.open(str(path))
    root = pdf.Root
    results: list[tuple[str, bool, str]] = []

    def check(label, cond, detail=""):
        results.append((label, bool(cond), detail))

    # MarkInfo /Marked
    marked = False
    try:
        marked = bool(root.MarkInfo.Marked)
    except Exception:
        pass
    check("MarkInfo /Marked true", marked)

    check("StructTreeRoot present", "/StructTreeRoot" in root)

    lang = str(root.get("/Lang", "")) if "/Lang" in root else ""
    check("Document /Lang set", lang.startswith("en"), lang)

    ddt = False
    try:
        ddt = bool(root.ViewerPreferences.DisplayDocTitle)
    except Exception:
        pass
    check("ViewerPreferences/DisplayDocTitle true", ddt)

    # XMP pdfuaid:part == 1  and a Title
    xmp = ""
    try:
        xmp = bytes(root.Metadata.read_bytes()).decode("utf-8", "replace")
    except Exception:
        try:
            with pdf.open_metadata() as md:
                xmp = str(dict(md))
        except Exception:
            pass
    ua = bool(re.search(r'pdfuaid:part>\s*1\s*<|pdfuaid:part=["\']1["\']', xmp))
    check("XMP pdfuaid:part = 1", ua)
    has_title = bool(re.search(r"dc:title", xmp)) or ("/Title" in pdf.docinfo)
    check("Document title present", has_title)

    # structure tree tally + figure /Alt
    tally: Counter = Counter()
    figures: list[bool] = []
    try:
        walk(root.StructTreeRoot.get("/K"), tally, figures)
    except Exception as e:
        print("  (struct walk error:", e, ")")
    fig_ok = all(figures)
    check(f"Every /Figure has /Alt ({sum(figures)}/{len(figures)})",
          fig_ok, f"{len(figures)} figures")

    # report
    print(f"PDF/UA-1 check — {path.name}\n" + "=" * 60)
    for label, ok, detail in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}"
              + (f"  ({detail})" if detail else ""))
    print("-" * 60)
    print("structure elements:",
          ", ".join(f"{k}×{v}" for k, v in sorted(tally.items())) or "(none)")
    npages = len(pdf.pages)
    print(f"pages: {npages}")
    hard = [ok for label, ok, _ in results]
    if all(hard):
        print("\nAll PDF/UA checks PASSED ✓")
        return 0
    print(f"\n{hard.count(False)} check(s) FAILED ✗")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
