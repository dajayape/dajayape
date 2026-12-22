import re
from html import escape

from content import ABOUT_TEXT, EMAIL, LIVE_CARDS, LIVE_URL, ROLES, STACK_TEXT, TOP_LANGUAGES
from sections import project_slug

NARROW_SCREENS = ["(max-width: 600px)", "(min-width: 768px) and (max-width: 1011px)"]
DARK_SCREEN = "(prefers-color-scheme: dark)"
PREVIEW_STYLE = (
    "body{margin:0}main{padding:32px max(16px,calc(50% - 423px))}"
    "main img{max-width:100%;vertical-align:top}main div{height:16px}main p{margin:0}"
    "@media(min-width:768px) and (max-width:1011px){main{padding-left:calc(100% - 512px)}}"
    ".dark{background:#0d1117}.dimmed{background:#212830}.light{background:#fff}"
)


def image_url(filename, versions):
    version = versions[filename]
    if LIVE_URL and filename.startswith(LIVE_CARDS):
        return f"{LIVE_URL}/api/card?file={filename}&amp;v={version}"
    return f"assets/{filename}?v={version}"


def picture(versions, name, alt, width="100%"):
    def source(media, suffix):
        return f'<source media="{media}" srcset="{image_url(f"{name}-{suffix}.svg", versions)}">'

    sources = ""
    for screen in NARROW_SCREENS:
        sources += source(f"{screen} and {DARK_SCREEN}", "m-dark") + source(screen, "m-light")
    sources += source(DARK_SCREEN, "dark")
    width_attribute = f' width="{width}"' if width else ""
    url = image_url(f"{name}-light.svg", versions)
    image = f'<img src="{url}"{width_attribute} alt="{escape(alt)}">'
    return f"<picture>{sources}{image}</picture>"


def project_card(versions, project):
    card = picture(versions, project_slug(project), f"{project['name']}: {project['desc']}", None)
    url = project.get("url")
    return f'<a href="{escape(url)}">{card}</a>' if url else card


def render_readme(data, versions):
    titles = ", ".join(label for _, label in ROLES)
    projects = data["projects"]
    panels = [
        ("banner", f"Daffa: {titles}. Bandung, Indonesia"),
        ("about", ABOUT_TEXT),
        ("stack", STACK_TEXT),
        ("heatmap", "Contributions in the last year, by day"),
        ("stats", f"Contributions by month and streak. {TOP_LANGUAGES}"),
        ("projects", "Projects" if projects else "Projects: coming soon"),
    ]
    blocks = [picture(versions, name, alt) for name, alt in panels]
    if projects:
        cards = "".join(project_card(versions, project) for project in projects)
        blocks.append(f"<p>{cards}</p>")
    contact = picture(versions, "contact", f"Email {EMAIL}")
    blocks.append(f'<a href="mailto:{EMAIL}">{contact}</a>')
    blocks.append(picture(versions, "footer", "Connection closed."))
    return "\n\n".join(blocks) + "\n"


def preview_pane(readme, mode, background):
    without_dark_sources = re.sub(
        r'<source media="[^"]*prefers-color-scheme: dark\)" srcset="[^"]*">', "", readme
    )
    themed = without_dark_sources.replace("-light.svg", f"-{mode}.svg")
    return f'<main class="{background}">' + themed.replace("\n\n<", "\n<div></div><") + "</main>"


def render_preview(readme):
    panes = [("dark", "dimmed"), ("dark", "dark"), ("light", "light")]
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width"><title>README preview</title>'
        f"<style>{PREVIEW_STYLE}</style>"
        + "".join(preview_pane(readme, mode, background) for mode, background in panes)
        + "</html>"
    )
