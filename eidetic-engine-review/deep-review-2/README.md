# ee, seen whole: a blind second review

A second deep review of [Eidetic Engine (`ee`)](https://github.com/Dicklesworthstone/eidetic_engine_cli) at upstream
`main` `57dafe1d5` (8 December 2026). It was made without reading the [first review](../), its
[issue plan](../roadmap/) or the issues filed from it, so the two can be compared.

Published page: **<https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/>**

Clickable prototype of the console design: **<https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/mockups/prototype.html>**

## What's here

Every page is self-contained: it loads no other file, so it also works offline.

- **`index.html`**: the report. 22 sections, 11 charts and 35 live screens. "Open full screen" opens a screen in a
  viewer on the same page, where its theme and variant can be changed.
- **`PLAN.md`**: the plan in Markdown, without the scores and charts: 6 stages, 102 items and 27 owner decisions.
  Each item says what, where, why, when it is done and how to check it. It is generated from the same data as the
  report, so the two agree.
- **[`mockups/prototype.html`](https://entrpi.github.io/misc/eidetic-engine-review/deep-review-2/mockups/prototype.html)**: the 22 screens joined into one clickable console. Each screen's rail, rows, handles,
  tabs, sheet buttons and keys lead to the screen and state that shows what they name. Thirteen guided journeys walk
  the design's eleven moments, a first run and a returning owner, as one day's story. It is a prototype of the
  screens, not of `ee`: nothing is written anywhere.
- **`mockups/index.html`**: the gallery of all 22 screens and their 131 states.
- **`mockups/Mxx-*.html`**: each screen on its own. Each takes `?theme=light|dark` and `?variant=NAME`.

## What it covers

- The project's meaning, purpose, state, architecture, features and roadmap.
- A score for the current state on the 9 lines of the bar and on 14 core areas of responsibility.
- An optimal-system design.
- A unified interface system, with 22 high-fidelity mockups.
- A plan in 6 stages, with each score predicted after each stage.
- The decisions left to the owners.

## How it was kept blind

No agent read the first review, its issue plan, the issues filed from it, or the author's notes. The tool calls were
audited for this. Committed repository material was in scope.

## How it was made

| What | Who |
|---|---|
| Running the review: its workflows, and dispatching the other models | Claude Opus 5.5 |
| Reading the code | 16 slice readers, 2 outside researchers and 16 gap answers (Claude Opus 5.5) |
| System model | Claude Fable 5.2 |
| Errata, walkthrough, merged scorecard and first drafts of the report's sections | Opus |
| Independent claim checks | Gemini 4 Neon |
| Scoring the current state | three scorers, Fable, GPT-6.2 Astra and Neon, who never saw each other's scores |
| First design draft, sealed before the others | Fable |
| Blind peer drafts | Astra, Neon and Opus |
| Critique of 34 named splits | Astra, Neon and Opus |
| Interface second opinions | Kimi K3.1 |
| Synthesis and revisions v2 to v4.1 | Fable |
| Panel judges | Neon, Astra and Opus |
| Advisers | GPT-6.2 Sol and Kimi |
| Mockups | Opus |
| Mockup reviews | Fable, with second opinions from Kimi and Neon |
| Extracting the 72 report claims | Claude Sonnet 5.5 |
| Re-check of 72 report claims | Neon: 54 confirmed, 12 corrected, 6 resolved, none refuted |
| Prototype link rules (1,400) and 13 journeys | Opus |
| Prototype cohesion critique and interface review | Fable |

Each claim in the report carries a grade that says how it was checked. Its evidence tags cite the repository at
`57dafe1d5` by path and line, and the review's working records (the design, the scores, the reviews and the errata)
by file name. The working records are not published here.

## Open dissent

Astra returned REVISE at every round. Each round's blocking findings were resolved, and new ones appeared at a finer
grain. Its last three findings are Stage 2 contract details. Version 4.1 folds them in as must-resolve requirements,
but Astra has not re-checked them. Neon and Opus accepted with changes at version 2.

## Status

This page is a snapshot. `ee` moves fast, so re-check each citation at current `main` before acting on it.
