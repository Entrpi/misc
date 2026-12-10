# Eidetic Engine (`ee`) architecture review

A holistic end-to-end review of [Eidetic Engine (`ee`)](https://github.com/Dicklesworthstone/eidetic_engine_cli) at `main` rev `48c1c7515` (`v0.19.0 + 742 commits`, 6 December 2026). It covers `ee`'s meaning and founding vision, its role inside the [Agent Flywheel](https://agent-flywheel.com/presentation) ecosystem (Bottleneck #3: *"Solved problems get solved again"* + Sheet 15 negative-evidence ledgers), complete feature and math atlas, 3-plane current state, cross-lab health scorecard, architecture and fault lines, codebase anatomy, coupling and inert code, commit velocity and ADR eras, Franken-stack supply chain, 32 verified findings, claims vs. code reality, 6 subsystem dossiers, an optimal 9-crate + 2-plugin rearchitecture blueprint, and a 4-wave execution roadmap.

Published page: **<https://entrpi.github.io/misc/eidetic-engine-review/>**

## What's here

- **`index.html`**: self-contained single-file HTML report (inline CSS, SVG, and JS; zero external asset pipeline; dark/light mode toggle and print stylesheet).
- **`roadmap/`**: the issue plan, which replaces the report's four-wave roadmap. It lists every issue to file to bring `ee` to 10/10:
  146 issues under 10 tracking issues and one umbrella issue, in 9 waves. Page at
  [`/eidetic-engine-review/roadmap/`](https://entrpi.github.io/misc/eidetic-engine-review/roadmap/); see [`roadmap/README.md`](roadmap/README.md).
- **`deep-review-2/`**: a second review at `57dafe1d5` (8 December 2026), made blind to this one and to the issue
  plan, so the two can be compared. It has a report, a plan in 6 stages (also as `PLAN.md`) and 22 interface
  mockups joined into one [clickable prototype](https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/mockups/prototype.html). Page at
  [`/eidetic-engine-review/deep-review-2/`](https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/);
  see [`deep-review-2/README.md`](deep-review-2/README.md).

## How it was made

Twelve independent cross-lab reviews (6× Claude Sonnet 5.5 High + 6× GPT-6.2 Sol High/Ultrafast across six verticals) combined with direct read-only source forensics over `src/`, `tests/`, `Cargo.lock`, `docs/adr/`, `.beads/issues.jsonl`, `web/`, and the 29 sheets of `agent-flywheel.com/presentation`. No local builds or tests were run (respecting the repo's local Cargo tripwire); verification observations reflect direct code inspection, static manifest/schema checks, and recorded verification evidence at `48c1c7515`.

This page is a snapshot. `ee` moves very fast (~68 commits/day average in 2026), so check findings against current `main` before acting on them.
