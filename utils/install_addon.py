"""Replace the development add-on and restart Anki on macOS."""

import json
import plistlib
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import mkdtemp
from zipfile import ZipFile

from build_css import ROOT


QUIT_ANKI = """
ObjC.import('AppKit');

function run(argv) {
    const running = () => $.NSRunningApplication.runningApplicationsWithBundleIdentifier(argv[0]);
    const apps = running();
    for (let index = 0; index < Number(apps.count); index++) apps.objectAtIndex(index).terminate;
    for (let attempts = 0; Number(running().count) > 0; attempts++) {
        if (attempts === 120) throw Error('Anki is still open. Close any dialogs and retry.');
        $.NSThread.sleepForTimeInterval(0.25);
    }
}
"""


def quit_anki(bundle_id):
    subprocess.run(
        ["/usr/bin/osascript", "-l", "JavaScript", "-", bundle_id],
        input=QUIT_ANKI, text=True, check=True, timeout=40,
    )


def install_addon(archive, addons, quit_app, launch_app):
    with ZipFile(archive) as package:
        manifest = json.loads(package.read("manifest.json"))
        package_id = manifest["package"]
        if not re.fullmatch(r"[a-zA-Z0-9_]+", package_id):
            raise ValueError(f"Invalid add-on package name: {package_id!r}")
        addons.mkdir(parents=True, exist_ok=True)
        staging = Path(mkdtemp(prefix=f".{package_id}-", dir=addons))
        installed = addons / package_id
        new = staging / "new"
        backup = staging / "previous"
        replaced = False
        try:
            package.extractall(new)
            quit_app()
            try:
                metadata_path = installed / "meta.json"
                metadata = json.loads(metadata_path.read_text()) if metadata_path.is_file() else {}
                for key in ("name", "homepage", "min_point_version"):
                    if key in manifest:
                        metadata[key] = manifest[key]
                (new / "meta.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
                if (installed / "user_files").is_dir():
                    shutil.copytree(installed / "user_files", new / "user_files", symlinks=True, dirs_exist_ok=True)

                if installed.exists():
                    installed.rename(backup)
                try:
                    new.rename(installed)
                    replaced = True
                except OSError:
                    if backup.exists():
                        backup.rename(installed)
                    raise
            finally:
                launch_app()
        finally:
            if backup.exists() and not replaced:
                print(f"Previous installation saved at {backup}", file=sys.stderr)
            else:
                shutil.rmtree(staging)
    return installed


def main():
    if sys.platform != "darwin":
        raise SystemExit("make install-addon is available on macOS.")

    app = Path("/Applications/Anki.app")
    with (app / "Contents" / "Info.plist").open("rb") as plist:
        bundle_id = plistlib.load(plist)["CFBundleIdentifier"]
    addons = Path.home() / "Library" / "Application Support" / "Anki2" / "addons21"
    installed = install_addon(
        ROOT / "dist" / "material-notes.ankiaddon",
        addons,
        lambda: quit_anki(bundle_id),
        lambda: subprocess.run(["/usr/bin/open", "-a", str(app)], check=True),
    )
    print(f"Installed {installed.name} and reopened Anki.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Could not install the add-on: {error}") from error
