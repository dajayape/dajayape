import re
from html import escape

from content import ABOUT_TEXT, EMAIL, ROLES, STACK_TEXT, TOP_LANGUAGES
from sections import project_slug

NARROW_SCREENS = ["(max-width: 600px)", "(min-width: 768px) and (max-width: 1011px)"]
DARK_SCREEN = "(prefers-color-scheme: dark)"
PREVIEW_STYLE = (
    "body{margin:0}main{padding:32px max(16px,calc(50% - 423px))}"
    "main img{max-width:100%;vertical-align:top}main div{height:16px}main p{margin:0}"
    "@media(min-width:768px) and (max-width:1011px){main{padding-left:calc(100% - 512px)}}"
    ".dark{background:#0d1117}.dimmed{background:#212830}.light{background:#fff}"
)


def picture(name, alt, width="100%", has_narrow=True):
    sources = ""
    if has_narrow:
        for screen in NARROW_SCREENS:
            sources += f'<source media="{screen} and {DARK_SCREEN}" srcset="assets/{name}-m-dark.svg">'
            sources += f'<source media="{screen}" srcset="assets/{name}-m-light.svg">'
    sources += f'<source media="{DARK_SCREEN}" srcset="assets/{name}-dark.svg">'
    width_attribute = f' width="{width}"' if width else ""
    image = f'<img src="assets/{name}-light.svg"{width_attribute} alt="{escape(alt)}">'
    return f"<picture>{sources}{image}</picture>"


def project_card(project):
    card = picture(project_slug(project), f"{project['name']}: {project['desc']}", None)
    url = project.get("url")
    return f'<a href="{escape(url)}">{card}</a>' if url else card


def render_readme(data):
    titles = ", ".join(label for _, label in ROLES)
    projects = data["projects"]
    blocks = [
        picture("banner", f"Daffa: {titles}. Bandung, Indonesia"),
        picture("about", ABOUT_TEXT),
        picture("stack", STACK_TEXT),
        picture("heatmap", f"{data['total']} contributions in the last year, by day"),
        picture("stats", f"{data['total']} contributions in the last year. {TOP_LANGUAGES}"),
        picture("projects", "Projects" if projects else "Projects: coming soon"),
    ]
    if projects:
        blocks.append("<p>" + "".join(project_card(project) for project in projects) + "</p>")
    email = picture("email", f"Email {EMAIL}", "280", has_narrow=False)
    blocks.append(f'<p align="center"><a href="mailto:{EMAIL}">{email}</a></p>')
    blocks.append(picture("footer", "Connection closed."))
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
