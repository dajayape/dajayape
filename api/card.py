import json
import re
import sys
import time
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

from canvas import DARK, LIGHT, Canvas
from live import fetch_live_summary
from sections import draw_heatmap, draw_stats

CARDS = {"heatmap": draw_heatmap, "stats": draw_stats}
THEMES = {"dark": DARK, "light": LIGHT}
FILENAME = re.compile(r"(heatmap|stats)(-m)?-(dark|light)\.svg")
CACHE_SECONDS = 60

cached = {"expires": 0, "data": None}


def load_data():
    if time.monotonic() < cached["expires"]:
        return cached["data"]
    try:
        data = fetch_live_summary()
    except (OSError, ValueError, KeyError, AttributeError) as error:
        print(f"Live data unavailable: {error}", file=sys.stderr)
        data = cached["data"] or json.loads((SCRIPTS / "data.json").read_text())
    cached.update(expires=time.monotonic() + CACHE_SECONDS, data=data)
    return data


def render(filename):
    match = FILENAME.fullmatch(filename)
    if not match:
        return None
    card, narrow, theme = match.groups()
    canvas = Canvas(THEMES[theme], bool(narrow))
    CARDS[card](canvas, load_data())
    return canvas.files[filename]


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        filename = parse_qs(urlparse(self.path).query).get("file", [""])[0]
        svg = render(filename)
        self.send_response(200 if svg else 404)
        self.send_header("Content-Type", "image/svg+xml; charset=utf-8" if svg else "text/plain")
        self.send_header("Cache-Control", "no-cache, no-store, max-age=0, must-revalidate")
        self.end_headers()
        self.wfile.write((svg or "Unknown card").encode())
