# Top 10 star race

How fast the 10 most-starred GitHub repos on [Star History](https://www.star-history.com/)'s
global rank grew, with [REA](https://github.com/morluto/rea) highlighted. Each line runs from
the day a repo reached its 10th, 100th or 1,000th star to its current star count.

Published page: **<https://entrpi.github.io/misc/star-race/>**

## What's here

- **`index.html`**: self-contained page (inline CSS and JS, embedded data island). It has a line
  chart with a start-point toggle (10th / 100th / 1,000th star) and a time-axis toggle
  (all time / first year / log), plus a table of days to 100k and 300k stars.
- **`data/<owner>__<repo>.json`**: the raw weekly responses from GitHub, one file per repo,
  with the live `stargazers_count` at fetch time.
- **`update_data.py`**: fetches fresh data with the `gh` CLI and rewrites the data island in
  `index.html`. Run `./update_data.py --offline` to rebuild from `data/` without fetching.

## Data

Star counts come from GitHub's `GET /repos/{owner}/{repo}/stargazers/history` endpoint, which
returns weekly totals with a daily breakdown. GitHub added it in September 2026 after it
restricted the stargazer list endpoints. The history counts current stargazers only, so stars
from people who later unstarred a repo or deleted their account are missing.

The repo list is the top 10 of Star History's global rank on Nov 2, 2026. It is hard-coded in
`update_data.py`; edit `REPOS` there if the ranking changes.
