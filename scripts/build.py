import argparse
import json
import shutil
from hashlib import sha256
from pathlib import Path

from banner import draw_banner
from canvas import DARK, LIGHT, ROOT, Canvas
from readme import is_live, render_preview, render_readme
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


def draw_images(data, freeze):
    images = {}
    for narrow in (False, True):
        for theme in (DARK, LIGHT):
            for draw_section in SECTIONS:
                canvas = Canvas(theme, narrow, freeze)
                draw_section(canvas, data)
                images.update(canvas.files)
    return {filename: svg for filename, svg in images.items() if not is_live(filename)}


def save_images(images, assets):
    version = "v-" + sha256("".join(images.values()).encode()).hexdigest()[:8]
    for previous in assets.glob("v-*"):
        shutil.rmtree(previous)
    folder = assets / version
    folder.mkdir(parents=True)
    for filename, svg in images.items():
        (folder / filename).write_text(svg)
    return version


def main():
    arguments = parse_arguments()
    data = load_data()
    images = draw_images(data, arguments.freeze)
    version = save_images(images, arguments.output / "assets")
    readme = render_readme(data, version)
    (arguments.output / "README.md").write_text(readme)
    (arguments.output / "preview.html").write_text(render_preview(readme))


if __name__ == "__main__":
    main()
