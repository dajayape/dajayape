import json
import os
import sys
import urllib.request
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data.json"
USER = os.environ.get("GITHUB_REPOSITORY_OWNER") or "dajayape"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
SUSPICIOUS_DROP = 0.2
QUERY = """
query($user: String!) {
  user(login: $user) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def current_streak(counts):
    finished_days = counts[:-1] if counts[-1] == 0 else counts
    streak = 0
    for count in reversed(finished_days):
        if not count:
            break
        streak += 1
    return streak


def longest_streak(counts):
    longest = streak = 0
    for count in counts:
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    return longest


def monthly_totals(days):
    totals = {}
    for date, count in days:
        totals[date[:7]] = totals.get(date[:7], 0) + count
    return [[MONTHS[int(month[5:]) - 1], total] for month, total in sorted(totals.items())[-12:]]


def summarize(weeks):
    days = [day for week in weeks for day in week]
    counts = [count for _, count in days]
    return {
        "months": monthly_totals(days),
        "total": sum(counts),
        "current": current_streak(counts),
        "longest": longest_streak(counts),
        "as_of": days[-1][0],
        "weeks": weeks,
    }


def fetch_weeks():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"user": USER}}).encode(),
        headers={
            "Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "User-Agent": "profile-readme",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        sys.exit(f"GitHub API error: {result['errors']}")
    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [
        [[day["date"], day["contributionCount"]] for day in week["contributionDays"]]
        for week in calendar["weeks"]
    ]


def main():
    saved = json.loads(DATA_FILE.read_text())
    latest = summarize(fetch_weeks())
    if latest["total"] < saved["total"] * SUSPICIOUS_DROP and "--force" not in sys.argv:
        sys.exit(
            f"Refusing to update: total fell from {saved['total']} to {latest['total']}. "
            'Turn on "Include private contributions on my profile" on GitHub, or run with --force.'
        )
    DATA_FILE.write_text(json.dumps({**saved, **latest}, separators=(",", ":")))
    print(
        f"{latest['as_of']}: {latest['total']} contributions, "
        f"streak {latest['current']}, longest {latest['longest']}"
    )


if __name__ == "__main__":
    main()
