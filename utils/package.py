import json
from zipfile import ZIP_DEFLATED, ZipFile

from build_css import ROOT

def package_addon():
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    archive = output_dir / "material-notes.ankiaddon"
    presets_path = ROOT / "models" / "presets.json"
    presets = json.loads(presets_path.read_text(encoding="utf-8"))
    templates = dict.fromkeys(
        f"models/{preset[side]}"
        for preset in presets.values()
        for side in ("front", "back")
    )
    paths = (
        "__init__.py",
        "manifest.json",
        "models/presets.json",
        "models/styles.css",
        *templates,
    )

    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as output:
        for name in paths:
            output.write(ROOT / name, name)

    print(archive.relative_to(ROOT))


if __name__ == "__main__":
    package_addon()
