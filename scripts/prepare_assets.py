"""Extract, optimize, and privacy-strip the report's photographs.

Reproducible from the original Canva PDF: runs `pdfimages -all -p` into a temp
directory, maps the deterministic (page, sequence) filenames to semantic asset
names, then resizes, recompresses, and strips ALL metadata (EXIF/GPS) before
writing JPEGs into assets/photos/.

Privacy note: the source photos are personal phone photos taken by youth
researchers; stripping EXIF (which can carry GPS coordinates and device IDs) is
mandatory before publication.

Usage:
    python3 scripts/prepare_assets.py            # uses ../Student Voices 2025 Report (1).pdf
    python3 scripts/prepare_assets.py /path.pdf
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PDF = ROOT.parent / "Student Voices 2025 Report (1).pdf"
OUT_DIR = ROOT / "assets" / "photos"

# Map: pdfimages basename (PREFIX-page-seq) -> (semantic name, max long edge px, quality)
# Basenames are stable for a given PDF + pdfimages version (poppler).
MAP = {
    # --- Photovoice photographs (captioned by youth researchers) ---
    "sv-009-027": ("photo-pinboards.jpg", 1000, 82),
    "sv-010-030": ("photo-young-man.jpg", 1000, 82),
    "sv-013-033": ("photo-sunset.jpg", 1100, 82),
    "sv-015-037": ("photo-little-library.jpg", 1000, 82),
    "sv-016-040": ("photo-graffiti.jpg", 1000, 82),
    # --- Atmospheric event candids (no caption in source) ---
    "sv-007-026": ("event-group-table.jpg", 1200, 80),
    "sv-014-036": ("event-peace-signs.jpg", 1100, 82),
    "sv-017-043": ("event-discussion-1.jpg", 1200, 80),
    "sv-019-044": ("event-stage.jpg", 1200, 80),
    "sv-021-045": ("event-discussion-2.jpg", 1200, 80),
    "sv-025-051": ("event-group-photo.jpg", 1280, 80),
    # --- Youth researcher bio portraits ---
    "sv-024-050": ("bio-jayden.jpg", 900, 82),
    "sv-024-046": ("bio-amelia.jpg", 640, 82),
    "sv-024-048": ("bio-samaria.jpg", 640, 82),
    "sv-024-047": ("bio-deonvay.jpg", 640, 82),
    "sv-024-049": ("bio-davon.jpg", 640, 82),
}


def optimize(src: Path, dst: Path, max_edge: int, quality: int) -> str:
    with Image.open(src) as im:
        im = im.convert("RGB")  # drop alpha/palette; all targets are photos
        w, h = im.size
        scale = min(1.0, max_edge / max(w, h))
        if scale < 1.0:
            im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
        # save with NO exif/icc -> strips GPS + device metadata
        im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    kb = dst.stat().st_size / 1024
    return f"{dst.name:28s} {im.size[0]}x{im.size[1]:<5d} {kb:6.0f} KB"


def main() -> int:
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not pdf.exists():
        print(f"ERROR: source PDF not found: {pdf}", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        prefix = Path(td) / "sv"
        subprocess.run(
            ["pdfimages", "-all", "-p", str(pdf), str(prefix)],
            check=True, capture_output=True,
        )
        found = {p.stem: p for p in Path(td).glob("sv-*")}
        missing = [k for k in MAP if k not in found]
        if missing:
            print(f"WARNING: {len(missing)} expected source images not found: {missing}",
                  file=sys.stderr)
        print(f"Optimizing {len(MAP) - len(missing)} photographs -> {OUT_DIR}\n")
        for base, (name, edge, q) in MAP.items():
            if base not in found:
                continue
            print("  " + optimize(found[base], OUT_DIR / name, edge, q))

    total = sum(p.stat().st_size for p in OUT_DIR.glob("*.jpg")) / 1024
    print(f"\nTotal: {len(list(OUT_DIR.glob('*.jpg')))} files, {total:.0f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
