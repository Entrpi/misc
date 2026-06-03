#!/usr/bin/env python3
"""Generate the DeepSWE Scenario Catalog — a rich, self-contained HTML report
describing the full set of 113 challenges the DeepSWE benchmark tests against.

Reads local/bench/catalog_full.json (merged quantitative + semantic per-task data)
and writes local/docs/deepswe-scenario-catalog.html. Self-contained: inline CSS,
inline SVG/CSS charts, and a JSON data island driving an interactive catalog table.
"""
import json, html, statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "local/bench/catalog_full.json"
OUT  = ROOT / "local/docs/deepswe-scenario-catalog.html"
rows = json.load(open(DATA))

def esc(s): return html.escape(str(s if s is not None else ""))

# ---- aggregates -------------------------------------------------------------
N = len(rows)
langs = Counter(r["lang"] for r in rows)
cats  = Counter(r["cat"] for r in rows)
diffs = Counter(r["difficulty_signal"] for r in rows)
themes= Counter(t for r in rows for t in (r["theme_tags"] or []))
repos = Counter(r["repo"] for r in rows)
multi = {k:v for k,v in repos.items() if v>1}
eff   = [r["eff_tests"] for r in rows if r["eff_tests"]]
sol   = [r["sol_added"] for r in rows]
words = [r["instr_words"] for r in rows]
total_tests = sum(eff)

LANG_LABEL = {"typescript":"TypeScript","python":"Python","go":"Go","javascript":"JavaScript","rust":"Rust"}
LANG_COLOR = {"typescript":"#3178c6","python":"#3776ab","go":"#00add8","javascript":"#f0db4f","rust":"#dea584"}
DIFF_COLOR = {"moderate":"#7ee787","involved":"#58a6ff","intricate":"#f0883e"}
DIFF_ORDER = ["moderate","involved","intricate"]

# theme families for the narrative section ------------------------------------
FAMILIES = [
  ("Languages, parsers & compilers",
   ["interpreter/codegen","parsing","type-system"],
   "Roughly a third of the suite lives inside a language toolchain — interpreters, parser "
   "generators, formatters, and type checkers. Tasks add real language features (stepped "
   "slices, destructuring, default arguments, <code>using</code> declarations, methods on "
   "user types), grammar-conflict analysis, and character-class optimization. Success means "
   "producing parser/AST/runtime behavior that matches a hand-written reference exactly."),
  ("Data shaping, serialization & schemas",
   ["data-transformation","serialization","schema-validation"],
   "The single largest behavior cluster. Agents implement (de)serializers, schema validators, "
   "and bidirectional format converters: error-stack serialization, recursive/lazy schemas, "
   "JSON-Schema <code>$ref</code>/<code>if-then-else</code>, TOML table converters, CSS "
   "shorthand expansion, and typed heterogeneous sorting. These reward precise edge-case "
   "handling and clean round-tripping."),
  ("Query builders, stores & persistence",
   ["query-builder","orm/database","persistence","caching"],
   "Database- and query-adjacent work: SQL window-function and grouping builders, JSONPath "
   "querying, keyset cursor pagination, three-way Git merge, checkpoint/rollback import "
   "safety, snapshot systems, and persistent analysis caches. Many require both a correct "
   "in-memory model and a durable on-disk format."),
  ("Concurrency, lifecycle & resilience",
   ["concurrency","lifecycle/resource-mgmt","streaming","retry/resilience"],
   "Coordination-heavy scenarios: dependency-ordered async init with rollback, hierarchical "
   "evaluation cancellation, single-active-consumer election, stream multiplexing with "
   "priority and flow control, circuit breakers, deterministic retry, and durability wait "
   "APIs. These stress correct ordering, cleanup, and failure semantics under contention."),
  ("Networking & protocols",
   ["networking/http"],
   "HTTP and wire-protocol behavior: implicit HEAD/OPTIONS, deprecation headers, a "
   "standards-faithful cookie store, multipart and streaming-JSON parsing, incremental "
   "GraphQL delivery, and Server-Sent Events. RFC fidelity and header/precedence rules "
   "dominate."),
  ("State management & collections",
   ["state-management","collections/iterators"],
   "A large slice driven by the ECS library <em>koota</em> (aspects, snapshots, deferred "
   "mutation buffers, relation-pair tracking, predicates) plus reactive selectors, restored "
   "query state, and functional iterator combinators. Fine-grained change detection is the "
   "recurring challenge."),
  ("Reliability, security & observability",
   ["observability/metrics","error-handling","security/taint"],
   "Cross-cutting correctness: interprocedural taint analysis, structured warning-suppression "
   "directives, evaluation profiling, drift/compliance detection, transactional config "
   "reload, and rich error classification. Often the 'feature' <em>is</em> a diagnostic."),
  ("UI, rendering & terminals",
   ["terminal-ui","layout/rendering"],
   "Presentation logic with exacting output: CSS grid layout, IntersectionObserver geometry, "
   "ANSI-safe truncation, Kitty-protocol key phases, multicolumn math spans, blend-range "
   "masks, and shared-toolbar focus routing."),
]
fam_assigned = set()
fam_counts = []
for name, tags, _ in FAMILIES:
    members = [r for r in rows if any(t in tags for t in (r["theme_tags"] or []))]
    fam_counts.append((name, tags, members))

# ---- chart helpers ----------------------------------------------------------
def hbars(items, total, color_fn, cap=False):
    mx = max(v for _,v in items) or 1
    out=['<div class="bars">']
    for label,v in items:
        pct = v/mx*100
        col = color_fn(label)
        lab = label.replace("typescript","TypeScript").replace("javascript","JavaScript")
        lab = LANG_LABEL.get(label, lab)
        labcls = " cap" if cap else ""
        out.append(
          f'<div class="bar-row"><div class="bar-label{labcls}" title="{esc(label)}">{esc(lab)}</div>'
          f'<div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%;background:{col}"></div></div>'
          f'<div class="bar-val">{v}</div></div>')
    out.append('</div>')
    return "".join(out)

# suite-size histogram buckets
BUCKETS=[("1–5",1,5),("6–15",6,15),("16–30",16,30),("31–60",31,60),("61–120",61,120),("121+",121,10**9)]
buck=Counter()
for r in rows:
    e=r["eff_tests"]
    if not e: continue
    for name,lo,hi in BUCKETS:
        if lo<=e<=hi: buck[name]+=1;break
hist_items=[(name,buck.get(name,0)) for name,_,_ in BUCKETS]

# ---- table data island ------------------------------------------------------
def repo_short(r): return r["repo"]
tbl=[]
for r in sorted(rows, key=lambda x:x["title"].lower()):
    tbl.append({
        "id":r["task_id"],"title":r["title"],"repo":r["repo"],
        "lang":r["lang"],"cat":r["cat"],"diff":r["difficulty_signal"],
        "domain":r["domain"],"one":r["one_liner"],"build":r["what_it_builds"],
        "verifies":r["verifies"],"tags":r["theme_tags"] or [],
        "tests":r["eff_tests"],"approx":r["eff_approx"],
        "sol":r["sol_added"],"solf":r["sol_files"],"words":r["instr_words"],
        "url":r.get("repo"),
    })
DATA_JSON=json.dumps(tbl, separators=(",",":"))

# ---- HTML -------------------------------------------------------------------
def stat(num,label,sub=""):
    s=f'<div class="stat-sub">{esc(sub)}</div>' if sub else ""
    return f'<div class="stat"><div class="stat-num">{num}</div><div class="stat-label">{esc(label)}</div>{s}</div>'

lang_chart = hbars([(k,v) for k,v in langs.most_common()], N, lambda l:LANG_COLOR.get(l,"#58a6ff"))
cat_chart  = hbars([(k,v) for k,v in cats.most_common()], N, lambda l:{"feature_request":"#7ee787","bugfix":"#f85149","enhancement":"#58a6ff"}.get(l,"#58a6ff"))
diff_chart = hbars([(k,diffs[k]) for k in DIFF_ORDER if k in diffs], N, lambda l:DIFF_COLOR.get(l,"#58a6ff"))
theme_chart= hbars(themes.most_common(), N, lambda l:"#58a6ff", cap=True)
hist_chart = hbars(hist_items, N, lambda l:"#bc8cff")
multi_sorted = sorted(multi.items(), key=lambda x:(-x[1],x[0]))

nav_links = [
  ("overview","Overview"),("how","How it works"),("shape","The shape of the suite"),
  ("languages","Languages"),("themes","Behavior themes"),("difficulty","Difficulty & size"),
  ("repos","Source projects"),("families","What it exercises"),("catalog","Full catalog (113)"),
  ("notes","Notes & method"),
]
nav_html="".join(f'<a href="#{i}">{esc(t)}</a>' for i,t in nav_links)
nav_html+=('<a href="https://entrpi.github.io/misc/deep-swe-minimax-m3/" '
           'style="margin-top:14px;color:var(--accent2)">↗ MiniMax-M3 results</a>')

family_cards=[]
for name,tags,members in fam_counts:
    desc=[d for n,t,d in FAMILIES if n==name][0]
    chips="".join(f'<span class="chip">{esc(t)}</span>' for t in tags)
    ex=", ".join(esc(m["title"]) for m in members[:4])
    family_cards.append(
      f'<div class="fam"><div class="fam-h"><span class="fam-n">{esc(name)}</span>'
      f'<span class="fam-c">{len(members)} tasks</span></div>'
      f'<div class="fam-tags">{chips}</div><p>{desc}</p></div>')
family_html="".join(family_cards)

multi_rows="".join(
  f'<tr><td><code>{esc(repo)}</code></td><td>{cnt}</td></tr>' for repo,cnt in multi_sorted)

HTML = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>DeepSWE — The Scenario Catalog</title>
<style>
:root{{--bg:#0d1117;--panel:#161b22;--panel2:#1c2230;--border:#2d333b;--fg:#e6edf3;
--muted:#9aa5b1;--accent:#58a6ff;--accent2:#7ee787;--warn:#f0883e;
--mono:'SF Mono',ui-monospace,'JetBrains Mono',Menlo,monospace;
--sans:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.6;font-size:16px}}
a{{color:var(--accent);text-decoration:none}}a:hover{{text-decoration:underline}}
code{{font-family:var(--mono);font-size:.85em;background:#1f2630;padding:.12em .4em;border-radius:4px;color:#c9d6e3}}
h1,h2,h3{{line-height:1.25;font-weight:650}}
h2{{font-size:1.7rem;margin:0 0 .8rem;padding-bottom:.4rem;border-bottom:1px solid var(--border)}}
h3{{font-size:1.18rem;margin:1.8rem 0 .5rem;color:#fff}}
.wrap{{display:flex;max-width:1320px;margin:0 auto}}
nav{{position:sticky;top:0;align-self:flex-start;height:100vh;overflow-y:auto;width:240px;flex:0 0 240px;
padding:28px 18px;border-right:1px solid var(--border);font-size:14px}}
nav .brand{{font-weight:750;font-size:1.15rem;letter-spacing:.3px;margin-bottom:2px;color:#fff}}
nav .brand span{{color:var(--accent)}}
nav .tag{{color:var(--muted);font-size:12px;margin-bottom:22px}}
nav a{{display:block;color:var(--muted);padding:5px 10px;border-radius:6px;border-left:2px solid transparent}}
nav a:hover{{color:var(--fg);background:var(--panel);text-decoration:none}}
nav a.active{{color:var(--accent);border-left-color:var(--accent);background:var(--panel)}}
main{{flex:1;min-width:0;padding:40px 52px 120px}}
section{{margin-bottom:56px;scroll-margin-top:20px}}
.lead{{font-size:1.12rem;color:#c9d6e3;max-width:70ch}}
.hero h1{{font-size:2.6rem;margin:0 0 6px;letter-spacing:-.5px}}
.hero .sub{{color:var(--muted);font-size:1.05rem}}
.pill{{display:inline-block;font-size:11px;font-family:var(--mono);background:var(--panel2);
border:1px solid var(--border);border-radius:20px;padding:3px 11px;margin:2px 4px 2px 0;color:var(--muted)}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:24px 0}}
.stat{{background:linear-gradient(160deg,var(--panel),var(--panel2));border:1px solid var(--border);border-radius:12px;padding:18px 16px}}
.stat-num{{font-size:2rem;font-weight:750;color:#fff;font-family:var(--mono)}}
.stat-label{{color:var(--muted);font-size:13px;margin-top:2px}}
.stat-sub{{color:#6e7781;font-size:11px;margin-top:3px}}
.card{{background:var(--panel);border:1px solid var(--border);border-radius:12px;padding:22px 24px;margin:18px 0}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.grid2 .card{{margin:0}}
@media(max-width:980px){{.grid2{{grid-template-columns:1fr}}nav{{display:none}}main{{padding:24px}}}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{text-align:left;padding:8px 12px;border-bottom:1px solid var(--border)}}
th{{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.5px}}
.bars{{margin:6px 0}}
.bar-row{{display:flex;align-items:center;gap:12px;margin:7px 0}}
.bar-label{{width:104px;font-size:13px;color:#c9d6e3;text-align:right;flex:0 0 104px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.bar-label.cap{{text-transform:none}}
.bar-track{{flex:1;height:15px;background:#0a0e14;border-radius:8px;overflow:hidden}}
.bar-fill{{height:100%;border-radius:8px;min-width:2px}}
.bar-val{{width:32px;font-size:12px;color:var(--muted);font-family:var(--mono);text-align:right}}
.chip{{display:inline-block;font-size:11px;font-family:var(--mono);background:#1f2630;border:1px solid var(--border);
border-radius:5px;padding:1px 7px;margin:2px 4px 2px 0;color:#9fb6cc}}
.fam{{background:var(--panel);border:1px solid var(--border);border-radius:12px;padding:18px 20px;margin:14px 0}}
.fam-h{{display:flex;justify-content:space-between;align-items:baseline}}
.fam-n{{font-weight:700;font-size:1.05rem;color:#fff}}
.fam-c{{font-family:var(--mono);font-size:12px;color:var(--accent)}}
.fam-tags{{margin:8px 0 6px}}
.fam p{{margin:6px 0 0;color:#c9d6e3;font-size:14.5px}}
/* catalog */
.ctl{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:14px 0}}
.ctl input[type=search]{{background:#0a0e14;border:1px solid var(--border);color:var(--fg);border-radius:8px;
padding:9px 12px;font-size:14px;min-width:260px;flex:1}}
.ctl select{{background:#0a0e14;border:1px solid var(--border);color:var(--fg);border-radius:8px;padding:9px 10px;font-size:13px}}
.count{{color:var(--muted);font-size:13px;font-family:var(--mono)}}
#cat-table{{width:100%}}
#cat-table th{{cursor:pointer;user-select:none;position:sticky;top:0;background:var(--bg);z-index:1}}
#cat-table th.sorted::after{{content:" ▾";color:var(--accent)}}
#cat-table th.asc::after{{content:" ▴";color:var(--accent)}}
.row-main{{cursor:pointer}}
.row-main:hover{{background:var(--panel)}}
.row-main td{{vertical-align:top}}
.t-title{{font-weight:600;color:#fff}}
.t-one{{color:var(--muted);font-size:12.5px;margin-top:2px}}
.lang-dot{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:baseline}}
.badge{{font-family:var(--mono);font-size:11px;padding:1px 7px;border-radius:5px;border:1px solid var(--border)}}
.d-moderate{{color:#7ee787;border-color:#2c4733}} .d-involved{{color:#58a6ff;border-color:#234058}}
.d-intricate{{color:#f0883e;border-color:#5c3a1e}}
.detail td{{background:#0a0e14;padding:0}}
.detail-in{{padding:16px 20px;border-left:2px solid var(--accent)}}
.detail-in h4{{margin:0 0 4px;font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:var(--muted)}}
.detail-in p{{margin:0 0 14px;color:#d6e0ea;font-size:14px;max-width:80ch}}
.detail-meta{{display:flex;flex-wrap:wrap;gap:18px;margin-top:6px;font-size:13px;color:var(--muted)}}
.detail-meta b{{color:#fff;font-family:var(--mono)}}
.mono{{font-family:var(--mono)}}
.foot{{color:#6e7781;font-size:13px;border-top:1px solid var(--border);padding-top:18px;margin-top:30px}}
.tnum{{font-family:var(--mono);font-size:13px}}
.approx{{color:#6e7781}}
</style></head>
<body><div class="wrap">
<nav>
  <div class="brand">Deep<span>SWE</span></div>
  <div class="tag">Scenario Catalog · 113 challenges</div>
  {nav_html}
</nav>
<main>

<section id="overview" class="hero">
  <h1>The DeepSWE Scenario Catalog</h1>
  <div class="sub">A deep, holistic tour of every challenge the benchmark tests against — what each
  task asks an agent to build, how it is verified, and how the 113 tasks distribute across
  languages, domains, and behaviors.</div>
  <div style="margin-top:14px">
    <span class="pill">113 tasks</span><span class="pill">{len(repos)} real OSS projects</span>
    <span class="pill">5 languages</span><span class="pill">~{total_tests:,} hidden tests</span>
    <span class="pill">Harbor format · Modal verifier</span>
  </div>
  <div class="stats">
    {stat(N,"behavior-verified tasks")}
    {stat(len(repos),"distinct source repos")}
    {stat("5","programming languages")}
    {stat(f"{total_tests:,}","hidden test cases","sum of per-task new-test suites")}
    {stat(int(statistics.median(eff)),"median tests / task",f"max {max(eff)}")}
    {stat(int(statistics.median(sol)),"median ref-solution LOC","lines added; max {0}".format(max(sol)))}
    {stat(int(statistics.median(words)),"median instruction words","detailed natural-language specs")}
    {stat(f"{diffs['intricate']}","'intricate' tasks","multi-rule, many edge cases")}
  </div>
  <p class="lead">DeepSWE is a set of <b>113 real software-engineering tasks</b> drawn from
  {len(repos)} open-source projects. Each task hands the agent a working repository and a precise
  natural-language specification of a feature or fix to implement, then grades the result against a
  hidden test suite that the agent never sees. This page catalogs that set: the projects, the
  behaviors exercised, the verification model, and a searchable index of all 113 scenarios.</p>
</section>

<section id="how">
  <h2>How a DeepSWE challenge works</h2>
  <p class="lead">Every task follows the same anatomy. The agent is dropped into a real codebase at a
  fixed commit and must implement a specified change; an automated verifier then runs a two-phase
  test suite to decide pass/fail.</p>
  <div class="grid2">
    <div class="card">
      <h3 style="margin-top:0">Task anatomy</h3>
      <p style="color:#c9d6e3;font-size:14.5px">Each task ships as a Harbor-format directory:</p>
      <ul style="color:#c9d6e3;font-size:14.5px;margin:0;padding-left:20px">
        <li><code>instruction.md</code> — the full problem statement handed to the agent
            (median <b>{int(statistics.median(words))} words</b>; up to {max(words)}).</li>
        <li><code>task.toml</code> — metadata + budgets: a <b>90-minute</b> agent wall-clock and a
            <b>30-minute</b> verifier budget, 2 CPU / 8 GB, internet disabled.</li>
        <li><code>tests/</code> — the hidden <code>test.patch</code> + runner the agent is graded on.</li>
        <li><code>solution/</code> — a reference solution (median <b>{int(statistics.median(sol))}
            lines added</b>) used to author the task, withheld from the agent.</li>
        <li><code>environment/</code> — the pinned container image for an air-gapped sandbox.</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="margin-top:0">The verification model</h3>
      <p style="color:#c9d6e3;font-size:14.5px">Grading uses a <b>base + new</b> test split:</p>
      <ul style="color:#c9d6e3;font-size:14.5px;margin:0;padding-left:20px">
        <li><b>Base tests</b> — the project's existing suite, which must still pass (no regressions).</li>
        <li><b>New tests</b> — added by the task author to verify the requested behavior. These are
            the bar the agent must clear and are <em>never</em> revealed to it.</li>
        <li>A task passes only when <b>both</b> phases are green. Across the suite the new-test phase
            adds <b>~{total_tests:,}</b> assertions (median <b>{int(statistics.median(eff))}</b> per
            task, ranging {min(eff)}–{max(eff)}).</li>
        <li>Tasks are <b>behavior-verified</b>: the spec describes <em>what</em> to build; many valid
            implementations pass, so the grader rewards observable behavior, not a diff match.</li>
      </ul>
    </div>
  </div>
</section>

<section id="shape">
  <h2>The shape of the suite</h2>
  <p class="lead">The 113 tasks are deliberately broad — five languages, three change types, and a long
  tail of one-off projects — so a model can't specialize to a single stack or pattern.</p>
  <div class="grid2">
    <div class="card"><h3 style="margin-top:0">By language</h3>{lang_chart}
      <p style="color:var(--muted);font-size:13px;margin-bottom:0">TypeScript, Python and Go are near-evenly
      weighted ({langs['typescript']}/{langs['python']}/{langs['go']}); Rust and JavaScript form a smaller tail.</p></div>
    <div class="card"><h3 style="margin-top:0">By change type</h3>{cat_chart}
      <p style="color:var(--muted);font-size:13px;margin-bottom:0">The suite is overwhelmingly
      <b>feature work</b> ({cats['feature_request']}/{N}) — net-new capability against a real codebase —
      with a few targeted enhancements and bug fixes.</p></div>
  </div>
</section>

<section id="languages">
  <h2>Languages &amp; ecosystems</h2>
  <p class="lead">Each language pulls in its own ecosystem of libraries and frameworks. The tasks touch
  parsers, web frameworks, ORMs, game-state libraries, CLIs, interpreters, and more.</p>
  <div class="card">
  <table><thead><tr><th>Language</th><th>Tasks</th><th>Representative projects</th></tr></thead><tbody>
  {"".join(
    f'<tr><td><span class="lang-dot" style="background:{LANG_COLOR[l]}"></span>{LANG_LABEL[l]}</td>'
    f'<td class="tnum">{c}</td><td style="font-size:13px;color:var(--muted)">'
    + ", ".join(sorted({r["repo"].split("/")[-1] for r in rows if r["lang"]==l}))[:160] + "…</td></tr>"
    for l,c in langs.most_common())}
  </tbody></table>
  </div>
</section>

<section id="themes">
  <h2>Behavior themes</h2>
  <p class="lead">Each task was tagged with the behaviors it exercises (from a fixed vocabulary of 24).
  The distribution shows where the benchmark concentrates: data shaping, state management, error
  handling, and parsing lead — reflecting how much of real SWE work is precise data and control flow.</p>
  <div class="card">{theme_chart}</div>
</section>

<section id="difficulty">
  <h2>Difficulty &amp; verification depth</h2>
  <div class="grid2">
    <div class="card"><h3 style="margin-top:0">Spec complexity</h3>{diff_chart}
    <p style="color:var(--muted);font-size:13px;margin-bottom:0">A qualitative read of each
    instruction's interacting rules and edge cases. <b>{diffs['intricate']}</b> tasks are
    <em>intricate</em> (large config matrices, ordering rules, many error paths);
    <b>{diffs['involved']}</b> involved; <b>{diffs['moderate']}</b> moderate.</p></div>
    <div class="card"><h3 style="margin-top:0">Hidden-test suite size</h3>{hist_chart}
    <p style="color:var(--muted);font-size:13px;margin-bottom:0">Tasks vary from a handful of focused
    assertions to <b>{max(eff)}</b>. {buck.get("61–120",0)+buck.get("121+",0)} tasks carry 60+ hidden
    tests — these demand broad, systematic coverage to pass.</p></div>
  </div>
</section>

<section id="repos">
  <h2>Source projects</h2>
  <p class="lead">Tasks come from <b>{len(repos)} distinct open-source repositories</b>. Most contribute a
  single task; a handful supply several, each a different feature in the same codebase — testing whether
  an agent can work repeatedly within one project's conventions.</p>
  <div class="card">
    <h3 style="margin-top:0">Projects contributing more than one task</h3>
    <table><thead><tr><th>Repository</th><th>Tasks</th></tr></thead><tbody>{multi_rows}</tbody></table>
    <p style="color:var(--muted);font-size:13px;margin-bottom:0">The remaining
    {len(repos)-len(multi)} projects contribute one task each.</p>
  </div>
</section>

<section id="families">
  <h2>What the benchmark exercises</h2>
  <p class="lead">Grouping the behavior tags into families shows the kinds of engineering the suite
  rewards. (Families overlap — a task can belong to several.)</p>
  {family_html}
</section>

<section id="catalog">
  <h2>Full catalog — all 113 challenges</h2>
  <p class="lead">Search and filter every scenario. Click a row to expand the full description of what
  the agent must build and what the hidden tests check.</p>
  <div class="ctl">
    <input type="search" id="q" placeholder="Search title, project, domain, behavior…">
    <select id="f-lang"><option value="">All languages</option>
      {"".join(f'<option value="{l}">{LANG_LABEL[l]} ({c})</option>' for l,c in langs.most_common())}</select>
    <select id="f-theme"><option value="">All behaviors</option>
      {"".join(f'<option value="{esc(t)}">{esc(t)} ({c})</option>' for t,c in themes.most_common())}</select>
    <select id="f-diff"><option value="">Any difficulty</option>
      {"".join(f'<option value="{d}">{d} ({diffs[d]})</option>' for d in DIFF_ORDER)}</select>
    <span class="count" id="count"></span>
  </div>
  <table id="cat-table"><thead><tr>
    <th data-k="title">Challenge</th><th data-k="repo">Project</th><th data-k="lang">Lang</th>
    <th data-k="diff">Difficulty</th><th data-k="tests" style="text-align:right">Tests</th>
  </tr></thead><tbody id="cat-body"></tbody></table>
</section>

<section id="notes">
  <h2>Notes &amp; method</h2>
  <div class="card" style="font-size:14px;color:#c9d6e3">
    <p><b>How this catalog was built.</b> Per-task facts (project, language, change type, instruction
    length, reference-solution size) come from each task's <code>manifest.json</code> /
    <code>task.toml</code>. Every <code>instruction.md</code> was read in full to summarize what the
    task asks for, what its hidden tests verify, its technical domain, and its behavior tags. Hidden
    new-test suite sizes are measured from each task's <code>test.patch</code> by the framework-aware
    parser used in our run analysis.</p>
    <p><b>On test counts.</b> "Tests" is the size of each task's hidden <em>new</em>-test suite. For
    most tasks this is the exact count of new assertions parsed from the verifier output; for a small
    number (where the suite is graded by exit code, or where a build failure prevented a clean count)
    it is an estimate from the number of added test functions, shown in muted text and marked
    <span class="approx">≈</span>. Two Go/JS tasks use sub-test patterns we don't count granularly and
    show "—". Difficulty is a qualitative read of each instruction's interacting rules, not a measured
    quantity.</p>
    <p><b>Scope.</b> This is a descriptive map of the <em>benchmark itself</em> — it says nothing about
    any model's score. For a per-model measurement against this same task set, see the companion
    <a href="https://entrpi.github.io/misc/deep-swe-minimax-m3/">MiniMax-M3 on DeepSWE</a> results report.</p>
    <p style="color:#6e7781;margin-bottom:0">Upstream: <a href="https://deepswe.datacurve.ai/blog#results">deepswe.datacurve.ai</a>.</p>
  </div>
  <div class="foot">Generated locally from the task corpus · {N} tasks · {len(repos)} repositories ·
  ~{total_tests:,} hidden tests catalogued.</div>
</section>

</main></div>
<script>
const DATA={DATA_JSON};
const LANGC={json.dumps(LANG_COLOR)};
const LANGL={json.dumps(LANG_LABEL)};
const body=document.getElementById('cat-body');
const q=document.getElementById('q'),fl=document.getElementById('f-lang'),
ft=document.getElementById('f-theme'),fd=document.getElementById('f-diff'),
cnt=document.getElementById('count');
let sortK='title',sortAsc=true,open=new Set();
function esc(s){{return (s||'').replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));}}
function rowHTML(d){{
  const dot=`<span class="lang-dot" style="background:${{LANGC[d.lang]||'#888'}}"></span>`;
  const tnum = d.tests==null?'—':(d.approx?`<span class="approx">≈${{d.tests}}</span>`:d.tests);
  let h=`<tr class="row-main" data-id="${{d.id}}">`+
    `<td><div class="t-title">${{esc(d.title)}}</div><div class="t-one">${{esc(d.one)}}</div></td>`+
    `<td style="font-size:12.5px;color:#9aa5b1"><code>${{esc(d.repo)}}</code></td>`+
    `<td style="white-space:nowrap">${{dot}}${{LANGL[d.lang]||d.lang}}</td>`+
    `<td><span class="badge d-${{d.diff}}">${{d.diff}}</span></td>`+
    `<td class="tnum" style="text-align:right">${{tnum}}</td></tr>`;
  if(open.has(d.id)){{
    const tags=d.tags.map(t=>`<span class="chip">${{esc(t)}}</span>`).join('');
    h+=`<tr class="detail"><td colspan="5"><div class="detail-in">`+
      `<h4>What the agent must build</h4><p>${{esc(d.build)}}</p>`+
      `<h4>What the hidden tests verify</h4><p>${{esc(d.verifies)}}</p>`+
      `<div class="fam-tags">${{tags}}</div>`+
      `<div class="detail-meta"><span>Domain: <b>${{esc(d.domain)}}</b></span>`+
      `<span>Change type: <b>${{esc(d.cat)}}</b></span>`+
      `<span>Hidden tests: <b>${{d.tests==null?'—':(d.approx?'≈'+d.tests:d.tests)}}</b></span>`+
      `<span>Ref solution: <b>${{d.sol}}</b> lines / <b>${{d.solf}}</b> files</span>`+
      `<span>Spec length: <b>${{d.words}}</b> words</span>`+
      `<span class="mono"><a href="https://github.com/${{esc(d.repo)}}" target="_blank">${{esc(d.id)}}</a></span></div>`+
      `</div></td></tr>`;
  }}
  return h;
}}
function render(){{
  const term=q.value.toLowerCase().trim(), L=fl.value, T=ft.value, D=fd.value;
  let list=DATA.filter(d=>{{
    if(L&&d.lang!==L)return false; if(D&&d.diff!==D)return false;
    if(T&&!d.tags.includes(T))return false;
    if(term){{const blob=(d.title+' '+d.repo+' '+d.domain+' '+d.one+' '+d.build+' '+d.verifies+' '+d.tags.join(' ')).toLowerCase();
      if(!blob.includes(term))return false;}}
    return true;
  }});
  list.sort((a,b)=>{{let x=a[sortK],y=b[sortK];
    if(sortK==='tests'){{x=x==null?-1:x;y=y==null?-1:y;}}
    if(typeof x==='string'){{x=x.toLowerCase();y=(y||'').toLowerCase();}}
    return (x<y?-1:x>y?1:0)*(sortAsc?1:-1);}});
  body.innerHTML=list.map(rowHTML).join('');
  cnt.textContent=list.length+' / '+DATA.length+' shown';
  document.querySelectorAll('.row-main').forEach(r=>r.onclick=()=>{{
    const id=r.dataset.id; open.has(id)?open.delete(id):open.add(id); render();}});
  document.querySelectorAll('#cat-table th').forEach(th=>{{
    th.classList.toggle('sorted',th.dataset.k===sortK&&!sortAsc);
    th.classList.toggle('asc',th.dataset.k===sortK&&sortAsc);}});
}}
document.querySelectorAll('#cat-table th').forEach(th=>th.onclick=()=>{{
  const k=th.dataset.k; if(k===sortK)sortAsc=!sortAsc; else{{sortK=k;sortAsc=true;}} render();}});
[q,fl,ft,fd].forEach(e=>e.addEventListener('input',render));
render();
// scrollspy
const secs=[...document.querySelectorAll('section')],links=[...document.querySelectorAll('nav a')];
const obs=new IntersectionObserver(es=>{{es.forEach(e=>{{if(e.isIntersecting){{
  links.forEach(l=>l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id));}}}});}},
  {{rootMargin:'-20% 0px -70% 0px'}});
secs.forEach(s=>obs.observe(s));
</script>
</body></html>"""

OUT.write_text(HTML)
print(f"wrote {OUT}  ({len(HTML):,} bytes)")
