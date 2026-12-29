#!/usr/bin/env python3
"""Generate WebP srcset variants. Keeps original JPEG/PNG files."""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MED = ROOT / "assets" / "medicines"
WIDTHS = (480, 800, 1200)
QUALITY = 82
# Published catalogue only — do not generate unused OPIFIN 100 variants.
SLUGS = [
    "hyknerv",
    "vitamee-syrup",
    "ginkofin",
    "aceget-sp",
    "panom-d",
    "olanzon-md-2-5",
    "olanzon-md-5",
    "fitalo-ls-5",
    "gabanice-nt",
    "montizin",
    "fitalo-plus-5",
    "fitalo-plus-10",
    "opifin-50",
    "fimckd3",
    "rospihex-plus-2",
    "rospihex-plus-3",
]


def save_webp(im: Image.Image, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=QUALITY, method=6)


def variants_for_jpeg(src: Path, slug: str) -> None:
    with Image.open(src) as im:
        im = im.convert("RGB")
        orig_w, orig_h = im.size
        for w in WIDTHS:
            if w >= orig_w:
                out = im
            else:
                h = max(1, round(orig_h * (w / orig_w)))
                out = im.resize((w, h), Image.Resampling.LANCZOS)
            dest = MED / f"{slug}-{w}.webp"
            save_webp(out, dest)
            print(f"{dest.name}: {dest.stat().st_size // 1024} KB ({out.size[0]}x{out.size[1]})")


def convert_lab_png() -> None:
    src = ROOT / "assets" / "finom-quality-lab.png"
    dest = ROOT / "assets" / "finom-quality-lab.webp"
    with Image.open(src) as im:
        im = im.convert("RGB")
        # Displayed at max ~500px wide; 1000px covers 2x.
        max_w = 1000
        if im.width > max_w:
            h = max(1, round(im.height * (max_w / im.width)))
            im = im.resize((max_w, h), Image.Resampling.LANCZOS)
        save_webp(im, dest)
        print(f"{dest.name}: {dest.stat().st_size // 1024} KB ({im.size[0]}x{im.size[1]}) from {src.stat().st_size // 1024} KB PNG")


def main() -> None:
    for slug in SLUGS:
        src = MED / f"{slug}.jpg"
        if not src.exists():
            raise SystemExit(f"Missing {src}")
        variants_for_jpeg(src, slug)
    convert_lab_png()


if __name__ == "__main__":
    main()
