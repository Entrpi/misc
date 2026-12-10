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

## Landed since posting

Re-checked at upstream main `da9ae2a83` on 10 December 2026, 86 commits after the first batch was filed. The plan below is still the text pinned at `48c1c7515`; this note says what has changed upstream since. Everything here is from reading the code at that commit unless it says a check was run. No Rust was compiled and `ee` was not run. v0.20.0, released on 10 December (UTC) from `c20ba90dd`, contains every change named here except `0da0e3590`.

Addressed by `00c5e0d40` ("security: enforce minisign release trust roots (#96)"):

- **VER-03** (#96), the release trust root and the default when no verifier is present. Decided: the minisign epoch2 key, and refusal by default. The decision is recorded in `docs/security/release-signing.md`. v0.20.0 is the first release cut under it: it has a `.minisig` for every archive and provenance file, for the manifest and for `SHA256SUMS`. Still open: the release bead `.7` names Sigstore bundles in its acceptance text.
- **VER-04**, installers never verified the `.minisig` signatures. Both installers now check them against the pinned key and refuse a missing or invalid signature, and these are the installers attached to v0.20.0. The outcome table the item asked for has no exit codes.
- **VER-05**, `install.ps1 -RequireProvenance` never fetched provenance. It now fetches and validates it, and v0.20.0 ships a provenance file with a `.minisig` for each target. The parity check is a static one, not the Rust test the item asked for.
- **VER-06**, `install.ps1` trusted signatures from `refs/heads/main`. The only keyless identity left in either installer is the exact v0.13.0 tag.
- **VER-07**, the last-resort fallback installed v0.13.0 over a newer `ee`. Resolved differently: the maintainer removed the automatic fallback altogether, so fresh machines refuse too.

The commit says its Rust contract tests, native Windows and a live release smoke were not run.

Partly addressed:

- **GRC-06**, the trust class of `ee remember` from a named agent. `57dafe1d5` stores it as `agent_assertion` and keeps anonymous writes as `human_explicit`. ADR 0009 is unchanged and does not record the choice yet.
- **SRC-13**, `ee cache prewarm --apply` ignored the configured store paths. `d692fe236` fixes the paths. The read can still pass its byte cap by up to one chunk.
- **CLI-03**, output cursors read the generation of the default store. `d692fe236` makes them follow `[storage].database_path`. Reads through `--database` and `--global` are still not covered.
- **VER-19**, the upgrade log's zstd entry. `f746c5d7f` adds an entry that states the caps. The older entry still records the higher versions as applied.
- **SRC-10**, the L2 pack cache is bypassed on every default `ee pack`. `119d0f9e7` stops passing the default database path as if it were explicit, one of the changes option A proposed. A default call still bypasses the cache: it has no explicit reference time, it uses hybrid search, and it persists the pack. After v0.20.0, `0da0e3590` builds speculative pre-assembly on the cache (bd-ynwt9, now closed).

Green again, with the cause unchanged:

- **VER-12** (#92), the README invariant gate. The merge `5efd8c725` resynced 35 anchors, and the check exits 0 (run). The rule is unchanged: one blank line at the top of README turns all 45 entries red (run on a copy).
- **VER-13** (#93), the spawn-isolation classifier. `d692fe236` cleared the false red on the convergence script by another route than proposed. The other half is open: a script that sets only `XDG_DATA_HOME` still passes (run).

Nothing above will be filed as written; an item that is filed later is first cut down to what is left. #91 has the current status of the filed ones.

## Status

This page is a snapshot. `ee` moves fast, so re-check each citation at current `main` before acting on it.
