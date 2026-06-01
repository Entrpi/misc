#!/usr/bin/env python3
"""Generate the DeepSWE × MiniMax-M3 report page (docs/index.html) from run data.

Inputs (in data/):
  full-analysis.json   per-task records from deep-swe/local/bench/analyze.py
  task_meta.json       task_id -> {language, category, title, repo}
Output:
  index.html           self-contained page, served at entrpi.github.io/misc/deep-swe-minimax-m3/

Re-run after each analyze.py refresh:  python3 gen_report.py
"""
import json, re, html, math
from pathlib import Path
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RUN_DATE = "2026-06-02"

LANG_COLORS = {
    "typescript": "#3178c6", "javascript": "#f1e05a", "python": "#3572A5",
    "go": "#00ADD8", "rust": "#dea584",
}
MODE_COLORS = {
    "pass": "#7ee787", "correctness": "#f0883e", "regression": "#db61a2",
    "timeout": "#d29922", "error": "#f85149", "incomplete": "#6e7681",
}
MODE_DESC = {
    "pass": "reward = 1 — new behavior verified, base suite intact",
    "correctness": "submitted a patch that failed the new-behavior tests",
    "regression": "patch broke the pre-existing (base) test suite",
    "timeout": "ran the full agent budget without converging, and failed",
    "error": "harness/API error (e.g. retry-exhausted 429, verifier timeout)",
    "incomplete": "not yet scored",
}

# MiniMax-M3 standard pay-as-you-go list price (≤512K ctx), 2026 — used for the SYNTHESIZED
# comparable cost (the run itself used a flat-rate subscription, so cost_usd is unmetered).
PRICE = {"in": 0.60, "cache": 0.12, "out": 2.40}  # $/M tokens

# DeepSWE published leaderboard (pass rate ± 95% CI) from deepswe.datacurve.ai/blog#results.
# We insert MiniMax-M3 (independent measurement) at its rank. Peer rows are Datacurve's.
PEERS = [
    ("gpt-5.5 [xhigh]", 70, 4), ("gpt-5.4 [xhigh]", 56, 5),
    ("claude-opus-4.7 [max]", 54, 5), ("claude-sonnet-4.6 [high]", 32, 4),
    ("gemini-3.5-flash [medium]", 28, 4), ("gpt-5.4-mini [xhigh]", 24, 4),
    ("kimi-k2.6", 24, 4), ("mimo-v2.5-pro", 19, 4), ("glm-5.1", 18, 4),
    ("gemini-3.1-pro", 10, 3), ("deepseek-v4-pro", 8, 2), ("gemini-3-flash", 5, 2),
]
# Sparse peer efficiency anchors Datacurve published (some estimated on their page).
PEER_OUT_TOK = [("gpt-5.5", 70, 47), ("gpt-5.4", 56, 90), ("claude-opus-4.7", 54, 150)]  # k output tok
PEER_COST = [("gpt-5.4", 56, 3.30), ("gpt-5.5", 70, 5.80)]  # $/trial
PEER_DUR = [("gpt-5.5", 70, 20), ("gemini-3.5-flash", 28, 15)]  # minutes

def load(name, default):
    p = DATA / name
    return json.loads(p.read_text()) if p.exists() else default

def scrub(s):
    return re.sub(r"sk-[A-Za-z0-9_\-]{8,}", "sk-***REDACTED***", s) if isinstance(s, str) else s

def esc(s):
    return html.escape(str(s if s is not None else ""))

def pct(a, b):
    return f"{a/b*100:.1f}%" if b else "—"

def median(vals):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    n = len(vals)
    return vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2

# ---------------- load + fold in metadata ----------------
recs = load("full-analysis.json", [])
meta = load("task_meta.json", {})
for r in recs:
    m = meta.get(r["task"], {})
    r["title"] = m.get("title") or r["task"]
    r["repo"] = m.get("repo") or ""
    r["exception"] = scrub(r.get("exception"))

scored = [r for r in recs if r.get("mode") not in (None, "incomplete")]
total_tasks = 113
n_scored = len(scored)
n_strict = sum(1 for r in recs if r.get("strict_pass"))
n_ext = sum(1 for r in recs if r["reward"] == 1.0)
over_passes = [r for r in recs if r["reward"] == 1.0 and r.get("over_budget")]
strict_rate = n_strict / n_scored * 100 if n_scored else 0
ext_rate = n_ext / n_scored * 100 if n_scored else 0

modes = Counter(r["mode"] for r in recs)
in_tok = sum(r.get("in_tok") or 0 for r in recs)
out_tok = sum(r.get("out_tok") or 0 for r in recs)
cache_tok = sum(r.get("cache_tok") or 0 for r in recs)

med_steps = median([r.get("agent_steps") for r in scored])
med_out = median([r.get("out_tok") for r in scored])
med_in = median([r.get("in_tok") for r in scored])
med_cost = median([r.get("cost_synth_usd") for r in scored])
med_work = median([r.get("working_sec") for r in scored])
synth_total = sum(r.get("cost_synth_usd") or 0 for r in recs)

# by language / category (strict pass)
by_lang = defaultdict(lambda: [0, 0])
for r in scored:
    by_lang[r["language"]][1] += 1
    if r.get("strict_pass"):
        by_lang[r["language"]][0] += 1

# new-test closeness over genuine verification failures (reward != 1). Over-budget passes are
# NOT misses — they passed every test, just past budget — so they're excluded here.
fails = [r for r in scored if r["reward"] != 1.0]
near = [r for r in fails if r["new_tests"]["pct_passing"] >= 90]
mid = [r for r in fails if 0 < r["new_tests"]["pct_passing"] < 90]
zero = [r for r in fails if r["new_tests"]["pct_passing"] == 0]
med_close = median([r["new_tests"]["pct_passing"] for r in fails])

def fmt_tok(n):
    return f"{n/1e6:.1f}M" if n >= 1e6 else (f"{n/1e3:.0f}k" if n else "0")

# ---------------- CSS (reuse the analysis page theme) ----------------
TEMPLATE = Path("/Users/ent/code/deep-swe/local/docs/deepswe-analysis.html")
CSS = TEMPLATE.read_text().split("<style>")[1].split("</style>")[0] if TEMPLATE.exists() else ""
CSS += """
/* report-specific additions */
.scatter{background:var(--card,#0d1117);border:1px solid #21262d;border-radius:10px;padding:8px}
.scatter text{fill:#8b949e;font:11px var(--mono,monospace)}
.scatter .axis{stroke:#30363d;stroke-width:1}
.scatter .grid{stroke:#21262d;stroke-width:1;stroke-dasharray:2 3}
.dot-pass{fill:#7ee787;fill-opacity:.85}
.dot-fail{fill:#f0883e;fill-opacity:.6}
.dot-peer{fill:#58a6ff}
.lb-me{background:rgba(126,231,135,.10)}
.lb-me td{font-weight:700}
.legend span{display:inline-flex;align-items:center;gap:5px;margin-right:14px;font-size:12px;color:#8b949e}
.legend i{width:10px;height:10px;border-radius:50%;display:inline-block}
table.lb td:nth-child(3),table.lb th:nth-child(3){text-align:right}
.closebar{display:flex;height:26px;border-radius:6px;overflow:hidden;margin:10px 0 4px;font-size:12px}
.closebar div{display:flex;align-items:center;justify-content:center;color:#0d1117;font-weight:700}
"""

def stat(num, label):
    return f'<div class="stat"><div class="stat-num">{num}</div><div class="stat-label">{label}</div></div>'

def bar(label, val, total, color, lw=120):
    w = (val / total * 100) if total else 0
    return (f'<div class="bar-row"><div class="bar-label" style="width:{lw}px">{esc(label)}</div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{w:.1f}%;background:{color}"></div></div>'
            f'<div class="bar-val">{val}</div></div>')

def lang_badge(L):
    return f'<span class="lang" style="background:{LANG_COLORS.get(L,"#888")}">{esc(L)}</span>'

# ---------------- SVG scatter: x=metric, y=% new tests passing, color=pass/fail ----------------
def scatter(points, peers, xlabel, xmax, xticks, logx=False, peer_unit=""):
    """points: list of (x, pct_passing, is_pass, task). peers: list of (name, score%, xval)."""
    W, H, PADL, PADR, PADT, PADB = 560, 300, 48, 18, 16, 40
    pw, ph = W - PADL - PADR, H - PADT - PADB
    def sx(x):
        if logx:
            x = max(x, 1)
            return PADL + math.log10(x) / math.log10(xmax) * pw
        return PADL + (x / xmax) * pw
    def sy(p):  # p in 0..100
        return PADT + (1 - p / 100) * ph
    parts = [f'<svg class="scatter" viewBox="0 0 {W} {H}" width="100%" preserveAspectRatio="xMidYMid meet">']
    # y grid (0,25,50,75,100)
    for gy in (0, 25, 50, 75, 100):
        y = sy(gy)
        parts.append(f'<line class="grid" x1="{PADL}" y1="{y:.1f}" x2="{W-PADR}" y2="{y:.1f}"/>')
        parts.append(f'<text x="{PADL-6}" y="{y+3:.1f}" text-anchor="end">{gy}%</text>')
    # x ticks
    for xt in xticks:
        x = sx(xt)
        parts.append(f'<line class="grid" x1="{x:.1f}" y1="{PADT}" x2="{x:.1f}" y2="{H-PADB}"/>')
        lbl = f"{xt:g}{peer_unit}"
        parts.append(f'<text x="{x:.1f}" y="{H-PADB+14:.1f}" text-anchor="middle">{lbl}</text>')
    parts.append(f'<line class="axis" x1="{PADL}" y1="{H-PADB}" x2="{W-PADR}" y2="{H-PADB}"/>')
    parts.append(f'<line class="axis" x1="{PADL}" y1="{PADT}" x2="{PADL}" y2="{H-PADB}"/>')
    parts.append(f'<text x="{PADL+pw/2}" y="{H-4}" text-anchor="middle">{esc(xlabel)}</text>')
    parts.append(f'<text x="14" y="{PADT+ph/2}" text-anchor="middle" transform="rotate(-90 14 {PADT+ph/2})">% new tests passing</text>')
    # peer reference points (score on y as %, x given)
    for name, score, xv in peers:
        x, y = sx(xv), sy(score)
        parts.append(f'<circle class="dot-peer" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
        parts.append(f'<text x="{x+7:.1f}" y="{y+3:.1f}" style="fill:#58a6ff">{esc(name)}</text>')
    # M3 task dots
    for x, p, is_pass, task in points:
        cx, cy = sx(x), sy(p)
        cls = "dot-pass" if is_pass else "dot-fail"
        parts.append(f'<circle class="{cls}" cx="{cx:.1f}" cy="{cy:.1f}" r="4"><title>{esc(task)} — {p:.0f}% new tests, {"PASS" if is_pass else "fail"}</title></circle>')
    parts.append("</svg>")
    return "".join(parts)

# build point sets
def pts(metric_fn):
    out = []
    for r in scored:
        v = metric_fn(r)
        if v is None:
            continue
        out.append((v, r["new_tests"]["pct_passing"], bool(r.get("strict_pass")), r["task"]))
    return out

sc_out = scatter(pts(lambda r: (r.get("out_tok") or 0) / 1000),
                 [(n, s, x) for n, s, x in PEER_OUT_TOK],
                 "median output tokens per task (thousands)", 320, [0, 50, 100, 150, 200, 250, 300], peer_unit="k")
sc_dur = scatter(pts(lambda r: (r.get("working_sec") or 0) / 60),
                 [(n, s, x) for n, s, x in PEER_DUR],
                 "working duration (min, throttle-excluded)", 150, [0, 30, 60, 90, 120, 150], peer_unit="m")
sc_cost = scatter(pts(lambda r: r.get("cost_synth_usd")),
                  [(n, s, x) for n, s, x in PEER_COST],
                  "synthesized cost per task (USD, PAYG list price)", 30, [0, 5, 10, 15, 20, 25, 30], peer_unit="$")

# ---------------- leaderboard table ----------------
me = ("MiniMax-M3 [default]", round(strict_rate), None)
board = sorted(PEERS + [me], key=lambda x: -x[1])
lb_rows = ""
for name, score, ci in board:
    is_me = name.startswith("MiniMax-M3")
    cls = ' class="lb-me"' if is_me else ""
    ci_str = f"±&nbsp;{ci}%" if ci is not None else "n/a"
    tag = ' <span class="muted" style="font-weight:400">(this run, independent)</span>' if is_me else ""
    score_str = f"{strict_rate:.1f}%" if is_me else f"{score}%"
    lb_rows += f'<tr{cls}><td>{esc(name)}{tag}</td><td class="muted">{ci_str}</td><td>{score_str}</td></tr>'

# ---------------- closeness stacked bar ----------------
nf = len(fails) or 1
close_bar = (
    f'<div class="closebar">'
    f'<div style="width:{len(near)/nf*100:.1f}%;background:#7ee787" title="≥90% of new tests pass">{len(near)}</div>'
    f'<div style="width:{len(mid)/nf*100:.1f}%;background:#d29922" title="1–89%">{len(mid)}</div>'
    f'<div style="width:{len(zero)/nf*100:.1f}%;background:#f85149" title="0% — total miss / build failure">{len(zero)}</div>'
    f'</div>')

# ---------------- task explorer rows ----------------
def outcome_pill(r):
    return f'<span class="lang" style="background:{MODE_COLORS.get(r["mode"],"#888")}">{esc(r["mode"])}</span>'

task_rows = ""
for r in sorted(recs, key=lambda x: (not x.get("strict_pass"), -x["new_tests"]["pct_passing"], x["language"])):
    patch = r.get("patch") or {}
    pstr = f'{patch.get("files",0)}f / +{patch.get("added",0)}'
    repo_short = re.sub(r"^https://github.com/|\.git$", "", r.get("repo", ""))
    close = r["new_tests"]["pct_passing"]
    badge = "✓ over-budget" if (r["reward"] == 1.0 and r.get("over_budget")) else ""
    task_rows += (
        f'<tr data-lang="{esc(r["language"])}" data-mode="{esc(r["mode"])}">'
        f'<td>{outcome_pill(r)}<div class="tt-repo muted">{badge}</div></td>'
        f'<td><div class="tt-title">{esc(r["title"])}</div>'
        f'<div class="tt-repo muted">{esc(repo_short)}</div></td>'
        f'<td>{lang_badge(r["language"])}</td>'
        f'<td class="muted">{close:.0f}%</td>'
        f'<td class="muted">{r.get("agent_steps") or "—"}</td>'
        f'<td class="tt-repo muted">{pstr}</td></tr>'
    )

order = ["pass", "correctness", "regression", "timeout", "error"]
cards = "".join([
    stat(f"{strict_rate:.1f}%", f"pass@1 strict ({n_strict}/{n_scored})"),
    stat(f"{ext_rate:.1f}%", f"extended cap ({n_ext}/{n_scored})"),
    stat(med_steps or "—", "median agent steps"),
    stat(fmt_tok(med_out or 0), "median output tokens"),
    stat(f"${med_cost:.2f}" if med_cost else "—", "median cost / task"),
    stat("5", "languages"),
])

# failure-mode bars
maxmode = max(modes.values()) if modes else 1
mode_bars = ""
for m in order:
    if modes.get(m):
        mode_bars += (f'<div class="bar-row"><div class="bar-label" style="width:120px">{m}</div>'
                      f'<div class="bar-track"><div class="bar-fill" style="width:{modes[m]/maxmode*100:.1f}%;'
                      f'background:{MODE_COLORS[m]}"></div></div><div class="bar-val">{modes[m]}</div></div>'
                      f'<div class="muted" style="font-size:12px;margin:-2px 0 8px 132px">{MODE_DESC[m]}</div>')

lang_rows = ""
for L in sorted(by_lang, key=lambda x: -by_lang[x][1]):
    p, n = by_lang[L]
    lang_rows += f"<tr><td>{lang_badge(L)}</td><td>{n}</td><td>{p}</td><td><b>{pct(p,n)}</b></td></tr>"
lang_bars = "".join(bar(L, by_lang[L][0], by_lang[L][1] or 1, LANG_COLORS.get(L, "#888"))
                    for L in sorted(by_lang, key=lambda x: -by_lang[x][1]))

PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MiniMax-M3 on DeepSWE — Benchmark Results</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<nav>
  <div class="brand">M3<span>×</span>DeepSWE</div>
  <div class="tag">Benchmark results</div>
  <a href="#overview">Overview</a>
  <a href="#headline">Headline</a>
  <a href="#leaderboard">Leaderboard</a>
  <a href="#method">Method</a>
  <a href="#bylang">By language</a>
  <a href="#modes">Failure modes</a>
  <a href="#closeness">Closeness</a>
  <a href="#efficiency">Efficiency</a>
  <a href="#explorer">Tasks</a>
  <a href="#caveats">Limits</a>
</nav>
<main>

<section class="hero" id="overview">
  <h1>MiniMax-M3 on DeepSWE</h1>
  <div class="sub">Pass@1 of the MiniMax-M3 coding model on the 113-task DeepSWE
    long-horizon software-engineering benchmark, run provider-direct through the
    unmodified mini-swe-agent harness.</div>
  <div style="margin-top:14px">
    <span class="pill">MiniMax-M3</span><span class="pill">113 tasks</span>
    <span class="pill">pass@1 / k=1</span><span class="pill">mini-swe-agent harness</span>
    <span class="pill">MiniMax-direct API</span><span class="pill">air-gapped sandboxes</span>
    <span class="pill">run {RUN_DATE}</span>
  </div>
  <div class="stats">{cards}</div>
  <p class="lead">DeepSWE is a behavior-verified benchmark of 113 real open-source
  feature requests across five languages. Each task ships hidden tests; a solution
  scores <b>reward = 1</b> only if it makes the new-behavior tests pass <i>without</i>
  breaking the repository's pre-existing suite. This page reports MiniMax-M3's
  single-attempt (pass@1) performance and where it lands among published models.</p>
</section>

<section id="headline">
  <h2>Headline result</h2>
  <div class="grid2">
    <div class="card">
      <div style="font-size:3.2rem;font-weight:750;font-family:var(--mono);color:#7ee787">{strict_rate:.1f}%</div>
      <div class="muted"><b>pass@1 (strict)</b> — {n_strict} of {n_scored} tasks solved within the
      canonical 90-minute working-time budget. This is the directly-comparable figure.</div>
    </div>
    <div class="card">
      <div style="font-size:3.2rem;font-weight:750;font-family:var(--mono);color:#d29922">{ext_rate:.1f}%</div>
      <div class="muted"><b>pass@1 (extended)</b> — {n_ext} of {n_scored} including
      {len(over_passes)} passes that the agent only reached after running past 90 minutes of
      working time (see below). Reported for transparency, not claimed as clean solves.</div>
    </div>
  </div>
  <div class="callout warn"><b>Why two numbers.</b> To absorb provider rate-limit (429)
  back-off without losing work, the agent wall was set to 1.5× the 90-minute budget and the
  real budget was re-imposed at scoring as <code>working = wall − throttle&nbsp;wait</code>.
  That cleanly credits throttled tasks, but a handful of <i>un-throttled</i> tasks used the
  slack as genuine extra compute. {len(over_passes)} passes
  (<code>{', '.join(esc(r["task"]) for r in over_passes)}</code>) had &gt;90&nbsp;min of working
  time — the agent was still editing source past the budget — so the strict figure excludes them.</div>
  <div class="callout"><b>Read this as:</b> “MiniMax-M3 on DeepSWE via the mini-swe-agent
  harness, MiniMax-direct API.” An independent measurement, <i>not</i> an official DeepSWE
  leaderboard entry — see <a href="#caveats">Comparability &amp; limits</a>.</div>
</section>

<section id="leaderboard">
  <h2>Where M3 lands</h2>
  <p class="muted">DeepSWE's published pass rates (± 95% CI) from
  <a href="https://deepswe.datacurve.ai/blog#results">deepswe.datacurve.ai</a>, with
  MiniMax-M3 inserted at its strict rank. M3's row is our independent measurement; all
  others are Datacurve's reported figures.</p>
  <div class="card">
    <table class="lb"><thead><tr><th>Model</th><th>95% CI</th><th>pass@1</th></tr></thead>
    <tbody>{lb_rows}</tbody></table>
  </div>
</section>

<section id="method">
  <h2>Methodology</h2>
  <div class="grid2">
    <div class="card">
      <h3 style="margin-top:0">Harness</h3>
      <dl class="kv">
        <dt>agent</dt><dd>mini-swe-agent (unmodified loop)</dd>
        <dt>orchestrator</dt><dd>Pier (Harbor task format)</dd>
        <dt>model id</dt><dd><code>MiniMax-M3</code></dd>
        <dt>endpoint</dt><dd>MiniMax Anthropic-compatible API (provider-direct)</dd>
        <dt>k</dt><dd>1 attempt per task (pass@1)</dd>
        <dt>cost limit</dt><dd>unlimited — no per-task token/reasoning cap</dd>
      </dl>
    </div>
    <div class="card">
      <h3 style="margin-top:0">Environment &amp; budget</h3>
      <dl class="kv">
        <dt>sandbox</dt><dd>Modal, air-gapped (no internet)</dd>
        <dt>concurrency</dt><dd>~36 tasks across 3 MiniMax keys</dd>
        <dt>agent budget</dt><dd>90 min working-time (enforced at scoring)</dd>
        <dt>agent wall</dt><dd>135 min (1.5× — throttle head-room)</dd>
        <dt>verifier budget</dt><dd>30 min wall-clock</dd>
        <dt>reward</dt><dd>1.0 iff new tests pass &amp; base suite intact</dd>
      </dl>
    </div>
  </div>
  <p class="muted">429 handling is the one harness deviation, kept deliberately pure:
  rate-limited model calls are retried <i>in place</i> (the trajectory is preserved, no work
  lost), and the exact back-off time is logged and subtracted from wall-clock so the model is
  judged against a true 90-minute working budget. DeepSWE publishes no canonical reasoning-token
  budget, so we run mini-swe-agent at its defaults — the leaderboard convention of hitting each
  model at its own provider.</p>
</section>

<section id="bylang">
  <h2>Results by language</h2>
  <div class="grid2">
    <div class="card">
      <table><thead><tr><th>Language</th><th>Tasks</th><th>Passed</th><th>pass@1</th></tr></thead>
      <tbody>{lang_rows}</tbody></table>
    </div>
    <div class="card">{lang_bars}</div>
  </div>
  <p class="muted">Strict pass@1 by language. Counts are small per language, so treat these as
  directional rather than precise.</p>
</section>

<section id="modes">
  <h2>Failure modes</h2>
  <p class="muted">Every scored task classified by outcome. Notably, M3 rarely fails by going
  silent — it almost always submits a patch (very few empty-patch trials); most losses are
  <i>precision</i> misses on the new behavior, not give-ups.</p>
  <div class="card">{mode_bars}</div>
</section>

<section id="closeness">
  <h2>How close were the misses?</h2>
  <p class="muted">A raw pass/fail rate hides how close a failed attempt came. Each task's hidden
  suite has a different size (from 1 test to 100+), so we normalize: <b>% of new-behavior tests
  passing</b>. Of the {len(fails)} non-passes:</p>
  {close_bar}
  <div class="legend" style="margin-bottom:10px">
    <span><i style="background:#7ee787"></i>≥90% passing — near-miss ({len(near)})</span>
    <span><i style="background:#d29922"></i>1–89% — partial ({len(mid)})</span>
    <span><i style="background:#f85149"></i>0% — total miss / build failure ({len(zero)})</span>
  </div>
  <p class="muted">Median across all non-passes: <b>{med_close:.0f}%</b> of new tests passing.
  Many "fails" are a handful of edge-case tests short of a full solve; a separate cluster are
  total misses where the patch didn't compile against the new suite.</p>
</section>

<section id="efficiency">
  <h2>Efficiency</h2>
  <p class="muted">Each orange/green dot is one of the 113 tasks: x = the resource used, y =
  % of new tests it passed (green = scored a strict pass). Blue points are the few peer anchors
  Datacurve published, plotted at their model-level pass rate. M3 is strikingly
  <b>token-hungry and iterative</b> — a median {fmt_tok(med_out or 0)} output tokens and
  {med_steps:.0f} agent steps per task, well above frontier models that score higher with less.</p>
  <div class="grid2">
    <div class="card"><h3 style="margin-top:0">Score vs. output tokens</h3>{sc_out}</div>
    <div class="card"><h3 style="margin-top:0">Score vs. duration</h3>{sc_dur}</div>
  </div>
  <div class="card" style="margin-top:14px"><h3 style="margin-top:0">Score vs. synthesized cost (PAYG list price)</h3>{sc_cost}
    <p class="muted" style="margin-bottom:0">Cost synthesized from token counts at MiniMax-M3's
    standard list price (${PRICE['in']:.2f}/M input, ${PRICE['cache']:.2f}/M cache-read,
    ${PRICE['out']:.2f}/M output) — the actual run used a flat-rate subscription. Median
    <b>${med_cost:.2f}</b>/task; M3's heavy context re-reads dominate the bill even at a low
    per-token rate. Peer anchors are Datacurve's published per-trial costs.</p></div>
  <p class="muted" style="font-size:12px">Peer efficiency points are sparse and partly estimated
  on Datacurve's page; treat them as rough context, not a like-for-like overlay. Duration uses
  throttle-excluded working time.</p>
</section>

<section id="explorer">
  <h2>Task explorer</h2>
  <div class="controls">
    <input type="text" id="q" placeholder="filter by title or repo…">
    <span class="chip on" data-f="lang" data-v="all">all langs</span>
    {''.join(f'<span class="chip" data-f="lang" data-v="{L}">{L}</span>' for L in sorted(by_lang))}
    <span class="chip on" data-f="mode" data-v="all">all outcomes</span>
    {''.join(f'<span class="chip" data-f="mode" data-v="{m}">{m}</span>' for m in order if modes.get(m))}
    <span id="taskCount"></span>
  </div>
  <table id="taskTable"><thead><tr><th>Outcome</th><th>Task</th><th>Lang</th><th>New&nbsp;tests</th><th>Steps</th><th>Patch</th></tr></thead>
  <tbody>{task_rows}</tbody></table>
  <p class="muted" style="font-size:12px">"New tests" = % of the task's new-behavior suite that
  passed. Outcomes tagged "✓ over-budget" are extended-cap passes excluded from the strict figure.</p>
</section>

<section id="caveats">
  <h2>Comparability &amp; limits</h2>
  <div class="callout"><b>Provider-direct is the leaderboard-faithful axis.</b>
  DeepSWE standardizes the <i>harness</i> (mini-swe-agent, identical prompt/tools) and hits each
  model at its own provider. We run MiniMax-M3 through MiniMax's own API for exactly that reason.</div>
  <ul>
    <li><b>Headline is the strict 90-min figure ({strict_rate:.1f}%).</b> The {ext_rate:.1f}%
    extended figure includes {len(over_passes)} passes the agent only reached past the budget;
    we disclose but do not claim them.</li>
    <li>Single pass@1 run (k=1); no across-seed variance estimate, so no CI on M3's own number.</li>
    <li>We cannot bit-verify our harness config against the leaderboard team's, so this is an
    independent measurement, not an official entry.</li>
    <li>The cost column is synthesized from token counts at list price (the run used a flat-rate
    subscription); peer efficiency anchors are sparse/partly-estimated from the blog.</li>
    <li>Reward is the program verifier's: new-behavior tests pass and the base suite stays green.
    No partial credit — the closeness chart above is descriptive only.</li>
  </ul>
</section>

</main>
</div>
<footer>
  MiniMax-M3 × DeepSWE · pass@1 via mini-swe-agent, MiniMax-direct · generated {RUN_DATE}.
  DeepSWE is a benchmark of 113 behavior-verified OSS feature requests.
</footer>
<script>
const rows=[...document.querySelectorAll('#taskTable tbody tr')];
const f={{lang:'all',mode:'all',q:''}};
function apply(){{
  let n=0;
  for(const r of rows){{
    const okL=f.lang==='all'||r.dataset.lang===f.lang;
    const okM=f.mode==='all'||r.dataset.mode===f.mode;
    const okQ=!f.q||r.textContent.toLowerCase().includes(f.q);
    const show=okL&&okM&&okQ; r.style.display=show?'':'none'; if(show)n++;
  }}
  document.getElementById('taskCount').textContent=n+' tasks';
}}
document.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{{
  const dim=c.dataset.f;
  document.querySelectorAll(`.chip[data-f="${{dim}}"]`).forEach(x=>x.classList.remove('on'));
  c.classList.add('on'); f[dim]=c.dataset.v; apply();
}});
document.getElementById('q').oninput=e=>{{f.q=e.target.value.toLowerCase();apply();}};
apply();
</script>
</body>
</html>
"""

(HERE / "index.html").write_text(PAGE)
print(f"wrote index.html  |  strict={strict_rate:.1f}% ({n_strict}/{n_scored})  "
      f"extended={ext_rate:.1f}% ({n_ext}/{n_scored})  over-budget passes={len(over_passes)}  "
      f"near-miss={len(near)} total-miss={len(zero)}  synth_total=${synth_total:.0f}")
