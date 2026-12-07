#!/usr/bin/env python3
"""
Rend les schémas HTML de scripts/diagrams/ en PNG dans images/.

Chaque fichier HTML déclare sa taille via <meta name="size" content="LARGEURxHAUTEUR" />.
Usage : python3 scripts/render_diagrams.py [motif]   (ex. mini-cas-1)
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIAGRAMS_DIR = ROOT / "scripts" / "diagrams"
IMAGES_DIR = ROOT / "images"

sys.path.insert(0, str(ROOT / "scripts"))
from convert_to_pdf import find_chrome  # noqa: E402


def render(html_path: Path, chrome: Path) -> Path:
    text = html_path.read_text(encoding="utf-8")
    match = re.search(r'<meta name="size" content="(\d+)x(\d+)"', text)
    width, height = (match.group(1), match.group(2)) if match else ("1400", "800")
    out = IMAGES_DIR / f"{html_path.stem}.png"
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(
            [
                str(chrome),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--user-data-dir={profile}",
                "--force-device-scale-factor=2",
                f"--window-size={width},{height}",
                "--virtual-time-budget=2000",
                f"--screenshot={out}",
                html_path.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    return out


def main() -> None:
    pattern = sys.argv[1] if len(sys.argv) > 1 else ""
    chrome = find_chrome()
    IMAGES_DIR.mkdir(exist_ok=True)
    for html_path in sorted(DIAGRAMS_DIR.glob("*.html")):
        if pattern and pattern not in html_path.stem:
            continue
        out = render(html_path, chrome)
        print(f"  ✓ {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
