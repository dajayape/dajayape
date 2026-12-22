#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
git pull -q --ff-only
GITHUB_TOKEN="$(gh auth token)" python3 scripts/fetch.py
python3 scripts/build.py
git add README.md assets projects.json scripts api
if git diff --cached --quiet; then echo "Already up to date."; exit 0; fi
git commit -q -m "chore: update profile"
git push -q
npx --yes vercel deploy --prod --yes > /dev/null
echo "Done: https://github.com/dajayape"
