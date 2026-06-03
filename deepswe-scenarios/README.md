# DeepSWE Scenario Catalog

A deep, **descriptive** tour of the [DeepSWE](https://deepswe.datacurve.ai/blog#results)
benchmark — the *set of scenarios* it tests against, not any model's score on it.

Published page: **<https://entrpi.github.io/misc/deepswe-scenarios/>**

## What's here

- **`index.html`** — self-contained report (inline CSS, inline charts, embedded data
  island). Covers all 113 tasks:
  - how a challenge is structured (instruction / budgets / base+new test split / verifier)
  - breakdowns by language, change type, behavior theme, difficulty, and hidden-test-suite size
  - the source projects (91 repos) and the behavior families the suite exercises
  - a searchable, filterable, sortable index of every challenge — each row expands to the
    full "what the agent must build" + "what the hidden tests verify"
- **`data/catalog_full.json`** — the merged per-task dataset the page is built from
  (manifest metadata + measured test-suite/solution sizes + a read of every `instruction.md`).
- **`gen_catalog_report.py`** — the generator, for provenance. It reads from the DeepSWE task
  corpus (not included here), so it is reference-only in this repo; `data/catalog_full.json` is
  the frozen snapshot it consumed.

## How it was built

Per-task facts come from each task's `manifest.json` / `task.toml`. Every `instruction.md`
was read in full to summarize what the task asks for, what its hidden tests verify, its
technical domain, and its behavior tags. Hidden new-test suite sizes are measured from each
task's `test.patch`.

## Companion

For a per-model measurement against this same 113-task set, see
[`/deep-swe-minimax-m3/`](https://entrpi.github.io/misc/deep-swe-minimax-m3/).
