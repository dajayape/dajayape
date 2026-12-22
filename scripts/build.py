import argparse
import json
from hashlib import sha256
from pathlib import Path

from banner import draw_banner
from canvas import DARK, LIGHT, ROOT, Canvas
from readme import render_preview, render_readme
from sections import (
    draw_about,
    draw_contact,
    draw_footer,
    draw_heatmap,
    draw_projects,
    draw_stack,
    draw_stats,
)

SECTIONS = [
    draw_banner,
    draw_about,
    draw_stack,
    draw_heatmap,
    draw_stats,
    draw_projects,
    draw_contact,
    draw_footer,
]


def parse_arguments():
    parser = argparse.ArgumentParser(description="Draw the profile SVGs, README.md and preview.html.")
    parser.add_argument("output", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--freeze", type=float, metavar="SECONDS", help="pause every animation at this moment")
    return parser.parse_args()


def load_data():
    data = json.loads((ROOT / "scripts" / "data.json").read_text())
    data["projects"] = json.loads((ROOT / "projects.json").read_text())
    return data


def main():
    arguments = parse_arguments()
    data = load_data()
    assets = arguments.output / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    versions = {}
    for narrow in (False, True):
        for theme in (DARK, LIGHT):
            for draw_section in SECTIONS:
                canvas = Canvas(theme, narrow, arguments.freeze)
                draw_section(canvas, data)
                for filename, svg in canvas.files.items():
                    (assets / filename).write_text(svg)
                    versions[filename] = sha256(svg.encode()).hexdigest()[:8]
    readme = render_readme(data, versions)
    (arguments.output / "README.md").write_text(readme)
    (arguments.output / "preview.html").write_text(render_preview(readme))


if __name__ == "__main__":
    main()
