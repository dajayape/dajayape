import random
import re
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLYPHS = "#%@&$*+=/<>01X"
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
WIDE = 846
NARROW = 380
MORPH_START = -5.7

ANIMATIONS = """
@keyframes on{from{opacity:0}to{opacity:1}}@keyframes bl{50%{opacity:0}}
@keyframes gl{0%,94%,100%{transform:none}95%{transform:translateX(9px)}97%{transform:translateX(-6px)}98%{transform:translateX(3px)}}
.o{animation:on .45s ease-out both}.c{animation:bl 1.1s steps(1) infinite}.g{animation:gl 7s steps(1) infinite}
@keyframes px{0%,56%,81%,100%{opacity:1}60%,76%{opacity:0}}@keyframes ga{0%,56%,69%,100%{opacity:0}60%,66%{opacity:1}}@keyframes gb{0%,66%,81%,100%{opacity:0}69%,76%{opacity:1}}
@keyframes qb{0%,56%{opacity:1;transform:none}60%{opacity:0;transform:none}61%,75%{opacity:0;transform:scaleY(0)}77%{opacity:1;transform:scaleY(0);animation-timing-function:cubic-bezier(.2,.8,.2,1)}91%,100%{opacity:1;transform:none}}
.x{animation:px 8s linear infinite}.y,.z{opacity:0}.y{animation:ga 8s linear infinite}.z{animation:gb 8s linear infinite}.q{animation:qb 8s linear infinite;transform-box:fill-box;transform-origin:bottom}
"""
FREEZE = "*{animation-play-state:paused!important}"
REDUCED_MOTION = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


@dataclass(frozen=True)
class Theme:
    name: str
    ink: str
    foreground: str
    muted: str
    line: str
    empty: str
    shades: tuple


def white(alpha):
    return f"rgba(255,255,255,{alpha})"


def black(alpha):
    return f"rgba(0,0,0,{alpha})"


DARK = Theme(
    name="dark",
    ink="#000",
    foreground="#fff",
    muted=white(0.62),
    line=white(0.2),
    empty=white(0.07),
    shades=("#fff", white(0.74), white(0.5), white(0.27), white(0.14)),
)
LIGHT = Theme(
    name="light",
    ink="#fff",
    foreground="#000",
    muted=black(0.64),
    line=black(0.22),
    empty=black(0.07),
    shades=("#000", black(0.76), black(0.58), black(0.28), black(0.14)),
)


def text(x, y, content, classes="", size=None, anchor="", fill=""):
    style = (f"font-size:{size}px;" if size else "") + (f"fill:{fill}" if fill else "")
    style_attribute = f' style="{style}"' if style else ""
    anchor_attribute = f' text-anchor="{anchor}"' if anchor else ""
    return (
        f'<text x="{x}" y="{y}" class="{classes}"{style_attribute}{anchor_attribute}'
        f' xml:space="preserve">{escape(content)}</text>'
    )


def square(x, y, size):
    return f"M{x} {y}h{size}v{size}h-{size}z"


def bitmap(rows, x, y, size):
    return "".join(
        square(x + column * size, y + row * size, size)
        for row, cells in enumerate(rows)
        for column, cell in enumerate(cells)
        if cell == "#"
    )


def icon(name, x, y, size, fill):
    source = (ROOT / "assets" / "icons" / f"{name}.svg").read_text()
    shape = re.search(r' d="([^"]+)"', source).group(1)
    return f'<path transform="translate({x} {y}) scale({size / 24})" fill="{fill}" d="{shape}"/>'


@dataclass
class Canvas:
    theme: Theme
    narrow: bool
    output: Path
    frozen_at: float | None = None
    noise: random.Random = field(default_factory=lambda: random.Random(5))

    @property
    def width(self):
        return NARROW if self.narrow else WIDE

    @property
    def padding(self):
        return 16 if self.narrow else 24

    def pick(self, narrow, wide):
        return narrow if self.narrow else wide

    def delay(self, seconds):
        return f"animation-delay:{seconds - (self.frozen_at or 0):.2f}s"

    def scramble(self, length, glyphs=GLYPHS):
        return "".join(self.noise.choice(glyphs) for _ in range(length))

    def morph(self, offset, solid, first_frame, second_frame, solid_class="x"):
        style = self.delay(MORPH_START + offset)
        return (
            f'<g class="{solid_class}" style="{style}">{solid}</g>'
            f'<g class="y" style="{style}">{first_frame}</g>'
            f'<g class="z" style="{style}">{second_frame}</g>'
        )

    def reveal(self, seconds, content):
        return f'<g class="o" style="{self.delay(seconds)}">{content}</g>'

    def cursor(self, x, y):
        return f'<rect class="c" x="{x}" y="{y}" width="10" height="18" fill="{self.theme.foreground}"/>'

    def command(self, y, content):
        return text(self.padding, y, content, "m")

    def rule(self, left, right, y):
        return f'<path d="M{left} {y}H{right}" stroke="{self.theme.line}" shape-rendering="crispEdges"/>'

    def panel(self, x, y, width, height, title):
        left, top = x + 0.5, y + 0.5
        right, bottom = left + width - 1, top + height - 1
        title_end = left + 32 + len(title) * 9.7
        outline = f"M{left + 16} {top}H{left}V{bottom}H{right}V{top}H{title_end:.0f}"
        return f'<path d="{outline}" fill="none" stroke="{self.theme.line}"/>' + text(
            left + 24, top + 5, title, "b"
        )

    def save(self, name, height, body, label, width=None):
        width = width or self.width
        height = round(height)
        suffix = "-m" if self.narrow else ""
        base = f"text{{font-family:{FONT};fill:{self.theme.foreground};font-size:16px}}"
        tones = f".m{{fill:{self.theme.muted}}}.b{{font-weight:700}}"
        freeze = "" if self.frozen_at is None else FREEZE
        style = base + tones + ANIMATIONS + freeze + REDUCED_MOTION
        title = escape(label)
        folder = self.output / "assets"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{name}{suffix}-{self.theme.name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"'
            f' width="{width}" height="{height}" role="img" aria-label="{title}">'
            f"<title>{title}</title><style>{style}</style>{body}</svg>"
        )
