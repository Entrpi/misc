#!/usr/bin/env python3
"""Refresh the star race data and rewrite the data island in index.html.

Fetches each repo's star history from GitHub's REST endpoint
GET /repos/{owner}/{repo}/stargazers/history (weekly totals with a daily
breakdown) through an authenticated `gh` CLI, saves the raw weeks to
data/<owner>__<repo>.json, and embeds daily star counts, from each repo's
first star through yesterday (UTC), in index.html.

Usage:
  ./update_data.py            # fetch fresh data, then rebuild index.html
  ./update_data.py --offline  # rebuild index.html from data/*.json only
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
PAGE = HERE / "index.html"

# Top 10 of star-history.com's global rank on Nov 2, 2026.
REPOS = [
    "codecrafters-io/build-your-own-x",
    "sindresorhus/awesome",
    "public-apis/public-apis",
    "freeCodeCamp/freeCodeCamp",
    "morluto/rea",
    "EbookFoundation/free-programming-books",
    "openclaw/openclaw",
    "donnemartin/system-design-primer",
    "nilbuild/developer-roadmap",
    "jwasham/coding-interview-university",
]

ISLAND = re.compile(r'(<script id="star-data" type="application/json">)(.*?)(</script>)', re.S)


def gh(*args):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True).stdout


def raw_path(repo):
    return DATA / (repo.replace("/", "__") + ".json")


def fetch(repo, today):
    pages = json.loads(gh("--paginate", "--slurp", f"repos/{repo}/stargazers/history"))
    weeks = sorted((w for page in pages for w in page), key=lambda w: w["week"])
    count = int(gh(f"repos/{repo}", "--jq", ".stargazers_count"))
    body = ",\n".join(json.dumps(w, separators=(",", ":")) for w in weeks)
    raw_path(repo).write_text(
        f'{{"repo":{json.dumps(repo)},"fetched":"{today}","stargazers_count":{count},"weeks":[\n{body}\n]}}\n'
    )


def daily_counts(weeks, last_day):
    """New stars per day, from the first day with a star through last_day."""
    daily = {}
    for w in weeks:
        start = dt.datetime.fromtimestamp(w["week"], dt.timezone.utc).date()
        for i, n in enumerate(w["days"]):
            day = start + dt.timedelta(days=i)
            daily[day] = daily.get(day, 0) + n
    days = sorted(d for d, n in daily.items() if n and d <= last_day)
    first = days[0]
    span = (last_day - first).days + 1
    return first, [daily.get(first + dt.timedelta(days=i), 0) for i in range(span)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true", help="skip fetching; rebuild from data/*.json")
    args = ap.parse_args()

    today = dt.datetime.now(dt.timezone.utc).date()
    if not args.offline:
        DATA.mkdir(exist_ok=True)
        for repo in REPOS:
            print(f"fetching {repo}")
            fetch(repo, today.isoformat())

    raws = [json.loads(raw_path(repo).read_text()) for repo in REPOS]
    fetched = max(r["fetched"] for r in raws)
    last_day = dt.date.fromisoformat(fetched) - dt.timedelta(days=1)

    repos = []
    for r in raws:
        first, daily = daily_counts(r["weeks"], last_day)
        total = sum(daily)
        print(f"{r['repo']:42} first star {first}  stars {total:>9,}  (GitHub count {r['stargazers_count']:,})")
        repos.append({"repo": r["repo"], "first": first.isoformat(), "daily": daily})

    island = json.dumps({"asOf": last_day.isoformat(), "fetched": fetched, "repos": repos}, separators=(",", ":"))
    page = PAGE.read_text()
    page, n = ISLAND.subn(lambda m: m.group(1) + island + m.group(3), page)
    if n != 1:
        raise SystemExit("index.html: data island not found")
    PAGE.write_text(page)
    print(f"wrote {PAGE.name}: data through {last_day}, {len(island):,} bytes of data")


if __name__ == "__main__":
    main()
