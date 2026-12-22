#!/usr/bin/env bash
# Refresh the stats, rebuild the images and push them to the profile.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
git pull -q --ff-only
GITHUB_TOKEN="$(gh auth token)" python3 scripts/fetch.py
python3 scripts/build.py
git add README.md assets projects.json scripts/data.json
if git diff --cached --quiet; then echo "Already up to date."; exit 0; fi
git commit -q -m "chore(stats): refresh contribution data"
git push -q
echo "Done: https://github.com/dajayape"
