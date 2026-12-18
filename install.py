"""Install a portable copy, optionally taking colors from the current dark scheme."""
import json
import os
from pathlib import Path
import re
from shutil import copyfile
import sys

root = Path(__file__).resolve().parent
vault = Path(sys.argv[1]).expanduser()
if not (vault / ".obsidian").is_dir():
    raise SystemExit("Indicá una bóveda con carpeta .obsidian")
target = vault / ".obsidian/themes/Caelestia"
target.mkdir(parents=True, exist_ok=True)
css = (root / "theme.css").read_text()
scheme = Path(os.getenv("XDG_STATE_HOME", Path.home() / ".local/state")) / "caelestia/scheme.json"
if scheme.exists():
    data = json.loads(scheme.read_text())
    if data.get("mode") == "dark":
        colors = data["colours"]
        keys = dict(zip("040304 080609 0b080b 0e090e efe2ed b3a8b2 debbe3 513757 ffc9d5".split(),
                        "background surfaceContainer surfaceContainerHigh surfaceContainerHighest onSurface onSurfaceVariant primary onPrimary tertiary".split()))
        def color(key):
            value = colors[key].lstrip("#")
            if not re.fullmatch("[a-fA-F0-9]{6}", value):
                raise ValueError(key)
            return value
        css = re.sub("#(" + "|".join(keys) + ")", lambda m: "#" + color(keys[m[1]]), css)
        for key, original in [("surfaceContainer","8 6 9"), ("background","4 3 4"), ("onSurface","239 226 237")]:
            rgb = " ".join(map(str, bytes.fromhex(color(key))))
            css = css.replace("rgb(" + original + " /", "rgb(" + rgb + " /")
(target / "theme.css").write_text(css)
copyfile(root / "manifest.json", target / "manifest.json")
print(target)
