# Rune architecture review

An end-to-end review of [Rune](https://github.com/anomalyco/rune), Anomaly's Rust GPU UI
framework, at `dev` rev `1571ad57` (7 November 2026). It covers Rune's purpose, current state,
architecture, each of 22 subsystems, platform coverage, cross-cutting risks and the engineering
system. It ends with a target architecture, 20 ranked recommendations and a phased roadmap.

Published page: **<https://entrpi.github.io/misc/rune-review/>**

## What's here

- **`index.html`**: self-contained page (inline CSS, SVG and JS, with three screenshots
  embedded as JPEG data URIs). Fonts load from Google Fonts. It follows the viewer's light or
  dark setting.

## How it was made

A workflow of 52 agents read the docs, research notes, crates and scripts. A skeptic re-checked
each issue claim against the code: 300 claims, 225 confirmed, 75 partly confirmed, none refuted.
Four architects and a cross-lab second opinion proposed changes, and a judge ranked them. The
test results come from one run of `cargo test -p rune -p rune-kit --features rune-kit/markdown`
at that rev and its parent. The performance numbers come from Rune's own research notes; they
were not measured again for this review.

This page is a snapshot. Rune moves fast, so check the findings against the current `dev`
before you act on them.
