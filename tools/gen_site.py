#!/usr/bin/env python3
"""Copy the website fragment's images from the plugin's own UI previews.

Pickup Weaver's interface is a NanoVG editor rather than a cairo pedal face,
so there is no `render_modgui --preview` to call. The reference renders in
`plugin/gui-preview/` and `plugin/modgui/screenshot.png` are already the
pictures the README uses; this script copies them into `site/images/` and
stamps a digest of their sources, so `make site-check` notices when the UI is
regenerated and the fragment is stale.

Usage:
    python3 tools/gen_site.py           # regenerate site/images from the previews
    python3 tools/gen_site.py --check   # verify site/ matches its sources
"""

import hashlib
import shutil
import sys
from pathlib import Path

CONFIG = {
    "hero.png": "plugin/gui-preview/gui-default.png",
    "gui-custom-model.png": "plugin/gui-preview/gui-custom-model.png",
    "modgui-pedal.png": "plugin/modgui/screenshot.png",
    "generator": "tools/gen_site.py",
}

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
IMAGES = SITE / "images"
STAMP = SITE / ".render-stamp"


def input_digest() -> str:
    digest = hashlib.sha256()
    for target, source in sorted(CONFIG.items()):
        digest.update(target.encode())
        digest.update((ROOT / source).read_bytes())
    return digest.hexdigest()[:16]


def check() -> int:
    problems = []
    committed = STAMP.read_text().strip() if STAMP.exists() else None
    if committed != input_digest():
        problems.append(f"site/.render-stamp is {committed or 'missing'}, sources are now {input_digest()}")
    for target in CONFIG:
        if target != "generator" and not (IMAGES / target).exists():
            problems.append(f"site/images/{target} is missing")

    if problems:
        print("site/ is out of date — run `make site` and commit:")
        for problem in problems:
            print(f"  {problem}")
        return 1

    print(f"site/ is up to date ({input_digest()})")
    return 0


def main() -> int:
    if "--check" in sys.argv[1:]:
        return check()

    IMAGES.mkdir(parents=True, exist_ok=True)
    for target, source in CONFIG.items():
        if target == "generator":
            continue
        shutil.copyfile(ROOT / source, IMAGES / target)

    STAMP.write_text(f"{input_digest()}\n")
    print(f"copied {len(CONFIG) - 1} images from plugin/gui-preview and plugin/modgui")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
