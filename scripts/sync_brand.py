#!/usr/bin/env python3
"""Copy the NUVUS brand files into the theme.

The theme vendors the generated tokens, the fonts and the logo files from the
brand repository (github.com/NUVUS-GmbH/brand). Run this after the brand changes:

    python scripts/sync_brand.py            # brand checkout next to this repo
    python scripts/sync_brand.py /path/to/brand
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "src" / "nuvus_sphinx_theme" / "theme" / "nuvus" / "static"

FILES = {
    "dist/tokens.css": "tokens.css",
    "assets/fonts/Geist-Latin.woff2": "fonts/Geist-Latin.woff2",
    "assets/fonts/GeistMono-Latin.woff2": "fonts/GeistMono-Latin.woff2",
    "assets/fonts/OFL.txt": "fonts/OFL.txt",
    "assets/logo-nuvus.png": "images/logo-nuvus.png",
    "assets/logo-nuvus-square.png": "images/logo-nuvus-square.png",
    "assets/favicon.png": "images/favicon.png",
    "assets/apple-touch-icon.png": "images/apple-touch-icon.png",
}


def main() -> int:
    brand = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "brand"
    if not (brand / "tokens.json").is_file():
        print(f"Not a brand checkout: {brand}", file=sys.stderr)
        return 1
    for src, dest in FILES.items():
        target = STATIC / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(brand / src, target)
        print(f"{src} -> {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
