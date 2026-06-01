# MiniMax-M3 on DeepSWE

An independent **pass@1** measurement of the **MiniMax-M3** coding model on the
[**DeepSWE**](https://github.com/datacurve/deepswe) benchmark — 113 long-horizon,
behavior-verified software-engineering tasks across five languages — run
**provider-direct** through the unmodified **mini-swe-agent** harness.

📊 **[Full results page →](https://entrpi.github.io/misc/deep-swe-minimax-m3/)**

---

## Headline

> **pass@1 = 13.3%** — **15 of 113** tasks solved on a single attempt, within the
> canonical 90-minute working-time budget. *(Extended figure: 16.8% / 19-of-113 if
> you allow 4 passes the agent only reached past the budget — disclosed below, not
> claimed.)*

A task scores **reward = 1** only when the agent's patch makes the hidden
new-behavior tests pass **and** leaves the repository's pre-existing test suite
green. No partial credit.

This places M3 between **glm-5.1 (18%)** and **gemini-3.1-pro (10%)** on DeepSWE's
published ranking — see the [results page](https://entrpi.github.io/misc/deep-swe-minimax-m3/)
for the full leaderboard, efficiency scatter plots, and a normalized closeness analysis.

> **Read this as** "MiniMax-M3 on DeepSWE via mini-swe-agent, MiniMax-direct API."
> It is an independent measurement, **not** an official DeepSWE leaderboard entry —
> see [Comparability](#comparability--limits).

## What is DeepSWE?

DeepSWE is a benchmark of 113 real open-source feature requests (sourced from
swe-bench-ultra), each packaged in the Harbor task format with a hidden program
verifier and run in an **air-gapped** sandbox. Composition:

| Language   | Tasks |
|------------|------:|
| TypeScript | 35    |
| Python     | 34    |
| Go         | 34    |
| Rust       | 5     |
| JavaScript | 5     |

Most tasks are `feature_request` (106); the rest are `bugfix` (4) and
`enhancement` (3).

## Methodology

| | |
|---|---|
| **Agent** | mini-swe-agent (unmodified) |
| **Orchestrator** | [Pier](https://github.com/datacurve/pier) (Harbor task format) |
| **Model** | `MiniMax-M3` via MiniMax's Anthropic-compatible API (provider-direct) |
| **Attempts** | k = 1 (pass@1) |
| **Reasoning / token cap** | none — DeepSWE publishes no canonical budget |
| **Sandbox** | Modal, air-gapped (no internet egress except the model API) |
| **Concurrency** | ~36 tasks in parallel across 3 MiniMax keys |
| **Agent budget** | 90 min **working-time** (enforced at scoring), 135 min wall |
| **Per-task limits** | 2 CPU · 8 GB RAM · 20 GB disk · 30 min verifier |
| **Reward** | 1.0 iff new-behavior tests pass **and** base suite stays green |

We run the model at its own provider because that is the DeepSWE leaderboard
quickstart's convention (each model is hit at its native API; the *harness* is
what's standardized). MiniMax-direct is therefore the leaderboard-faithful axis,
not an intermediary.

**One deliberate harness deviation — 429 handling.** Under high concurrency the
provider returns rate-limit (429) errors. Rather than let a single 429 kill a trial
(the stock behavior), rate-limited calls are retried **in place** (trajectory
preserved, no work lost), the back-off time is logged, and the agent wall is set to
1.5× (135 min) for head-room. The real 90-minute budget is then re-imposed at scoring
as `working = wall − throttle wait`, so the model is judged on genuine working time.
This cleanly credits throttled tasks; a side effect is that 4 *un-throttled* passes
used the slack as real extra compute, which is why the strict headline (13.3%)
excludes them and the extended figure (16.8%) discloses them.

## Results by language

Strict pass@1 (small per-language counts — treat as directional):

| Language | Tasks | Passed | pass@1 |
|----------|------:|-------:|-------:|
| JavaScript | 5  | 2 | 40.0% |
| TypeScript | 35 | 6 | 17.1% |
| Go         | 34 | 4 | 11.8% |
| Python     | 34 | 3 |  8.8% |
| Rust       | 5  | 0 |  0.0% |

See the [results page](https://entrpi.github.io/misc/deep-swe-minimax-m3/) for
efficiency scatter plots, the closeness analysis, and a filterable task explorer.

## Failure modes

Of 113 scored tasks: **19 pass** (verification), **74 correctness** fails,
**12 timeout**, **8 regression** — and **0 harness errors** (the in-place 429 retry
eliminated the throttle-kill failures that plagued early high-concurrency runs).

- **pass** — verified (new tests green, base suite intact)
- **correctness** — submitted a patch that failed the new-behavior tests
- **regression** — patch broke the pre-existing base suite
- **timeout** — ran the full agent budget without converging, and failed

M3 rarely fails by giving up — it almost always submits a patch. Most losses are
**precision misses**: of the 94 non-passes, **35 pass ≥90%** of the new-behavior
tests (a handful of edge cases short), while **25 are total misses** (0% — often the
patch didn't compile against the new suite). Median across non-passes: **79%** of new
tests passing. Suite sizes range from 1 to 100+ tests, so this normalization matters —
"1 test short" means very different things at different denominators.

## Reproduce

The harness and runner live in the [DeepSWE benchmarking
setup](https://github.com/datacurve/deepswe). In brief:

```bash
# one task, locally, against MiniMax-direct
pier run -p tasks/<task-id> --agent mini-swe-agent \
  --model anthropic/MiniMax-M3 \
  --ae ANTHROPIC_BASE_URL=https://api.minimax.io/anthropic \
  --ae ANTHROPIC_API_BASE=https://api.minimax.io/anthropic \
  --ae ANTHROPIC_API_KEY=$MINIMAX_API_KEY \
  -n 1 --env modal
```

The full sweep was driven by a thin orchestrator (`run_bench.py`) that fans the
113 tasks across ~36 Modal sandboxes (3 MiniMax keys), then scored with
`analyze.py`. The report page is generated from the resulting `full-analysis.json`:

```bash
python3 gen_report.py        # data/*.json -> index.html
```

## Comparability & limits

- **Headline is the strict 90-min working-time figure (13.3%).** The 16.8% extended
  figure includes 4 passes the agent only reached past the budget; disclosed, not claimed.
- Single pass@1 run (k = 1); no across-seed variance estimate, so no CI on M3's number.
- We can't bit-verify our harness config matches the leaderboard team's, so this
  is labeled an **independent measurement**, not an official entry.
- Reward is the program verifier's binary pass/fail; no partial credit (the closeness
  analysis is descriptive only).
- The run used a flat-rate MiniMax subscription, so per-call cost isn't metered. The
  **cost figures are synthesized** from token counts at M3's standard pay-as-you-go
  list price ($0.60/M input, $0.12/M cache-read, $2.40/M output) — median **$7.48/task**.
  Peer efficiency anchors on the results page are sparse/partly-estimated from the blog.

## Layout

```
gen_report.py        report generator (data/ -> index.html)
index.html           the published page (entrpi.github.io/misc/deep-swe-minimax-m3/)
data/                derived, redaction-safe run data (no raw repos, no keys)
  full-analysis.json   per-task records (reward, mode, tokens, patch stats)
  task_meta.json       task -> language / category / title / repo
```
