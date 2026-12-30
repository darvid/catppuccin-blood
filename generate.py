"""Render native themes and preview from the shared Blood palette."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
palette = json.loads((ROOT / "palette.json").read_text())
colors = {**palette["colors"], **palette["accents"]}


def substitute(match):
    name, mode = match.groups()
    color = colors[name]
    if mode == "hex":
        return color[1:]
    if mode in ("red", "green", "blue"):
        return str(bytes.fromhex(color[1:])[("red", "green", "blue").index(mode)] / 255)
    return color


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    templates = ROOT / "templates"
    stale = []
    for source in sorted(templates.rglob("*.tmpl")):
        output = ROOT / source.relative_to(templates).with_suffix("")
        content = re.sub(r"@(\w+)(?::(hex|red|green|blue))?@", substitute,
                         source.read_text(encoding="utf-8"))
        if output.suffix == ".json":
            json.loads(content)
        if args.check:
            if not output.exists() or output.read_bytes() != content.encode():
                stale.append(str(output.relative_to(ROOT)))
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(content.encode())
    if stale:
        raise SystemExit("Regenerate: " + ", ".join(stale))


if __name__ == "__main__":
    main()
