# Rune to ten: a proposed plan

A proposed plan to bring [Rune](https://github.com/anomalyco/rune), Anomaly's Rust GPU UI
framework, to 10 out of 10 in each of the ten areas the [architecture review](../rune-review/)
scored. It has 748 items in 16 themes over five phases, planned against `dev` at `a9da7e3e`
(8 November 2026). Each item says what it fixes, where, why it matters, what would help, when it
is done and how to check it.

Published page: **<https://entrpi.github.io/misc/rune-plan/>**

The roadmap is posted for the maintainers as [anomalyco/rune#267](https://github.com/anomalyco/rune/issues/267).

## What's here

- **`index.html`**: self-contained page (inline CSS and JS). Fonts load from Google Fonts. It
  follows the viewer's light or dark setting, and every item can be searched and filtered by
  theme, milestone, priority and area.

## How it was made

The review and this plan took about 20 hours and about 250 agents. Opus 5.5 agents planned, wrote
and judged every item, and gpt-6-astra, from another lab, checked their claims against the code.
In all they processed about 1.9 billion tokens, most of it cached context. There was significant
human review and intervention throughout.

## Status

Phase 0's fixes are filed upstream as anomalyco/rune#260, #261, #263 and #264, each with ready
commits on [Entrpi/rune](https://github.com/Entrpi/rune). The items that set targets or policy
are left to the maintainers as proposals.

This page is a snapshot and a proposal, not the maintainers' plan. Every code link points at
`a9da7e3e`, and Rune moves fast, so check an item against the current `dev` before you act on it.
