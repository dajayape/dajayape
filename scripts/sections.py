import math
import re
import textwrap
from html import escape
from itertools import groupby

from canvas import icon, square, text
from content import (
    ABOUT,
    ABOUT_TEXT,
    EMAIL,
    LANGUAGE_TILES,
    STACK,
    STACK_TEXT,
    TOP_LANGUAGES,
)

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
HEAT_GLYPHS = [".", "+=:", "*x+", "%&$", "#@X"]
TALLEST_BAR = 18
WAVE_RAMP = " .:-=+*#%@"
WAVE_FRAMES = 48
WAVE_FPS = 15
WAVE_ROWS = 10


def scrambled_icon(canvas, center, top):
    return "".join(
        text(center, top + 11 + row * 12, canvas.scramble(5), "b", 13, "middle") for row in range(3)
    )


def draw_about(canvas, data):
    size = canvas.pick(15, 17)
    line_height = canvas.pick(24, 28)
    drawing = canvas.command(54, "$ cat about.md")
    y = 90
    for paragraph in ABOUT:
        lines = canvas.pick(textwrap.wrap(" ".join(paragraph), 38), paragraph)
        for line in lines:
            drawing += text(canvas.padding, y, line, size=size)
            y += line_height
        y += 14
    last_baseline = y - line_height - 14
    cursor_x = canvas.padding + len(lines[-1]) * size * 0.6 + 8
    drawing += canvas.cursor(f"{cursor_x:.0f}", last_baseline - 15)
    panel = canvas.panel(1, 16, canvas.width - 2, last_baseline + 12, "~/about")
    canvas.save("about", last_baseline + 36, panel + drawing, f"About: {ABOUT_TEXT}")


def draw_tool(canvas, center, top, name, label, delay):
    size = canvas.pick(12, 13)

    def scrambled_tool():
        name_noise = canvas.scramble(len(label))
        return scrambled_icon(canvas, center, top) + text(center, top + 62, name_noise, "m", size, "middle")

    solid = icon(name, round(center - 19, 1), top, 38, canvas.theme.foreground)
    solid += text(center, top + 62, label, "m", size, "middle")
    return canvas.morph(delay, solid, scrambled_tool(), scrambled_tool())


def draw_tool_group(canvas, title, tools, left, top, width, delay):
    title_end = left + len(title) * 8.4 + 12
    drawing = text(left, top, title, "b", 14)
    drawing += canvas.rule(f"{title_end:.0f}", left + width, top - 4.5)
    for index, (name, label) in enumerate(tools):
        center = round(left + (index + 0.5) * width / len(tools), 1)
        drawing += draw_tool(canvas, center, top + 20, name, label, delay + index * 0.2)
    return drawing


def draw_stack(canvas, data):
    columns = canvas.pick(1, 2)
    gutter = 38
    group_height = 122
    width = (canvas.width - 2 * canvas.padding - gutter * (columns - 1)) / columns
    drawing = canvas.command(54, "$ ls ~/stack")
    for index, (title, tools) in enumerate(STACK.items()):
        row, column = divmod(index, columns)
        left = canvas.padding + column * (width + gutter)
        top = 92 + row * group_height
        drawing += draw_tool_group(canvas, title, tools, left, top, width, row * 0.5 + column * 0.8)
    bottom = 92 + math.ceil(len(STACK) / columns) * group_height
    panel = canvas.panel(1, 16, canvas.width - 2, bottom - 32, "~/stack")
    canvas.save("stack", bottom - 8, panel + drawing, STACK_TEXT)


def activity_thresholds(weeks):
    active = sorted(count for week in weeks for _, count in week if count)
    if not active:
        return [1, 2, 3]
    return [active[len(active) * quarter // 4] for quarter in (1, 2, 3)]


def month_positions(weeks, weeks_per_strip):
    longest = {}
    indexes = range(len(weeks))
    for (strip, month), run in groupby(
        indexes, key=lambda index: (index // weeks_per_strip, int(weeks[index][0][0][5:7]))
    ):
        run = list(run)
        length, _ = longest.get(month, (0, None))
        if len(run) >= length:
            longest[month] = (len(run), (strip, run[0] % weeks_per_strip))
    return {month: position for month, (_, position) in longest.items()}


def draw_heatmap(canvas, data):
    weeks = data["weeks"]
    weeks_per_strip = canvas.pick(27, 99)
    height = canvas.pick(328, 200)
    pitch = canvas.pick(13, 15)
    cell = canvas.pick(11, 12)
    left = canvas.pick(16, 26)
    shades = canvas.theme.shades
    fills = [canvas.theme.empty, shades[3], shades[2], shades[1], shades[0]]
    thresholds = activity_thresholds(weeks)

    drawing = canvas.panel(1, 16, canvas.width - 2, height, "~/contributions")
    drawing += canvas.command(54, "$ ./contributions --by day")
    if not canvas.narrow:
        drawing += text(canvas.width - 24, 54, f"synced {data['as_of']}", "m", 14, "end")

    def activity_level(count):
        return 1 + sum(count >= threshold for threshold in thresholds) if count else 0

    def heat_glyph(x, y, level):
        glyph = canvas.noise.choice(HEAT_GLYPHS[level])
        classes = "b" if level else "m"
        return text(round(x + cell / 2, 1), round(y + cell * 0.9, 1), glyph, classes, cell + 2, "middle")

    label_size = canvas.pick(12, 13)
    grid_right = left + (min(len(weeks), weeks_per_strip) - 1) * pitch + cell
    for month, (strip, column) in month_positions(weeks, weeks_per_strip).items():
        x = min(left + column * pitch, round(grid_right - 3 * label_size * 0.6, 1))
        drawing += text(x, 82 + strip * 128, MONTHS[month - 1], "m", label_size)

    for index, week in enumerate(weeks):
        strip, column = divmod(index, weeks_per_strip)
        strip_top = strip * 128
        x = left + column * pitch
        for half in (0, 1):
            squares = {}
            first_frame = second_frame = ""
            for row, (_, count) in enumerate(week):
                if (row * 3 + index) % 2 != half:
                    continue
                y = 92 + strip_top + row * pitch
                level = activity_level(count)
                squares[level] = squares.get(level, "") + square(x, y, cell)
                first_frame += heat_glyph(x, y, level)
                second_frame += heat_glyph(x, y, level)
            if squares:
                solid = "".join(
                    f'<path shape-rendering="crispEdges" fill="{fills[level]}" d="{path}"/>'
                    for level, path in sorted(squares.items())
                )
                drawing += canvas.morph(index * 0.085 + half * 0.25, solid, first_frame, second_frame)
    canvas.save(
        "heatmap", height + 24, drawing, f"{data['total']} contributions in the last year, shown by day"
    )


def draw_months(canvas, months):
    left, gap, bar_width = canvas.pick((17, 29.2, 21), (42, 65, 48))
    size = canvas.pick(11, 13)
    unit = max(1, math.ceil(max(count for _, count in months) / TALLEST_BAR))
    drawing = canvas.panel(1, 16, canvas.width - 2, 308, "~/contributions")
    drawing += canvas.command(54, "$ ./contributions --by month")
    drawing += '<g transform="translate(0 36)">'
    drawing += canvas.rule(canvas.padding, canvas.width - canvas.padding, 250)

    def scrambled_bar(center, blocks):
        return "".join(
            text(center, 246 - block * 10, canvas.scramble(canvas.pick(3, 6)), "b", size, "middle")
            for block in range(blocks)
        )

    for index, (month, count) in enumerate(months):
        x = round(left + index * gap, 1)
        center = x + bar_width / 2
        blocks = math.ceil(count / unit)
        if blocks:
            path = "".join(
                f"M{x} {236 - block * 10}h{bar_width}v8h-{bar_width}z" for block in range(blocks)
            )
            solid = f'<path fill="{canvas.theme.foreground}" d="{path}"/>'
            drawing += canvas.morph(
                index * 0.16, solid, scrambled_bar(center, blocks), scrambled_bar(center, blocks), "q"
            )
        drawing += text(center, 240 - blocks * 10, str(count), "m", size, "middle")
        drawing += text(center, 272, month, "", canvas.pick(12, 14), "middle")
    return drawing + "</g>"


def draw_language_tile(canvas, tile, top):
    x, width = tile["x"], tile["width"]
    if canvas.narrow:
        x, width = round(16 + (x - 20) * 0.695), round(width * 0.695)
    y, height = top + tile["y"], tile["height"]
    label, usage, shade = f"{tile['label']} {tile['share']}", tile["usage"], tile["shade"]
    label_size = canvas.pick(11, 16)
    usage_size = canvas.pick(10, 14)

    def caption(fill):
        return text(x + 12, y + 26, label, "b", label_size, fill=fill) + text(
            x + 12, y + height - 14, usage, "", usage_size, fill=fill
        )

    def scrambled_tile():
        columns = int((width - 8) // 8.4)
        rows = ""
        for row in range((height - 6) // 14):
            baseline = y + 15 + row * 14
            skipped = 0
            if y + 10 < baseline < y + 44:
                skipped = int((len(label) * label_size * 0.6 + 22) // 8.4)
            if y + height - 16 - usage_size < baseline < y + height + 4:
                skipped = max(skipped, int((len(usage) * usage_size * 0.6 + 22) // 8.4))
            texture = canvas.scramble(max(0, columns - skipped), tile["texture"])
            rows += text(round(x + 4 + skipped * 8.4, 1), baseline, texture, "m", 14)
        return rows + caption(canvas.theme.foreground)

    solid = f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{canvas.theme.shades[shade]}"/>'
    solid += caption(canvas.theme.ink if shade < 3 else canvas.theme.foreground)
    return solid, scrambled_tile(), scrambled_tile()


def draw_languages(canvas, top):
    drawing = canvas.panel(1, top, canvas.pick(canvas.width - 2, 540), 288, "~/languages")
    drawing += canvas.command(top + 38, "$ ./languages --by project")
    for index, tile in enumerate(LANGUAGE_TILES):
        drawing += canvas.morph(index * 0.3, *draw_language_tile(canvas, tile, top + 34))
    return drawing


def draw_streak(canvas, data, left, top):
    panel_left, panel_width = canvas.pick((1, canvas.width - 2), (left - 23, canvas.width - 558))
    drawing = canvas.panel(panel_left, top, panel_width, 288, "~/streak")
    drawing += text(left, top + 38, "$ ./streak", "m")
    figures = [
        (f"{data['total']:,}", "contributions"),
        (str(data["current"]), "current streak (days)"),
        (str(data["longest"]), "longest streak (days)"),
    ]
    for index, (value, label) in enumerate(figures):
        y = top + 88 + index * 76
        drawing += canvas.morph(
            0.6 + index * 0.5,
            text(left, y, value, "b", 34),
            text(left, y, canvas.scramble(11), "b", 34),
            text(left, y, canvas.scramble(11), "b", 34),
        )
        drawing += text(left, y + 22, label, "m", 14)
        if index:
            drawing += canvas.rule(left, canvas.width - canvas.padding, y - 40)
    return drawing


def draw_stats(canvas, data):
    languages_top = 348
    streak_left, streak_top = canvas.pick((16, languages_top + 312), (580, languages_top))
    drawing = draw_months(canvas, data["months"])
    drawing += draw_languages(canvas, languages_top)
    drawing += draw_streak(canvas, data, streak_left, streak_top)
    canvas.save(
        "stats",
        streak_top + 296,
        drawing,
        f"{data['total']} contributions in the last year, current streak (days): {data['current']},"
        f" longest streak (days): {data['longest']}. {TOP_LANGUAGES}",
    )


def project_slug(project):
    return "project-" + re.sub(r"[^a-z0-9]+", "-", project["name"].lower()).strip("-")


def draw_empty_projects(canvas):
    lines = canvas.pick(
        ["Selecting projects to open source.", "Coming soon."],
        ["Selecting projects to open source. Coming soon."],
    )
    size = canvas.pick(15, 17)
    last_baseline = 92 + 24 * (len(lines) - 1)
    drawing = canvas.panel(1, 16, canvas.width - 2, last_baseline + 20, "~/projects")
    drawing += canvas.command(56, "$ ls ~/projects")
    for index, line in enumerate(lines):
        drawing += text(canvas.padding, 92 + index * 24, line, size=size)
    cursor_x = canvas.padding + len(lines[-1]) * size * 0.6 + 8
    drawing += canvas.cursor(f"{cursor_x:.0f}", last_baseline - 15)
    canvas.save("projects", last_baseline + 44, drawing, "Projects: coming soon")


def draw_project_heading(canvas, count):
    label = f"{count} project" + "s" * (count > 1)
    label_start = canvas.width - 32 - len(label) * 8.5
    line = f"M0 24.5H16M129 24.5H{label_start:.0f}M{canvas.width - 16} 24.5H{canvas.width}"
    drawing = f'<path d="{line}" stroke="{canvas.theme.line}"/>'
    drawing += text(24, 29, "~/projects", "b")
    drawing += text(canvas.width - 24, 29, label, "m", 14, "end")
    canvas.save("projects", 44, drawing, "Projects")


def draw_project_card(canvas, project, index):
    x = canvas.pick(1, 1 + index % 2 * 7)
    width = canvas.pick(378, 411)
    description = textwrap.wrap(project["desc"], canvas.pick(36, 40), max_lines=2, placeholder="...")
    drawing = canvas.panel(x, 14, width, 136, project["name"])
    for row, line in enumerate(description):
        drawing += text(x + 20, 56 + row * 25, line, size=15)
    drawing += text(x + 20, 126, " / ".join(project.get("stack", [])), "m", 14)
    if project.get("url"):
        drawing += text(x + width - 20, 126, "->", "b", 16, "end")
    label = f"{project['name']}: {project['desc']}"
    canvas.save(project_slug(project), 158, drawing, label, canvas.pick(380, 420))


def draw_projects(canvas, data):
    projects = data["projects"]
    if not projects:
        draw_empty_projects(canvas)
        return
    draw_project_heading(canvas, len(projects))
    for index, project in enumerate(projects):
        draw_project_card(canvas, project, index)


def draw_contact(canvas, data):
    icon_top = 76
    icon_size = 38
    size = canvas.pick(17, 20)
    baseline = 101
    email_left = canvas.padding + icon_size + 18
    center = canvas.padding + icon_size / 2
    drawing = canvas.panel(1, 16, canvas.width - 2, 120, "~/contact")
    drawing += canvas.command(54, "$ ./contact --email")
    drawing += canvas.morph(
        0.4,
        icon("gmail", canvas.padding, icon_top, icon_size, canvas.theme.foreground),
        scrambled_icon(canvas, center, icon_top),
        scrambled_icon(canvas, center, icon_top),
    )
    drawing += text(email_left, baseline, EMAIL, "b", size)
    cursor_x = email_left + len(EMAIL) * size * 0.6 + 8
    drawing += canvas.cursor(f"{cursor_x:.0f}", baseline - 15)
    if not canvas.narrow:
        drawing += text(canvas.width - canvas.padding, baseline, "Say hello ->", "m", 16, "end")
    canvas.save("contact", 144, drawing, f"Email {EMAIL}")


def wave_row(row, columns, wavelength, phase):
    glyphs = ""
    for column in range(columns):
        angle = column / wavelength * math.tau
        surface = (
            2.9
            + 1.5 * math.sin(2 * angle - phase)
            + 0.9 * math.sin(5 * angle + phase)
            + 0.6 * math.sin(9 * angle - 2 * phase)
        )
        depth = (row - surface) / (WAVE_ROWS - surface)
        ripple = 0.13 * math.sin(7 * angle + row * 1.3 - 2 * phase)
        density = 0.12 + depth * 0.8 + ripple if depth >= 0 else 0
        glyphs += WAVE_RAMP[max(0, min(9, int(density * 10)))]
    return glyphs


def draw_footer(canvas, data):
    duration = WAVE_FRAMES / WAVE_FPS
    drawing = (
        f"<style>@keyframes fr{{0%{{opacity:1}}{100 / WAVE_FRAMES:.3f}%,100%{{opacity:0}}}}"
        f".f{{opacity:0;animation:fr {duration}s steps(1) infinite}}"
        ".f text{font-size:14px;font-weight:700;white-space:pre}"
        "@media(prefers-reduced-motion:reduce){.f0{opacity:1}}</style>"
    )
    drawing += canvas.command(30, "$ logout") + canvas.cursor(canvas.padding + 88, 16)
    for frame in range(WAVE_FRAMES):
        phase = math.tau * frame / WAVE_FRAMES
        rows = "".join(
            f'<text x="0" y="{58 + row * 12}" textLength="{canvas.width}" xml:space="preserve">'
            f"{escape(wave_row(row, canvas.pick(45, 100), 100, phase))}</text>"
            for row in range(WAVE_ROWS)
        )
        delay = canvas.delay(frame / WAVE_FPS - duration)
        drawing += f'<g class="f f{frame}" style="{delay}">{rows}</g>'
    drawing += text(canvas.padding, 200, "Connection closed.", "b", 18)
    canvas.save("footer", 214, drawing, "Connection closed.")
