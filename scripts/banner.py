import random
from html import escape
from statistics import median_high

from canvas import DARK, GLYPHS, bitmap, text, white
from content import DIGITS, ROLE_ICONS, ROLES, SIGNATURE_BITS

DIGIT_STYLE = """<style>@keyframes wv{0%,16%,100%{transform:none}5%{transform:translateY(-6px) scale(.5)}10%{transform:translateY(2px) scale(1.04)}}
.w{animation:wv 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"""
RAIN_STYLE = (
    "<style>@keyframes rn{from{transform:translateY(-190px)}to{transform:translateY(290px)}}"
    ".r{animation:rn linear infinite}.r text{font-size:12px}</style>"
)
PIN = "M8 0a8 8 0 0 1 8 8c0 6-8 14-8 14s-8-8-8-14a8 8 0 0 1 8-8zm0 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6z"

ROLE_ICON_SIZE = 22
ROLE_ICON_GAP = 6
ROLE_TEXT_SIZE = 12
ROLE_SPACING = 28

PIXEL = 4
BAND_ROWS = 5
GLITCH_BANDS = (4, 5, 7, 9)
MASK_ROWS = range(15, 50)
MASK_COLUMNS = range(17, 41)
RIM = 5
PIXEL_FILLS = {"1": white(0.2), "2": white(0.42), "3": white(0.7), "4": white(1)}


def draw_digits(canvas, left, top, cell):
    rng = random.Random(11)
    group_count = 12
    column_count = len(SIGNATURE_BITS) * 6 - 1
    groups = [{"solid": "", "first": "", "second": ""} for _ in range(group_count)]
    glyph_rows = [".".join(rows) for rows in zip(*(DIGITS[bit] for bit in SIGNATURE_BITS))]

    for row, cells in enumerate(glyph_rows):
        for column, value in enumerate(cells):
            if value != "#":
                continue
            x, y = left + column * cell, top + row * cell
            group = groups[rng.randrange(group_count)]
            group["solid"] += (
                f'<rect class="w c{column}" x="{x}" y="{y}" width="{cell - 1}" height="{cell - 1}"/>'
            )
            for frame in ("first", "second"):
                group[frame] += (
                    f'<text x="{x + cell * 0.45:.1f}" y="{y + cell * 0.9:.1f}"'
                    f' text-anchor="middle">{escape(rng.choice(GLYPHS))}</text>'
                )

    wave = "".join(f".c{column}{{{canvas.delay(1.2 + column * 0.034)}}}" for column in range(column_count))
    glyph_style = f".y text,.z text{{font-size:{cell * 1.2:.1f}px;font-weight:700}}"
    drawing = "".join(
        canvas.morph(
            index * 0.9 / group_count,
            f'<g fill="{canvas.theme.foreground}">{group["solid"]}</g>',
            group["first"],
            group["second"],
        )
        for index, group in enumerate(groups)
    )
    return f"{DIGIT_STYLE}{glyph_style}{wave}</style>{drawing}"


def draw_rain(canvas):
    rng = random.Random(23)
    drawing = RAIN_STYLE
    for column in range(20):
        length = rng.randrange(6, 14)
        duration = rng.uniform(4.5, 10)
        delay = canvas.delay(-rng.random() * duration)
        drops = "".join(
            f'<text x="{4 + column * 14}" y="{12 + row * 13}"'
            f' opacity="{0.06 + 0.5 * ((row + 1) / length) ** 2:.2f}">{escape(rng.choice("01<>/#$%+=*:"))}</text>'
            for row in range(length)
        )
        drawing += f'<g class="r" style="animation-duration:{duration:.1f}s;{delay}">{drops}</g>'
    return drawing


def find_edges(pixels):
    lit = [[column for column, value in enumerate(row) if value != "0"] for row in pixels]
    return [(columns[0], columns[-1]) if columns else None for columns in lit]


def trace_silhouette(edges):
    outline = ""
    for row, edge in enumerate(edges):
        if not edge:
            continue
        nearby = [other for other in edges[max(0, row - 3) : row + 4] if other]
        start = median_high(first for first, _ in nearby)
        end = median_high(last for _, last in nearby) + 1
        outline += f"M{start * PIXEL} {row * PIXEL}h{(end - start) * PIXEL}v{PIXEL}H{start * PIXEL}z"
    return outline


def flatten_hood(cells, row, edge):
    first, last = edge or (0, 0)

    def flatten(column, value):
        if row in MASK_ROWS and column in MASK_COLUMNS:
            return value
        if column < first + RIM or column > last - RIM:
            return "0"
        return min(value, "1")

    return "".join(flatten(column, value) for column, value in enumerate(cells))


def draw_pixel_rows(rows):
    paths = {}
    for row, cells in rows:
        column = 0
        while column < len(cells):
            value = cells[column]
            end = column
            while end < len(cells) and cells[end] == value:
                end += 1
            if value != "0":
                run = (end - column) * PIXEL
                paths[value] = paths.get(value, "") + (
                    f"M{column * PIXEL} {row * PIXEL}h{run}v{PIXEL}h-{run}z"
                )
            column = end
    return "".join(
        f'<path shape-rendering="crispEdges" fill="{PIXEL_FILLS[value]}" d="{path}"/>'
        for value, path in sorted(paths.items())
    )


def draw_portrait(canvas, pixels, left, top):
    size = len(pixels) * PIXEL
    edges = find_edges(pixels)
    silhouette = trace_silhouette(edges)
    drawing = (
        f'<g transform="translate({left} {top})"><defs>'
        '<linearGradient id="fd" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="{size}" height="{size}">'
        f'<rect width="{size}" height="{size}" fill="url(#fd)"/></mask>'
        f'<clipPath id="out"><path clip-rule="evenodd" d="M0 0H{size}V{size}H0z{silhouette}"/></clipPath></defs>'
        f'<g mask="url(#mk)"><g clip-path="url(#out)">{draw_rain(canvas)}</g>'
    )
    rows = list(enumerate(pixels))
    if canvas.theme is not DARK:
        drawing += f'<path d="{silhouette}" fill="#000" shape-rendering="crispEdges"/>'
        rows = [(row, flatten_hood(cells, row, edges[row])) for row, cells in rows]

    for band in range(len(rows) // BAND_ROWS):
        content = draw_pixel_rows(rows[band * BAND_ROWS : (band + 1) * BAND_ROWS])
        if band in GLITCH_BANDS:
            content = f'<g class="g" style="{canvas.delay(3 + band * 0.03)}">{content}</g>'
        drawing += canvas.reveal(0.1 + band * 0.07, content)
    return drawing + "</g></g>"


def draw_role_icon(canvas, x, y, name, delay):
    def scrambled_icon():
        return "".join(
            text(x + ROLE_ICON_SIZE / 2, y + 9 + row * 10, canvas.scramble(3), "b", 11, "middle")
            for row in range(2)
        )

    shape = bitmap(ROLE_ICONS[name], x, y, 2)
    pixels = f'<path shape-rendering="crispEdges" fill="{canvas.theme.foreground}" d="{shape}"/>'
    return canvas.morph(delay, pixels, scrambled_icon(), scrambled_icon())


def draw_inline_role(canvas, x, y, role, delay):
    name, label = role
    drawing = draw_role_icon(canvas, round(x), y - 15, name, delay)
    return drawing + text(round(x) + ROLE_ICON_SIZE + ROLE_ICON_GAP, y, label, "b", ROLE_TEXT_SIZE)


def draw_stacked_role(canvas, center, y, role, delay):
    name, label = role
    drawing = draw_role_icon(canvas, round(center - ROLE_ICON_SIZE / 2), y - 16, name, delay)
    for row, word in enumerate(label.rsplit(maxsplit=1)):
        drawing += text(round(center), y + 22 + row * 14, word, "b", ROLE_TEXT_SIZE, "middle")
    return drawing


def draw_roles(canvas, left, top):
    first_count = len(ROLES) // 2 + 1
    first_row, second_row = ROLES[:first_count], ROLES[first_count:]
    available = canvas.width - canvas.padding - left
    delays = [index * 0.25 for index in range(len(ROLES))]

    if canvas.narrow:
        cell = available / first_count
        centers = [left + (index + 0.5) * cell for index in range(first_count)]
        gaps = [left + (index + 1) * cell for index in range(first_count - 1)]
        roles = [(center, top, role) for center, role in zip(centers, first_row)]
        roles += [(gap, top + 74, role) for gap, role in zip(gaps, second_row)]
        draw_one = draw_stacked_role
    else:
        def role_width(role):
            return ROLE_ICON_SIZE + ROLE_ICON_GAP + len(role[1]) * ROLE_TEXT_SIZE * 0.6

        def place_row(row, x, y, spacing):
            placed = []
            for role in row:
                placed.append((x, y, role))
                x += role_width(role) + spacing
            return placed

        def place_in_gaps(row, y):
            edges = [x + role_width(role) + spacing / 2 for x, _, role in first_placed]
            return [(edge - role_width(role) / 2, y, role) for edge, role in zip(edges, row)]

        def overlaps(placed):
            return any(
                x + role_width(role) + ROLE_SPACING > next_x
                for (x, _, role), (next_x, _, _) in zip(placed, placed[1:])
            )

        spacing = (available - sum(map(role_width, first_row))) / (first_count - 1)
        first_placed = place_row(first_row, left, top, spacing)
        second_placed = place_in_gaps(second_row, top + 34)
        if overlaps(second_placed):
            second_width = sum(map(role_width, second_row)) + ROLE_SPACING * (len(second_row) - 1)
            start = left + (available - second_width) / 2
            second_placed = place_row(second_row, start, top + 34, ROLE_SPACING)
        roles = first_placed + second_placed
        draw_one = draw_inline_role

    return "".join(
        canvas.reveal(0.6 + delay, draw_one(canvas, x, y, role, delay))
        for (x, y, role), delay in zip(roles, delays)
    )


def draw_location(canvas, x, y):
    pin = f'<path transform="translate({x} {y - 17})" fill="{canvas.theme.muted}" fill-rule="evenodd" d="{PIN}"/>'
    label = text(x + canvas.pick(30, 26), y, "Bandung, Indonesia", "m")
    return canvas.reveal(1.5, pin + label) + canvas.cursor(x + canvas.pick(214, 210), y - 14)


def draw_banner(canvas, data):
    left, top = canvas.pick((16, 322), (336, 42))
    drawing = draw_portrait(canvas, data["portrait"], *canvas.pick((50, 16), (24, 24)))
    drawing += text(left, top, "$ whoami", "m")
    drawing += draw_digits(canvas, left, top + 16, canvas.pick(7, 10))

    roles_top = top + canvas.pick(140, 174)
    drawing += draw_roles(canvas, left, roles_top)

    location_top = roles_top + canvas.pick(146, 79)
    drawing += draw_location(canvas, left, location_top)
    titles = ", ".join(label for _, label in ROLES)
    canvas.save(
        "banner", location_top + canvas.pick(24, 33), drawing, f"Daffa. {titles}. Bandung, Indonesia"
    )
