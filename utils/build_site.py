"""Build the VitePress docs and copy the standalone interactive demo."""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def copy_demo_assets():
    output = ROOT / "site" / "public"
    output.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "models", "src", "manifest.json"):
        source = ROOT / name
        target = output / ("demo.html" if name == "index.html" else name)
        if source.is_dir():
            shutil.copytree(source, target, dirs_exist_ok=True)
        else:
            shutil.copy2(source, target)
    stale_guide = output / "src" / "js" / "guide.js"
    stale_guide.unlink(missing_ok=True)
    print("Copied standalone demo assets to site/public/")


if __name__ == "__main__":
    copy_demo_assets()
