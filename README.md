# misc

Odds and ends — standalone reports, sharable artifacts, and one-off documents
that don't belong inside a project repo but benefit from a stable URL.

Once GitHub Pages is enabled on this repo (Settings → Pages → branch `main` →
`/(root)`), every file is reachable at:

```
https://entrpi.github.io/misc/<path>
```

## Layout

One subdirectory per topic. Inside each topic, files are date-tagged when they
represent a snapshot of work that's expected to move on.

- `ds4/` — reports and notes related to the [ds4](https://github.com/antirez/ds4)
  inference engine and the [Entrpi/ds4](https://github.com/Entrpi/ds4) fork.
- `deep-swe-minimax-m3/` — independent pass@1 measurement of MiniMax-M3 on the
  [DeepSWE](https://deepswe.datacurve.ai/blog#results) benchmark via mini-swe-agent.
  Results page at
  [`/deep-swe-minimax-m3/`](https://entrpi.github.io/misc/deep-swe-minimax-m3/).
- `deepswe-scenarios/` — descriptive catalog of the DeepSWE benchmark *itself*: all 113
  tasks summarized, with breakdowns by language, behavior, project, and hidden-test-suite
  size, plus a searchable per-task index. Page at
  [`/deepswe-scenarios/`](https://entrpi.github.io/misc/deepswe-scenarios/).
- `star-race/` — star growth of the 10 most-starred GitHub repos on Star History, measured
  from each repo's 10th, 100th or 1,000th star, with REA highlighted. Page at
  [`/star-race/`](https://entrpi.github.io/misc/star-race/).
- `rune-review/` — verified end-to-end architecture review of the
  [Rune](https://github.com/anomalyco/rune) Rust GPU UI framework at `dev` rev `1571ad57`, with a
  ranked plan for a better system. Page at
  [`/rune-review/`](https://entrpi.github.io/misc/rune-review/).
- `rune-plan/` — a proposed plan to bring Rune to 10/10 in each area the review scored: 748
  items in 16 themes over five phases, searchable by theme, phase and area. Page at
  [`/rune-plan/`](https://entrpi.github.io/misc/rune-plan/).
- `home-network-audit/` — a build plan for auditing every device on a home and lab network:
  an always-on whole-home sensor, a bench tier for single devices, and a scorecard that ends
  as a firewall allowlist. Page at
  [`/home-network-audit/`](https://entrpi.github.io/misc/home-network-audit/).
- `eidetic-engine-review/` — holistic end-to-end review and optimal rearchitecture blueprint
  for [Eidetic Engine (`ee`)](https://github.com/Dicklesworthstone/eidetic_engine_cli) at
  `main` rev `48c1c7515` (`v0.19.0 + 742`), including how it fits inside the
  [Agent Flywheel](https://agent-flywheel.com/presentation) ecosystem. Page at
  [`/eidetic-engine-review/`](https://entrpi.github.io/misc/eidetic-engine-review/).
- `eidetic-engine-review/roadmap/` — the issue plan to bring `ee` to 10/10 in each area the review scored: 146
  issues under 10 tracking issues and one umbrella issue, in 9 waves, with owner decisions, measurement gates and a
  filing pace the maintainer sets. Page at
  [`/eidetic-engine-review/roadmap/`](https://entrpi.github.io/misc/eidetic-engine-review/roadmap/).
- `eidetic-engine-review/deep-review-2/` — a second, blind review of `ee` at `main` rev `57dafe1d5`, made without
  reading the first: scores on the bar and 14 core areas, an optimal-system design, a plan in 6 stages, and 22
  interface mockups joined into one [clickable prototype](https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/mockups/prototype.html). Page at
  [`/eidetic-engine-review/deep-review-2/`](https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/).

## Conventions

- Self-contained HTML preferred (inline CSS + inline SVG) so files render
  correctly on any static host without an asset pipeline.
- No build step. What lives in the repo is what gets served.
- Date-tagged file names (`*_YYYY-MM-DD.html`) for snapshot reports; un-dated
  names for living documents.
- Don't commit anything that wouldn't be fine on the public internet.
