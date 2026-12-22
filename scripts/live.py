import re
import urllib.request
from datetime import date

from fetch import USER, summarize

DAY_CELL = re.compile(r"<td[^>]*\bdata-date=[^>]*>")
TOOLTIP = re.compile(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>\s*([\d,]+|No) contribution')
SUNDAY = 6


def attribute(tag, name):
    return re.search(rf'\b{name}="([^"]*)"', tag).group(1)


def parse_weeks(page):
    counts = {
        cell: 0 if amount == "No" else int(amount.replace(",", ""))
        for cell, amount in TOOLTIP.findall(page)
    }
    days = sorted(
        (attribute(tag, "data-date"), counts[attribute(tag, "id")]) for tag in DAY_CELL.findall(page)
    )
    if not days:
        raise ValueError("No contribution days found")
    weeks = []
    for day, count in days:
        if not weeks or date.fromisoformat(day).weekday() == SUNDAY:
            weeks.append([])
        weeks[-1].append([day, count])
    return weeks


def fetch_live_summary():
    request = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "profile-readme"}
    )
    with urllib.request.urlopen(request, timeout=8) as response:
        return summarize(parse_weeks(response.read().decode()))
