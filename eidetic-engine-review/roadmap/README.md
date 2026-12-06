# `ee` to 10/10: the issue plan

Every GitHub issue to file to bring [Eidetic Engine (`ee`)](https://github.com/Dicklesworthstone/eidetic_engine_cli)
to 10 out of 10 in each category the [review](../) scored. It has 146 issues under 10 tracking issues and one
umbrella issue, in 9 waves, with 57 owner decisions, 29 measurement gates and 43 references to work that the
maintainer's own tracker already owns. It is pinned to `main` at `48c1c7515` (6 December 2026). Each issue says what
is wrong or missing, where it is (with permalinks to that commit), why it matters, how to reproduce or check it, a
suggested direction, when it is done and how to verify it.

Published page: **<https://entrpi.github.io/misc/eidetic-engine-review/roadmap/>**

The roadmap is posted for the maintainer as
[Dicklesworthstone/eidetic_engine_cli#91](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/91).
The first batch of five is filed: VER-12 as [#92](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/92), VER-13 as [#93](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/93), VER-15 as
[#94](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/94), VER-01 as [#95](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/95) and VER-03 as [#96](https://github.com/Dicklesworthstone/eidetic_engine_cli/issues/96). Each was checked again at upstream
main `8428d8932` before filing, and the issue text on this page is the text that was filed. The rest
follow in small batches, paced by the maintainer's response.

## What's here

- **`index.html`**: a self-contained page (inline CSS and JS) that also works offline. It shows the score path by
  wave with ranges, the waves, and the tracking issues. Its explorer filters every issue by category, severity, kind,
  wave, theme and filing batch. It also lists the owner decisions, the measurement gates, the tracked work and the
  review record. It has light and dark themes.
- **`ROADMAP.md`**: the same plan in Markdown, without the issue bodies.
- **`charts/`**: the three charts the roadmap issue shows, each in a light and a dark version: each area's score
  by wave with ranges, issues per wave by severity, and the largest source files.

## How it was made

Claude agents wrote each issue from the review and re-read every cited line at `48c1c7515`. Gemini 4 Neon, from
another lab, re-checked all 702 citations. It refuted none, corrected 35 line ranges, and proposed 76 other
corrections: 74 were applied, and 2 were declined because the source showed otherwise. A five-model panel from four
other labs (GPT-6.2 Astra, GPT-6.2 Sol, Kimi K3.1, Muse Wonder Full and Gemini 4 Neon) reviewed the plan against the
code, and Fable 5.2 ruled on every point. Neon then re-checked the 31 bodies that were new or rewritten after the
ruling, and its corrections were applied. Nothing was compiled or run, because the repository forbids local cargo
builds. Every claim comes from reading the source.

The score path ends near 8.8, not 10. The panel rejected an earlier forecast of 10 on every line as circular. 10
stays the target, and each line names the evidence it still needs.

## Status

This page is a snapshot. `ee` moves fast, so re-check each citation at current `main` before acting on it.
