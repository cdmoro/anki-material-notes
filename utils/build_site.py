"""Prepare VitePress docs and copy the interactive demo's shared assets."""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def copy_demo_assets():
    output = ROOT / "site" / "public"
    output.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "src" / "assets" / "favicon.ico", output / "favicon.ico")
    settings_doc = (ROOT / "docs" / "multiple-choice-settings.md").read_text(encoding="utf-8")
    settings_doc = settings_doc.replace("(screenshots/", "(/screenshots/")
    (ROOT / "site" / "multiple-choice-settings.md").write_text(settings_doc, encoding="utf-8")
    shutil.rmtree(output / "screenshots", ignore_errors=True)
    shutil.copytree(ROOT / "docs" / "screenshots", output / "screenshots")
    for name in ("src", "models"):
        shutil.rmtree(output / name, ignore_errors=True)
    (output / "demo.html").unlink(missing_ok=True)
    (output / "manifest.json").unlink(missing_ok=True)

    shutil.copytree(ROOT / "models", output / "models")
    js_output = output / "src" / "js"
    js_output.mkdir(parents=True)
    for name in ("card-setup-sources.js", "main.js", "demo-locales.js"):
        shutil.copy2(ROOT / "src" / "js" / name, js_output / name)
    print("Copied demo assets to site/public/")


if __name__ == "__main__":
    copy_demo_assets()
