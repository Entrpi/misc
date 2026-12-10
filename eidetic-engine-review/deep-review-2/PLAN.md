# ee, seen whole: the plan

The plan from the second, blind review of [ee](https://github.com/Dicklesworthstone/eidetic_engine_cli) at upstream `57dafe1d5` (8 December 2026), in Markdown. The [report](index.html) shows the same plan with its scores, charts and screens ([the plan](index.html#plan), [the score path](index.html#score-path), [the decisions](index.html#decisions)). This file is generated from the same data, so the two agree. Corrections found after the review are marked under the item they correct, with their date, and what changed upstream since `57dafe1d5` is in the report's [state section](index.html#state-since).

**The aim.** The ultimate coordinating memory is one local ledger of what is believed, what was offered to whom, and what happened next: a person corrects a lesson once, every agent can find what applies to its work now and check the evidence, and every surface, for people and agents alike, is a projection of that ledger that never claims more than its records prove.

**How to read an item.** Each item says what to do, where (paths and lines at `57dafe1d5`), why, when it is done and how to check it. Re-check its citations at current `main` before acting on it: ee moves fast. Codes in brackets point into the report: `C01` to `C21` are claims it re-checked and corrected ([what was verified](index.html#verified)); `cA`, `cN` and `cO` mark a point first raised by one of the three critiques the design answered, and a model's name marks a point raised by that reviewer ([method](index.html#method)); `A01` to `A14` are the core areas it scores ([areas](index.html#areas)); `I-` codes are the owners' intents it found in force ([intents](index.html#roadmap-intents)); and `OD-` codes are the owner decisions listed at the end.

## Stages

- [S1 · Tell the truth and remove the first-hour cliffs](#s1) (21 items)
- [S2 · Accountable delivery and the instruments](#s2) (25 items)
- [S3 · One fast kernel, a useful CLI, and the paired pilot](#s3) (16 items)
- [S4 · See and steer](#s4) (13 items)
- [S5 · Many hands](#s5) (15 items)
- [S6 · Prove the defaults and qualify 1.0](#s6) (12 items)
- [Owner decisions](#owner-decisions) (27)

<a id="s1"></a>
## S1 · Tell the truth and remove the first-hour cliffs

The tree says what it does. The documented loop works as written. What every session receives at start is small, screened and recorded. One exact commit has a verdict. A tested release candidate exists; publishing it is the owners' act.

**Done when the stage:**

- One exact commit has a recorded verdict, with every known red named by test identity and owned.
- The README loop, `init`, and a hook-driven session started in a subdirectory work as written, shown by executed tests.
- The fixtures show 0 files outside declared roots, 0 unscreened injection surfaces, 0 top-class rows gained by omission, 0 approvals recorded by an agent on its own proposal, and 0 approvals applied that the independence check did not record, in either application transaction.
- A tested release candidate exists in two cuts. Cut 1a: items 1.1, 1.3, 1.4, 1.6, 1.7, 1.9 to 1.12, 1.16, 1.17 and 1.20. Cut 1b: items 1.2, 1.5, 1.8, 1.13, 1.18 and 1.21. Items 1.14, 1.15 and 1.19 are not release prerequisites. Publication of each cut waits for the owners (OD-01, OD-02), and the session-start default of cut 1b for OD-13.

<a id="item-1.1"></a>
### 1.1 A verdict for the candidate commit, with the known reds named by identity

- **Where:** `scripts/rch_verify.sh:51` (`--treeish`); the proof-broker ledger the script already keeps at `.ee/derived/rch/proof_broker_ledger.json`, an ignored path (`:301`). No new ref: a notes ref waits for OD-09
- **Why:** 57 commits have no compile verdict and none since v0.19.0 has a test tally (C02)
- **Done when:** One commit has rows for check, clippy and every test target, each with its toolchain, lock closure, gate version and platform. Each known red is named by test identity with an owner: the four tests that read `.beads/` (their local mirrors are the gate of record), the stale pin test (C20), the lib baseline
- **Check:** Read the ledger back; re-run one row
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction
- **Correction (10 December 2026):** "Their local mirrors are the gate of record" is too strong. Of the four tests that read `.beads/`, `swarm_schema_lifecycle` has no local mirror; the bridge mirror, `scripts/bridge-staleness.sh`, is advisory and always exits 0; and `check-fleet-identifier-census.py` is a ratchet that matches the Rust guard's zero-findings rule only while its baseline is empty. So each known red's row should name the local check that gives its verdict and say whether that check applies the test's own pass rule (upstream issue #94).

<a id="item-1.2"></a>
### 1.2 The locally runnable gates run before every push

- **Where:** `scripts/check-*.py`; the stages enumerated from `scripts/verify.sh`; one install script for the pre-push check
- **Why:** Two cheap reds sat unseen for days (S13)
- **Done when:** The set is green, and each gate goes red on a seeded fault
- **Check:** Break each gate's subject once
- **Areas:** A13 Engineering, verification and delivery

<a id="item-1.3"></a>
### 1.3 The documented loop works, and a preview says it is a preview

- **Where:** `README.md:93-113`; `src/cli/mod.rs:45444` (`persist_pack: !args.read_only && !args.explain_gaps`), `:53976` (rank resolution); the Markdown renderer in `src/pack/mod.rs`
- **Why:** The README passes `--read-only` and then grades a ledger that was never written; display numbers are not ledger ranks (C07)
- **Done when:** The Markdown renderer prints the rank the ledger stored, and the delivered text prints the existing pack id and a grade command that works verbatim; the README no longer grades a `--read-only` pack, and `--read-only` output says it is a preview that cannot be graded. No flag is renamed and no alias is added before OD-08; the compact handle arrives with the delivery record (item 2.4)
- **Check:** A doc-example runner over the README, the agent docs and the skills: 0 failures on the core loop
- **Areas:** A04 Context delivery, A08 Agent contract and integration, A05 Learning, curation and maintenance

<a id="item-1.4"></a>
### 1.4 Hooks leave no residue and find the workspace

- **Where:** `src/hooks/installer.rs:2722-2727` (state); `src/cli/mod.rs:791-800`; `src/config/workspace.rs:1198-1214`
- **Why:** Hooks create `.ee/hook-state` wherever a harness runs, and a session started in a subdirectory exits 10 inside the hook (C04)
- **Done when:** Hook state lives under the user state root; the hook resolves the workspace from the harness's project root; walk-up needs a store; in an unenrolled directory the hook exits within 5 ms and writes nothing. The install location does not move yet: hooks migrate once, to project-local native hooks, at item 2.8
- **Check:** Scripted sessions in an unrelated and a nested directory: 0 files outside declared roots, 1 firing per event
- **Areas:** A01 Capture and ingestion, A08 Agent contract and integration

<a id="item-1.5"></a>
### 1.5 Session start offers a pointer of at most 200 tokens, and what the two automatic moments offered is recorded

- **Where:** `src/hooks/installer.rs:3022-3023` (budgets of 1,200 and 1,600 tokens), `:2851-2867` (the invocation recorder every hook surface shares) and `:3082-3083` (session start prints through a buffer and records `emitted` with its byte count on the next line; pre-edit recall does the same at `:2906-2907`); the pre-edit budgets at `:2875-2880`; `src/core/orient.rs`; `ee delivery last`
- **Why:** The hook records that it emitted and how many bytes, but not what (C19), and nothing shows that a 1,200-token budget helps (C21). The pre-edit hook injects up to 400 tokens with the same gap (opus)
- **Done when:** The existing invocation record, which each hook surface writes, gains the session id, the revision ids, the rendered digest and the byte count, with no body, for session start and for pre-edit recall; `ee delivery last` prints it. The hook flushes its output and records `emitted` only after the flush has returned; a flush that fails records `emit_failed` with no byte count, and the record carries a recorder version from this fix on. Both pinned scripts record `emitted` before any flush, so an older record says only that the script reached that line. Both automatic moments stay on as the two named exceptions to V12 (section 2.5): session start as a pointer of at most 200 tokens, pre-edit recall at today's 400 tokens. The record has a named successor: item 2.2 imports it once as compact legacy occurrences and removes its writer. The release note states both (OD-13)
- **Check:** Run a session with one edit; compare the ids with the injected text at both moments. Run each hook with its output closed: the record reads `emit_failed`, and the same run on the unfixed order reads `emitted`
- **Areas:** A04 Context delivery, A07 Traceability and explanation, A12 Evaluation and proof of value

<a id="item-1.6"></a>
### 1.6 Every injection surface is screened and framed, as an interim screen on the read path

- **Where:** `src/core/orient.rs`; `src/core/primer.rs:396-399`; `src/core/recall.rs`; the filter at `src/core/context.rs:4110-4116`
- **Why:** Session start, pre-edit recall, `orient --fast` and `primer` skip the instruction filter that `pack` already runs at read time (C03)
- **Done when:** No instruction-like memory and no unframed text reaches any of the four surfaces. The screen is an interim exception to I-12: its added p95 is measured, and item 3.17 replaces it with a classification stored at write
- **Check:** A canary test over the four surfaces: 0 leaks; a timing sample of the added cost
- **Areas:** A06 Trust, safety and privacy, A04 Context delivery

<a id="item-1.7"></a>
### 1.7 Authority is no longer gained by omission, by one source, or by deciding one's own proposal

- **Where:** `src/core/memory.rs:945-960`; `src/mcp.rs:469-486` (validate and apply are two tools); `src/core/jsonl_import.rs:3069-3158`; `src/mesh/team.rs:5738-5741`; the review transitions in `src/core/curate.rs`: `:6079-6088` (validate records the approval and the reviewer), `:7230-7241` (review accept); the two application transactions: the curation transaction at `:15745`, with its create-derived and consolidate-absorb branches at `:15796` and `:15806`, and the decision writer at `src/core/decide_atomic.rs:271-288`, which a conflict resolution takes from `src/core/curate.rs:6757`; the statements in `src/db/mod.rs` they write through: `update_curation_candidate_review` at `:34107`, `mark_curation_candidate_applied` at `:34245` and `insert_curation_candidate` at `:33981`; the diagnostic writer at `src/cli/mod.rs:37221, 37269`
- **Why:** A manual write with no agent name gets the top class (C05); six helpful outcomes from one source promote a memory; imports accept a bare `agent_validated` (C14); an agent can record its own approval over MCP, and that approval is on the row before any apply runs (system-model section 9.4; astra, checked here); a conflict resolution is applied in a second transaction, and a diagnostic command can insert a row that is already approved (astra, checked here)
- **Done when:** New anonymous manual writes are `agent_assertion`, subclass unattributed, and rate limited; hooks and MCP set the agent; promotion needs distinct sources; imports and inbound stubs are capped. Every new candidate records the actor that created it and its route. The independence check is one function. It runs inside the transaction that records a decision, before every transition into an approving state, and again on the recorded decision inside each of the two application transactions, before the first effect: the curation transaction and the decision writer's (section 2.7). The three statements hold it: the review update writes an approving state, and the applied mark is set, only for a caller that holds the check's result, and the insert refuses `approved` and `applied`. The diagnostic writer can create neither. It refuses an agent-attributed decision on that agent's own proposal or on a proposal with no recorded proposer, and any decision with no named actor: the silent `ee` reviewer goes. A refusal leaves the candidate row and its approving audit history unchanged and appends one audit row for the refused attempt. Item 2.21 replaces this narrow guard with the principal-based rule. Existing rows are not touched
- **Check:** The test runs once for each candidate family: one the curation transaction applies, and one conflict resolution the decision writer applies. An agent proposes, then tries to approve over MCP and over the CLI: each call is refused, the candidate row is identical field by field, its audit history holds no approval, and apply refuses. Two fixture rows from before the guard are not applied, one approved by `ee` and one with no recorded proposer that an agent tries to apply: the source memories and the candidate are unchanged, and the audit history gains the refusal and nothing else. An independent reviewer approves and the apply succeeds. The diagnostic command refuses an approving state, and a row set to `approved` with no recorded decision is not applied. Two controls must fail: the version 2 placement (a guard on apply only) at the unchanged-row assertion, and the revision 3 placement (no check in the decision writer) at the conflict case. A property test over the write, import and decision paths; a trust census of a hook-driven store
- **Areas:** A06 Trust, safety and privacy, A05 Learning, curation and maintenance
- **Correction (10 December 2026):** The commit this plan is pinned at, `57dafe1d5`, made named agents' writes `agent_assertion` and deliberately kept anonymous manual writes at `human_explicit` ("Anonymous manual capture ... retain their current semantics"). The first sentence of Done when is therefore a proposal against a recent owner choice, for the owners to decide (OD-06), not work left undone.

<a id="item-1.8"></a>
### 1.8 Standing tells the truth

- **Where:** `src/db/mod.rs:32690-32724`; `src/core/bayes.rs:69-73`; `src/core/outcome.rs:369`
- **Why:** A helpful outcome writes 0.75 over a default 0.80 while printing an increase (C06)
- **Done when:** A helpful outcome never lowers stored confidence; the reported change equals the stored change; `stale` and `outdated` pass the burst defence
- **Check:** Two property tests
- **Areas:** A05 Learning, curation and maintenance

<a id="item-1.9"></a>
### 1.9 No empty success

- **Where:** `src/core/context.rs:4341-4393`
- **Why:** On slot back-off a pack returns empty with `success: true` and is still stored (C08)
- **Done when:** Back-off is a typed refusal with a retry hint and stores nothing; the slot is taken before retrieval
- **Check:** A contention test with 5 packs
- **Areas:** A04 Context delivery, A09 Runtime, operations and performance

<a id="item-1.10"></a>
### 1.10 No code runs on a read

- **Where:** `src/core/swarm_next_action.rs:78-82, 1989, 2026-2035`
- **Why:** The read-only `swarm work-packet` runs a script from the inspected workspace (C13)
- **Done when:** The read-only collector starts no process. The retry script runs only from an operation declared as executing, and only when operator configuration names it
- **Check:** An exec census over every operation declared read-only: 0 processes started
- **Areas:** A06 Trust, safety and privacy, A10 Coordination and sharing

<a id="item-1.11"></a>
### 1.11 A real write lock on every platform

- **Where:** `src/db/mod.rs:988-1001` (the non-Unix branch opens the lock file and returns); `fs4` at `Cargo.toml:126`
- **Why:** On Windows, a published target, one-shot writers are not serialized at all (checked here)
- **Done when:** The non-Unix branch takes an exclusive lock; the README says which platforms have an executed contention test
- **Check:** A 16-writer test per platform: 0 lost and 0 duplicate writes. Unverified platforms are labelled so
- **Areas:** A02 Knowledge store and durability, A09 Runtime, operations and performance

<a id="item-1.12"></a>
### 1.12 `ee update` verifies the release root or refuses

- **Where:** `src/models/release.rs:463-476, 1005-1080`; `src/core/install.rs:389, 1530`; the minisign check in `install.sh:1258`
- **Why:** The in-binary update reports whether a signature is present and checks only the checksum (C15)
- **Done when:** A forged artifact fails closed; where verification is not built yet, `ee update` refuses and names the installer
- **Check:** A forged-artifact test on both paths
- **Areas:** A06 Trust, safety and privacy, A13 Engineering, verification and delivery

<a id="item-1.13"></a>
### 1.13 Names and explanations mean what they say

- **Where:** `src/core/why.rs:3346-3350`; `src/core/effect.rs:1505-1508`; `src/mcp.rs:197-202`; `README.md:2358-2363`; `AGENTS.md:405-415`
- **Why:** The 14 drifts of system-model section 2.6, such as a `why` score the ranker does not use
- **Done when:** The `why` drift is closed, not tracked: `why` reports the components the ranker used. Each other drift is closed, or tracked with an owner
- **Check:** Re-run the drift list
- **Areas:** A07 Traceability and explanation, A08 Agent contract and integration, A14 Governance and product direction

<a id="item-1.14"></a>
### 1.14 A generated command catalog

- **Where:** `src/output/mod.rs:15398`
- **Why:** 27 real commands are missing from the hand-kept manifest (S08)
- **Done when:** The generated set equals the parsed set
- **Check:** A diff gate
- **Areas:** A08 Agent contract and integration

<a id="item-1.15"></a>
### 1.15 The verdict comes first for people, and errors carry their recovery

- **Where:** `src/output/mod.rs:6620-6690` (the human status renderer that exists); the human error renderer
- **Why:** `status` leads with no verdict and human errors drop the recovery list (S14)
- **Done when:** `ee status` leads with one verdict and the top repair; human errors list recovery with its risk and approval mark
- **Check:** A field-parity test and goldens from real output
- **Areas:** A11 Human experience and steering, A09 Runtime, operations and performance

<a id="item-1.16"></a>
### 1.16 A first run with no surprise

- **Where:** `src/core/init.rs:790-830, 812`
- **Why:** `init` can refuse beside existing guidance and writes no ignore rule, so the private store can be committed
- **Done when:** `init` works beside existing guidance, writes no guidance file, and writes `.ee/.gitignore` containing `*`
- **Check:** A scripted clean-repository walkthrough; `git status` shows no `.ee` entry
- **Areas:** A08 Agent contract and integration, A02 Knowledge store and durability

<a id="item-1.17"></a>
### 1.17 Gates that can fail

- **Where:** `scripts/eval_regression.sh:58-62`; `tests/e2e_swarm_contention_recovery.rs:766-774`; `tests/install_workflows.rs:1008-1012`; `scripts/real_shape_corpus/probe.py`
- **Why:** One gate rejects an improvement, one integrity check passes on a malformed schema, one pin test is stale, and the v2 grader was never run (C01, C16, C17, C20)
- **Done when:** Each gate fails when its subject is broken, or leaves the green set; the integrity check opens a fresh store and a migrated fixture with stock `sqlite3` and fails on any stderr output; the v2 grader has run and its manifest is committed
- **Check:** A red fixture per gate
- **Areas:** A12 Evaluation and proof of value, A13 Engineering, verification and delivery, A02 Knowledge store and durability

<a id="item-1.18"></a>
### 1.18 Say what does not travel

- **Where:** `src/mesh/team.rs:5693-5698`; `ee team status`
- **Why:** Team replication is create-only, silently (C12)
- **Done when:** A change to a shared memory returns a degraded code that says peers will not receive it
- **Check:** A two-store test
- **Areas:** A10 Coordination and sharing

<a id="item-1.19"></a>
### 1.19 Profile the 20 slowest store tests

- **Where:** `tests/`; the migration entry at `src/db/mod.rs:12311`
- **Why:** Store tests cost 30 to 112 s each, and three drafts assumed the cause
- **Done when:** A committed profile splits the time into migrations, model load, lock retries and the rest
- **Check:** The profile itself
- **Areas:** A13 Engineering, verification and delivery

<a id="item-1.20"></a>
### 1.20 A tested release candidate, by channel

- **Where:** `Cargo.toml:27` (licence); `Cargo.toml:37-63` (`build.rs` is missing from `include`, checked here); `.github/workflows/release.yml:328-334` (the binary recipe builds `--bin ee` from a checkout); a release recipe
- **Why:** The newest release is 792 commits behind the reviewed tree. The licence mismatch touches every channel; the missing `build.rs` blocks the source-package channel only
- **Done when:** Licence metadata reconciled (OD-01). A verdict at one exact commit covers compile, clippy, the test tally by identity, the canary of item 1.6 and the stock-SQLite open check of item 1.17. The release note lists each breaking change (the class of anonymous writes, the session-start budget, the screening of pre-edit recall, the hook state location, and that a curation decision now needs a named actor) and sends users to the installer. The candidate is cut in two so that the first release is smaller (astra): cut 1a closes the live safety and integrity defects and carries what a candidate needs to be verified and built; cut 1b carries the changes of default, of stored arithmetic and of selection, each with its own release-note line. Each authorised channel has its own install witness; `build.rs` is packaged, with a source-package witness, only if that channel is authorised. Publishing is a separate act (OD-02)
- **Check:** Install the candidate on a clean machine through each authorised channel
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction

<a id="item-1.21"></a>
### 1.21 The contradiction guard is fed real freshness

- **Where:** `src/pack/mod.rs:2488-2506` (the adapter passes negative selection rank); `src/core/contradiction_guard.rs:70-163`
- **Why:** ADR 0058 decides between two memories on the wrong input (checked here)
- **Done when:** The adapter passes the revision's known-since time; on an exact tie both sides are returned as quoted evidence and neither as guidance
- **Check:** A seeded contradiction pair, selected in both orders
- **Areas:** A04 Context delivery, A05 Learning, curation and maintenance

**Measurement gates in S1.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Failing test identities at the candidate commit, per target and feature set | The first full run records the set. A new identity is a red even when the count is flat | What the known-red set is |
| Share of slow store-test time spent replaying migrations (top 20 tests) | More than 50% | Whether the store template is built in Stage 2 |
| Files created outside declared roots in a hook-driven session | 0 | Stage 1 exit |
| Doc-example pass rate on the core loop | 100% | Stage 1 exit |
| Wall time of the pre-push gate set | p95 of the first 30 runs, times 1.5, becomes its budget | Which gates stay before the push |
| Added p95 of the interim read-path screen on `orient`, `recall --path` and `primer` | At most 5 ms each | Whether the screen stays until item 3.17 or the stored classification is pulled forward |

**Targets in S1.**

- Pre-push gate set: 40 s (+10 s).
- A verdict on the first line of `ee status` in 100% of states (no tolerance).
- Session-start pointer: at most 200 tokens (no tolerance).

<a id="s2"></a>
## S2 · Accountable delivery and the instruments

Every delivery is an identified occurrence for a named principal and session, with a receipt written before its bytes leave and revisions that cannot change under it. One correction is made through the CLI with its reach in view. One approval rule holds on every route. Every landed tip has a verdict, and the plan says whether it came before or after the landing. Whether ee finds the right memory is a measured fact.

**Done when the stage:**

- One executed round trip: an agent requests a pack, grades one item by the full handle printed in it, and a person opens the exact revision and the strongest transfer fact for that session.
- One executed correction through the CLI: the reach of the old revision is shown, each session's next delivery uses the new one, and the earlier receipt is unchanged.
- The approval matrix has 0 divergent cells across routes and 0 self-decision routes.
- Every landed tip in a two-week window has a verdict, tip-verified or covered. The share of each, the share that had one before landing, and the lag from landing to verdict in the busiest hour are reported.
- The retrieval evaluation and the scale harness have committed raw samples at S, M and L.
- The pilot track, if OD-03 funds it, has committed its rescue rate, loss rate, correlation and cost with the joint sizing. It blocks no item in this stage.

<a id="item-2.1"></a>
### 2.1 Principals and sessions as typed entities

- **Where:** The `agents` table (`src/db/mod.rs:3893`) and the CASS `sessions` table (`:4211`); a migration after V135
- **Why:** Both tables exist, but nothing joins an authenticated principal, a session and a delivery (cA)
- **Done when:** Rows written through hooks, MCP and the CLI have 0 null authors; 'everything from session X' is one query
- **Check:** A null-count query after a hook-driven day
- **Areas:** A06 Trust, safety and privacy, A07 Traceability and explanation, A02 Knowledge store and durability

<a id="item-2.2"></a>
### 2.2 The delivery record with its identities

- **Where:** `src/core/context.rs`; `src/pack/`; `docs/adr/0087-canonical-deterministic-response-contract.md:70-74, 123-131`
- **Why:** Pack records have no recipient, and a printed occurrence handle would enter the canonical hash unless replaced (cO)
- **Done when:** `orient`, `pack`, `recall`, `handoff` and expansion each record an occurrence; two sessions with one selection share a pack digest and have two delivery ids; a versioned selection digest sits beside ADR 0087's composite; the byte boundary is named per surface (CLI stdout, hook context string, MCP tool result, stream); the rendered digest verifies; the Stage 1 invocation records are imported once as compact legacy occurrences and their writer is removed; a record that says `emitted` and carries no recorder version predates the flush fix of item 1.5 and is imported as 'prepared, transfer not recorded'
- **Check:** A differential check per identity layer; a census that finds one delivery record format
- **Areas:** A04 Context delivery, A07 Traceability and explanation, A02 Knowledge store and durability

<a id="item-2.3"></a>
### 2.3 A receipt before release: the delivery commit protocol

- **Where:** The path a pack already takes: its record commits in the store before release and fails open at `src/core/context.rs:4789-4816`; the write-ahead settings at `src/db/mod.rs:2550-2553`; the gate's wait at `:660-663`; the writer gate a read-write open takes before any transaction, at `:1242-1249`
- **Why:** Recording after stdout loses the record of bytes that left; recording through the polled write gate costs the read path (C08); v1 promised exact text inside one 4 KiB record, which cannot hold a 4,000-token body (astra, sol); versions 1 to 3 kept the receipt in a spool beside the store, and three protocols for reading the two together each left a cut that no instant had (astra). Revision 4 then released a keyed request unrecorded when the writer was busy, and read the time of an offer off the receipt's position (astra, check of revision 4)
- **Done when:** A receipt is one store transaction that commits before the first payload byte: the delivery row with the occurrence footer's exact bytes, its items, each with its revision id and that revision's content digest, its alias under a unique index, its operation key, and the body once per stable-content digest. The rendered digest verifies over the stored body and footer with no renderer. An `offered` fact follows a successful adapter write, in a second transaction; a delivery with no transfer fact reads 'prepared, transfer not recorded'. Every transfer attempt, a retry's included, is a row that carries the store position of its own commit; an attempt of a delivery that holds a user-global item also records the global store position it observed after its write returned. No delivery fact is durable outside the store: there is no spool and no drain, so one read snapshot is a consistent cut. Each delivery row carries the store position its selection was read at and the position of its own commit. One monotonic deadline covers the whole invocation: the open, which takes the writer gate today, every retry, the receipt, the flush and the transfer record. Key resolution comes before any release. A request that carries an operation key returns its committed occurrence, or the typed conflict, from a read that takes no write lock; when it finds no receipt and cannot claim its key inside a write transaction by the deadline, it returns `store_write_busy`, retryable, with no context bytes, under either policy. Only an invocation in the best-effort record mode is released past the deadline, on a full disk or in a declared maintenance state: its payload carries `delivery_unrecorded`, or is withheld under the strict policy. That mode is the default of the two automatic hook moments served one-shot, an unkeyed caller may ask for it, and a request that combines it with a key is refused; every other request gets a typed reply with no context bytes. Bytes released without a fresh receipt pass an access check made after the wait, so a policy tightened meanwhile releases none of them. Each failure is counted in a file that is best-effort telemetry and is shown as 'at least'. The strict policy is offered only after its own tests: a failed sync releases 0 bytes, and a recovery that discards unsynced writes finds a receipt for every released payload. A preview writes nothing; a private delivery is immediate only and is never queued
- **Check:** Kill injection at each boundary; oversized bodies; concurrent identical retries; a failed and a partial adapter write; a receipt, a correction and a backup in every order of their steps, with a kill at each and with a long writer present, each store restored from a lossless archive compared with the source at the backup's recorded position; a control build that keeps receipts in a side file and drains them, which must fail that comparison; a replay after the footer format has changed, which must still match its digest; a full disk; a write detector in preview. With a writer holding the lock past every deadline: a lost reply retried under its key after the selection inputs changed, which must return the committed occurrence's id and its stored bytes; the same key with another request, which must return the conflict and 0 context bytes; a key with no committed receipt, which must return `store_write_busy` with 0 context bytes and no row, and commit one occurrence once the writer leaves; a policy tightened during the wait over a canary, of which a best-effort release and a retry each emit 0 bytes; a control build that releases a keyed request unrecorded, which must fail the first two. The same flush placed before and after a correction, with the transfer fact committed after it both times: the two records are equal, and neither counts as offered before the correction. Under the strict policy an injected sync failure, with 0 payload bytes, and a recovery with unsynced writes discarded, against a control build with the sync removed, which must lose a receipt. A burst of 16 requests timed over the whole invocation, one-shot and resident apart
- **Areas:** A04 Context delivery, A09 Runtime, operations and performance, A07 Traceability and explanation

<a id="item-2.4"></a>
### 2.4 Handles on every surface, and the reach query

- **Where:** `ee outcome`, `ee show`, `ee open`; a new `delivery.reach` read
- **Why:** Nothing answers 'who was offered the wrong thing' (gap G6)
- **Done when:** A handle has two printed forms. The short form, `<short id>.<item key>`, opens and shows: its short id is a two-character store tag, unique among the stores under one user state root and renewed with the lineage, and an alias of four or more characters that is allocated once per lineage, lengthens when taken and is never reassigned. The full form, `<delivery id>.<item key>`, carries the delivery's whole id and is the only form that grades; every delivered text prints it in its grading example. `ee outcome` given a short form writes nothing and returns `grading_needs_full_handle`; a full form whose delivery this store does not hold returns `handle_unknown_delivery`. A handle grades only a target this store can verify: the item row pins a revision id and its content digest, and where the pinned revision is absent or its digest is not the pinned one, as for an item a redacted backup transformed, `ee outcome` returns `handle_target_not_preserved` for a use report and for a review alike, writes nothing, and says what was not kept and how to grade the memory as it reads here; `ee show` then prints the compact record and 'original wording not kept', never the transformed wording as what was delivered. A use report is accepted only from the recipient session or principal, a review from any identified principal. A short form from another store, an unknown one and an expired one each return a typed result. Reach is one indexed query in one read snapshot: it names its lineage and store position and lists every delivery of a revision. Against a correction at position C it shows the strongest fact recorded by C: 'offered' only where a transfer fact committed below C, and 'prepared, transfer not recorded' where none did. Evidence recorded after C is listed apart and never added to those counts: a transfer fact committed above C reads 'offered, recorded after the correction; order not established', a retry's attempt reads 'sent again', and a receipt committed after C from a selection read before it keeps its own line. For a user-global revision reach names each store it queried with its lineage and position, says 'offered, observed before the correction' only where the attempt observed a global position below the correction's, and states its coverage as the stores queried
- **Check:** A round trip from text to outcome row; 0 wrong-item outcomes across regrouped sections, shells and cross-store packs; two stores under two state roots forced to the same tag, alias and item key, each with a delivery of a different revision to the same principal in the same harness session: the full handle of one given to the other writes no row, as a use report and as an accuracy review, and each lands on its own revision at home; the short form given to `ee outcome` in either store writes no row; a store copied file for file, with both copies then delivering; one old transcript replayed against three restores of one store, from archives at `--redaction none`, at the default `minimal` and at `standard`, where one delivered item's wording holds a canary that the secret pattern matches: each redacted archive is searched for the canary and for the digests of the withheld wording and of the withheld body, and holds 0; the delivery replays and matches its digest at `none` and reads 'replay unavailable' at the other two; a use report and an accuracy review through each old handle write a row on the original revision at `none`, write no row for a transformed item (`handle_target_not_preserved`, or `handle_unknown_delivery` where the level gave the delivery a new id), and still grade the untouched item at `minimal`; two control builds must fail, one that rebinds the old handle to the restored memory and one that archives the body. Reach run against a receipt and a correction committed in both orders, against both flush orders around a correction with the transfer fact committed after it, against a transfer fact committed before it, against a retry after it, and against a workspace receipt racing a user-global correction: 'offered' before the correction is claimed in 0 runs where the flush followed the correction's commit, and a control build that classifies by the receipt's position must fail
- **Areas:** A04 Context delivery, A05 Learning, curation and maintenance, A07 Traceability and explanation

<a id="item-2.5"></a>
### 2.5 Transfer facts, use facts and honest copy

- **Where:** The delivery record; every string in the CLI, docs and skills that says told, saw or read by
- **Why:** No harness confirms inclusion; five hook events exist and none is an acknowledgement (cO, cN). v1 let any agent outcome witness 'used', although `ignored` is an outcome (astra)
- **Done when:** The record holds prepared, offered and offer-failed; reported used, reported ignored, observed citation and review are separate facts, each with its source. One table maps each of the nine signals to the fact it witnesses (section 2.5), and every count and label in the product, the docs and the mockups is generated from it, so only `helpful` and `harmful` are ever counted as use. An absent fact is worded 'not recorded'. A hook's exit status is never read as a transfer fact: the installed command is wrapped so that it exits 0 on every path. The copy uses each word only at its witnessed level
- **Check:** A copy audit against each failure case of item 2.3 and each hook outcome (emitted, empty, duplicate, quiet, disabled, timeout, command error, invalid response, crash): 0 strings above their witness. A fixture delivery with one outcome of each of the nine signals: every count labelled 'used' reads 2. A memory with no recorded delivery reads 'no recorded delivery' with its coverage, never 'not offered'
- **Areas:** A07 Traceability and explanation, A11 Human experience and steering

<a id="item-2.6"></a>
### 2.6 The operation registry, core slice

- **Where:** `src/core/effect.rs`; `src/mcp.rs`; the `Command` enum at `src/cli/mod.rs:1123`
- **Why:** One engine has four option builders (gap C2)
- **Done when:** The seven loop verbs and `status` have 0 divergent cells across the CLI and MCP; each registered operation declares its effect, risk class and approval rule; MCP ships in the release build; the loop is described in 500 tokens or fewer
- **Check:** Generated conformance tests
- **Areas:** A08 Agent contract and integration

<a id="item-2.7"></a>
### 2.7 The egress projection with a typed renderer input

- **Where:** `src/policy/`; `src/output/streaming.rs:165`; a spike on `src/pack`
- **Why:** About 86 files implement their own redaction, and three of four read surfaces skipped screening (cN)
- **Done when:** Renderers on delivery surfaces accept only the projection's output type; the audience matrix has 0 forbidden cells
- **Check:** A compile-fail witness; the disclosure matrix
- **Areas:** A06 Trust, safety and privacy, A04 Context delivery

<a id="item-2.8"></a>
### 2.8 Native hooks, installed per workspace in one migration

- **Where:** `src/hooks/installer.rs:2712-3212` (inline Python) becomes `ee hook run <event>`; the default paths at `:1889-1894`
- **Why:** Hooks depend on `python3`, cannot be tested as product code, and install user-wide by default for Claude Code
- **Done when:** No interpreter dependency; a project-local install with the global entry removed in the same step, so each event fires once; a hook adds 100 ms or less at p95; the two automatic moments keep their Stage 1 defaults and caps, and each can be turned off without removing the hook; undo removes only what ee owns and keeps the user's later edits
- **Check:** A clean-machine walkthrough with a file-system diff
- **Areas:** A01 Capture and ingestion, A08 Agent contract and integration

<a id="item-2.9"></a>
### 2.9 Session intake by checkpoint

- **Where:** `src/hooks/installer.rs:2663-2691` (event mapping); `src/cass/import.rs`; one lease row per extraction job
- **Why:** `Stop` ends a response, not a conversation, so 'the session that just ended' is not knowable from it (cA)
- **Done when:** Two completed turns, a resume and an interrupted session give one session id, monotone progress, 0 duplicate evidence and 'end unknown' where needed. A delivered handle that appears in a later span of the same session is recorded as an observed citation. A journal entry is stored, never indexed, and reaches memory only through distill and curation (I-38)
- **Check:** The scripted four-case test; a journal entry that no search returns
- **Areas:** A01 Capture and ingestion

<a id="item-2.10"></a>
### 2.10 Operation keys and store lineage

- **Where:** The write path; `src/core/memory.rs:5846, 9536-9576` (the key check `remember` already makes); `src/core/backup.rs:3741` (side-path restore); `src/core/subscribe.rs:400` (numeric cursor)
- **Why:** `remember` recovers a lost reply by key inside the writer transaction; outcomes, decisions and deliveries do not, and a restored store can reach the same sequence number with different content (cA, sol)
- **Done when:** The `remember` contract is generalised: a retry with the same key returns the committed result, the same key with another request is a typed conflict, and re-emitting a delivery is a new transfer attempt checked against current access as read after any wait. Key resolution precedes every release: the lookup is a read that takes no write lock, a key is claimed only inside a write transaction, and a keyed request that can do neither by its deadline returns `store_write_busy` with no context bytes and never falls back to an unrecorded release; a request once sent under a key stays keyed through a fallback. A retry looks for its receipt and writes inside one store transaction, so two identical retries cannot produce a second occurrence; a restored store refuses a stale cursor, plan or key
- **Check:** A lost-reply test per operation class; two identical retries raced, which must return one occurrence id; a restore test; the busy-writer cases of item 2.3 for a delivery: a lost reply, a changed selection and the same key with a different request while the writer stays busy, and a policy tightened during the wait
- **Areas:** A02 Knowledge store and durability, A09 Runtime, operations and performance

<a id="item-2.11"></a>
### 2.11 A verdict for every landed tip, before the push where the lane allows

- **Where:** `scripts/rch_verify.sh:51, 127` (the 30-minute attempt ceiling); a pre-push check; the ledger of item 1.1
- **Why:** No rail compiles a commit before it lands (S13). 1,013 commits landed in the 31 days before the reviewed commit: a median of 21 a day, more than 100 on a tenth of days, 20 in the busiest hour (checked here), and rebase is forbidden (I-46)
- **Done when:** The unit is the tip tree of a push. The pre-push set is the local gates, a warm `check --all-targets` and the affected test targets; `clippy -D warnings` runs in the watcher until its warm time is measured inside the budget, and the full tally runs nightly (item 2.12). The watcher verifies the newest unverified tip when a worker is free: that tip is `tip-verified`, the tips landed since the last green run are `covered` by it, and after a red run the watcher bisects them and reports a verified transition: two adjacent tips, the earlier green and the later red in runs it made. It calls a tip the first red one only after a run on every tip between the last green run and that transition. A clean merge of verified tips is admitted, and an admitted merge counts as a verified parent for the next one, up to a chain of 8 admitted merges or one watcher cycle, whichever ends first; past that bound, and for a conflicted merge, a push needs a pre-push verdict on its own merged tree. Every landed tip gets one of the two verdicts, and the ledger says which, when, and whether it preceded the landing
- **Check:** A ledger query over a two-week window: each tip's verdict class and its lag from landing; a seeded semantic break in a clean merge, which the watcher must name; a seeded history that fails, is fixed and fails again inside one covered range, for which the watcher must report the transition it verified and must not call it the first red tip
- **Areas:** A13 Engineering, verification and delivery

<a id="item-2.12"></a>
### 2.12 The gate manifest

- **Where:** `scripts/verify.sh`; `scripts/verify-budget.toml`; `.github/workflows/ci-static.yml` (the only record of 8 gates)
- **Why:** Gates are described in prose and guarded by a 5,336-line test
- **Done when:** Every gate declares population, triggers, cost and a red fixture; the 8 gates are ported before any workflow file is retired; the manifest totals the compute of each gate set; a nightly run executes every test target and records the tally by identity
- **Check:** Gate selection on 10 sample diffs; a mutation probe per gate; one nightly tally
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction

<a id="item-2.13"></a>
### 2.13 Maintainer tooling leaves the product binary

- **Where:** `ee verify`, `ee proof`, build admission become a second binary in the same package, with their code under a module tree the product binary does not link
- **Why:** The development lane ships in the product (S13)
- **Done when:** The product binary lists 0 lane commands and links none of their code
- **Check:** A command inventory; a symbol census of the product binary
- **Areas:** A13 Engineering, verification and delivery, A08 Agent contract and integration

<a id="item-2.14"></a>
### 2.14 A store template for tests, if the profile earned it

- **Where:** `tests/` support; `src/db/mod.rs:12311`
- **Why:** Only if item 1.19 shows migrations are more than half of the time
- **Done when:** A store test's median is reported before and after; no speed is promised in advance
- **Check:** A per-test timing report
- **Areas:** A13 Engineering, verification and delivery

<a id="item-2.15"></a>
### 2.15 The retrieval evaluation

- **Where:** `src/eval/runner.rs:2324` (the runner already computes precision, recall, nDCG and MRR against expected ids); `tests/fixtures/eval/`; the maintainer binary
- **Why:** The runner measures relevance, but only against synthetic fixtures that declare their own answers (C01)
- **Done when:** 200 or more held-out queries labelled from real sessions by people or outcomes, split into a development set and an acceptance set that ranking work never reads; results at S, M and L with seeded history and raw rows, for `lexical_only` and `hybrid` apart, because a one-shot process serves the automatic moments in lexical mode (section 2.3); a floor against the lexical-only baseline as well as against its own first run; it gates ranking and packing changes
- **Check:** A rerun in 5 minutes
- **Areas:** A12 Evaluation and proof of value, A03 Retrieval, indexing and derived signals

<a id="item-2.16"></a>
### 2.16 The scale and fleet harness

- **Where:** `benches/`; the maintainer binary
- **Why:** The largest store with committed latency samples has 1,000 memories (C10)
- **Done when:** `status`, `orient`, `pack`, `recall` and `remember` are timed at three sizes, with one agent-year of history and with 16 agents. Cold, warm, lexical and hybrid are reported apart; corpus size and history vary separately; rows and bytes visited are counted as well as statements; refusals and timeouts stay in the denominator. Thirty samples are a smoke baseline; a qualification repeats the run
- **Check:** Committed samples with host, size, command and commit
- **Areas:** A09 Runtime, operations and performance, A12 Evaluation and proof of value

<a id="item-2.17"></a>
### 2.17 The baseline pilot (a parallel track that blocks no engineering item)

- **Where:** The maintainer binary; a task set from 3 or more repositories. Needs OD-03
- **Why:** Every plan sized its proof on 100 tasks, and v1 sized it for superiority alone, which is not the shipping rule (astra, sol)
- **Done when:** Three arms run on a pilot set with independent store state per arm; the rescue rate, the loss rate, the within-repository correlation and the cost per paired task are committed with the joint sizing of section 2.10, and so is each task's outcome in all three arms, because the sizing of the whole decision resamples those triples
- **Check:** One command reproduces it
- **Areas:** A12 Evaluation and proof of value

<a id="item-2.18"></a>
### 2.18 Safety gates

- **Where:** A canary matrix and an injection red-team in the manifest
- **Why:** The safety rules are implemented but unproven as properties (I-36)
- **Done when:** Populations are stated; canaries leak 0 times; pass rates are committed
- **Check:** Seeded canaries
- **Areas:** A06 Trust, safety and privacy

<a id="item-2.19"></a>
### 2.19 Governance made current

- **Where:** One thesis page; the rulings of OD-18; the compatibility policy (OD-08), ruled before the first alias ships; the retirement ledger (OD-05)
- **Why:** Thirteen contradictions in the rule text are open (system-model section 10.2)
- **Done when:** Each contradiction is put to the owners with a recommendation; only a ruling made is counted; ADR status is checked by a gate
- **Check:** Re-run the list
- **Areas:** A14 Governance and product direction

<a id="item-2.20"></a>
### 2.20 Every content edit is a revision on the existing chain, with exactly one current head

- **Where:** `memories` (`logical_id`, `superseded_at`: `src/db/mod.rs:5756, 11033`); the in-place update at `src/db/mod.rs:34224`; the append path at `src/core/memory.rs:14337`
- **Why:** Curation overwrites content and trust class under one id (checked here), so a receipt could verify its digest and still resolve to changed wording (sol). Moved here from Stage 3 so that it lands before the first receipt
- **Done when:** 0 in-place content or class updates. Every chain has exactly one current head, whatever its validity or tombstone state: a partial unique index gives at most one, and the append transaction with a census gives at least one. Each reference is declared pinned to a revision (delivery items, outcomes, seals) or chain-following (links, standing)
- **Check:** The constraint; a census of update statements and of head counts; head replacement with a forced rollback
- **Areas:** A02 Knowledge store and durability, A05 Learning, curation and maintenance

<a id="item-2.21"></a>
### 2.21 One approval rule in the core, on every route

- **Where:** The registry slice of item 2.6; the review transitions and the apply path in `src/core/curate.rs`, where item 1.7 put the narrow guard; `src/mcp.rs`; `src/serve.rs`
- **Why:** v1 let the answer depend on the transport: agents excluded in one section and admitted in another, a typed word in the terminal, and the self-approval test left to Stage 5 (astra, neon, sol)
- **Done when:** Each operation has one server-side rule for risk, who may decide, independence from the proposer, minimum assurance, taint, and what the approval digest binds: the operation, the base revisions, the effect and the audience. The rule gives one answer on the CLI, MCP, HTTP and the terminal. Quoted text stays quoted at every tier
- **Check:** A route by principal by assurance matrix with 0 divergent cells; a property test with 0 self-decision routes
- **Areas:** A06 Trust, safety and privacy, A08 Agent contract and integration, A05 Learning, curation and maintenance

<a id="item-2.22"></a>
### 2.22 `ee correct` in the terminal, minimal

- **Where:** `ee correct <memory>`; the append path of item 2.20; `delivery.reach`
- **Why:** The architecture's first benefit is one correction made once with its reach in view, and it needs no console (sol)
- **Done when:** A correction shows the old and new wording and the reach of the old revision as recorded so far, appends a revision under the rule of item 2.21, and each session's next delivery uses it; earlier receipts still show what they said. After it, reach shows the strongest fact recorded by the correction and lists later evidence apart, with the order of the bytes and the correction called not established wherever no record establishes it; for a user-global item it names each store and its position, and names the stores it did not reach
- **Check:** The worked scenario of section 5 through the CLI, with a workspace item and a user-global item; for each, a transfer recorded after the correction, which is listed apart with its order not established, and for the global item a workspace store that cannot be read, which is named as not covered
- **Areas:** A11 Human experience and steering, A05 Learning, curation and maintenance, A04 Context delivery

<a id="item-2.23"></a>
### 2.23 Failure-to-fix arcs

- **Where:** `src/hooks/installer.rs:2679` (the post-tool hook records failed Bash calls only); `error_fingerprints`; the intake of item 2.9
- **Why:** Error recall has no automatic writer outside CASS (gap C6), and UI-10, the personal evaluation and the A01 forecast all depend on arcs that v1 built in no stage (neon, astra)
- **Done when:** A later success of the same command in the same session is joined to its failure as one arc with both evidence spans; no arc crosses sessions or commands; each decoder family reports its hit rate
- **Check:** Scripted sessions with a fixed, an unfixed and an interleaved failure; the per-family report
- **Areas:** A01 Capture and ingestion, A12 Evaluation and proof of value

<a id="item-2.24"></a>
### 2.24 Backup covers the user state root; keys are re-keyed, never copied

- **Where:** `src/core/backup.rs:2134, 2161` (the `secret_rekeyed` policies), `:2451-2452, 5806` (the read snapshot a backup already takes), `:6185-6215, 8450-8456` (a redacting level gives memories new ids and rewrites saved pack items to them), `:20874-20879` (the recovery test claims exact replay for the unredacted archive only); the export redaction at `src/output/jsonl_export.rs:663-722`; the default level, `minimal`, at `src/cli/mod.rs:20569-20577`; the state-root inventory: store tag file, workspace registry, configuration, hook state, failure count
- **Why:** Hook state and configuration live outside the store, and v1 credited this to an item that did not build it (neon, astra). Revisions 2 and 3 also kept undrained receipts there, and a backup across the two sources could hold a state no instant had (astra). Revision 4 promised that a restored store equals its source and that an inherited handle lands on the same revision, which a redacted archive cannot do without keeping the text it was asked to withhold (astra, check of revision 4)
- **Done when:** A backup's cut is one read snapshot of the store, which holds every delivery fact; the archive records the lineage, the store position and its redaction level, and the delivery tables join the inventory backup classifies and redacts. Only an archive made at `--redaction none` restores a store equal to its source; the default level is `minimal`. At a redacting level a delivered item the level leaves unchanged is archived whole. A transformed item keeps permitted provenance only: its key, its delivery, its transfer facts and the memory it maps to; it is marked `original_unavailable`, and no digest of the withheld wording is kept. A delivery with a transformed item, or whose body or footer the level would change, is archived without its body, its footer and their digests, and its replay is marked unavailable. Delivery, principal and session ids follow the level's identifier rule. The state-root files are copied after the snapshot: none holds a delivery fact, and the failure count is append-only, so a line later than the snapshot is dropped at restore; it is best-effort telemetry, and a line with the snapshot's own timestamp is kept and the count read as 'at least'. The backup covers the declared inventory, the store tag file included, and excludes private keys; a restore gets a new lineage id and a new store tag, and re-keys or re-enrols mesh identity and credentials (I-37)
- **Check:** Backup and restore with a receipt and a correction committed in each order around the snapshot, and a kill at each step: from an archive at `--redaction none` the restored deliveries, items and transfer facts equal the source store at the recorded position; from one at `minimal` the same holds for every delivery the level did not touch, and the manifest counts the rest; the canary and handle test of item 2.4 at the three levels; a restored store that a peer sees as a new node
- **Areas:** A02 Knowledge store and durability, A07 Traceability and explanation

<a id="item-2.25"></a>
### 2.25 `lane doctor`

- **Where:** `CLAUDE.md` (1,623 lines of measured lane behaviour); `rch status --json`; `rch diagnose`
- **Why:** Every contributor carries the lane lore by hand until a tool performs it; v1 left that to Stage 6 (neon)
- **Done when:** `lane doctor` performs or refuses each pre-dispatch check with a named fix: export base, admission, worker admissibility, pin safety, budget variables. The lore it replaces leaves the always-loaded guidance
- **Check:** The guidance line count; ten seeded lane faults named correctly
- **Areas:** A13 Engineering, verification and delivery

**Measurement gates in S2.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Receipt before release, as a store transaction, at both durability levels, timed over the whole invocation on one monotonic deadline (open, retries, receipt, flush and transfer record), one-shot and resident apart: the receipt's commit at p95 and p99 with the write lock free; the share of all eligible record-mode invocations, counted by the workload driver and the adapter's output and not from receipt rows, that were released unrecorded for want of the lock, at the reference fleet, in a burst of 16 and with a long job running, with keyed requests answered busy, strict withholds and receipts whose transfer record missed the deadline each reported apart; payloads released as recorded with no receipt over 100 injected kills per boundary; and backups, reaches and retries whose content differs from the store at their recorded position, over every order of a receipt, a correction and the reader, for a lossless archive | p95 at most 5 ms and p99 at most 20 ms; at most 1 in 1,000; 0; and 0 | The receipt deadline of each moment, and whether the strict policy can be offered as a default. A miss on the unrecorded share, or a busy share above the same figure, pulls the batch rule of item 3.7 forward for the jobs the measurement names. No result adds a second durable source |
| Compile errors in the egress spike on `src/pack`, and new public content accessors outside the projection | At most 50, and 0 | How far an opaque body type goes beyond the renderer input |
| Queue-to-verdict for the pre-push set over 20 consecutive pushes, with cold and refused attempts counted: p50 and p95; stale-parent refusals; time from push attempt to landing | p95 at most 15 min; refusals at most 20% of pushes; time to land p95 at most 30 min | Verification before the push is required. If any figure is missed the watcher is the gate of record, the pre-push set is advisory, and the rows that credit a verdict before landing hold (OD-09) |
| Warm `clippy -D warnings` after a one-line edit on a pinned worker (the one figure on record is 17 m 49 s for a full run) | p95 at most 5 min | Whether clippy joins the pre-push set or stays in the watcher |
| A whole recorded delivery at 600, 2,000 and 4,000 tokens: metadata, body, indexes and WAL; the total when the body is already stored; and `delivery.reach` for a revision with 1,000 deliveries at store L | Median metadata at most 4 KiB; total at most 1.5 times the rendered text for a first-seen body and at most 6 KiB for a stored one; reach p95 at most 50 ms, with a slope of at most 0.1 against the total number of deliveries | The retention windows put to the owners (OD-04). A total above its threshold compacts the item rows or shortens the proposed text window before Stage 3 builds on the record; a reach miss rebuilds the revision-to-delivery index as a covering index before `ee correct` ships |
| Watcher lag from landing to verdict over the two-week window, counted for a covered tip from its own landing: p50 and p95 overall and in the busiest hour; and the time to report a verified transition after a red run | p95 at most 60 min in the busiest hour; a transition reported within 120 min | Whether the watcher gets a second pinned warm worker, or clippy moves to the nightly run and the watcher keeps check and the affected tests |
| Semantic breaks among admitted clean merges in the window, found by the watcher | At most 1 in 50 admitted merges | Whether an admitted merge keeps counting as a verified parent, or every merge needs a pre-push verdict on its own tree |
| Pilot: rescue rate, loss rate, within-repository correlation and cost per paired task | Measured, not thresholded | The confirmatory size and the budget request, from the joint sizing (OD-03) |
| First-attempt correct calls by an agent given only the 500-token description | At least 95% | The final verb names and the printed form of the full handle. The rule that only a form carrying the whole delivery id grades is not on the table |

**Targets in S2.**

- Delivery metadata: 4 KiB (+1 KiB).
- Receipt commit with the write lock free: 5 ms at p95 (+2 ms).
- Hook overhead: 100 ms p95 (+20 ms).
- Retrieval evaluation run: 5 min (+2 min).
- Verdict for the pre-push set on a warm worker: 5 min at p50 (+2 min), 15 min at p95 (+5 min).
- Watcher lag in the busiest hour: 60 min at p95 (+30 min).
- Reach for a revision with 1,000 deliveries: 50 ms at p95 (+10 ms).

<a id="s3"></a>
## S3 · One fast kernel, a useful CLI, and the paired pilot

One owner per fact and one path per job, reached in three increments that each stand alone: commit ownership and pure reads; retrieval and the resident mode; standing, authority and classification. The default path is measured at scale. This stage supplies the witness that the CLI is useful. The paired pilot runs beside it and sets the default of each automatic moment, not the console.

**Done when the stage:**

- The owner-per-fact table of section 2.2 is true by census for every fact that exists at this stage.
- The four budgets are measured at S, M and L, cold and warm, with committed samples, each met or missed with a named cause.
- The retrieval gate holds on the acceptance set in the mode each moment serves by default on a one-shot host (lexical for `recall --path`, the admitted mode for `pack`), against its own first run and against the lexical-only baseline.
- The witness for I-08 (OD-12): the loop and the correction work as written, the budgets are measured and the retrieval gate holds. It does not depend on the pilot.
- The pilot track, if funded: the pilot, the sizing of the whole decision and the registered confirmatory rule are committed. Both interim automatic moments end here (section 2.5). A moment stays on by default only where its own arm shows a positive point estimate on a pre-specified family, with losses inside the provisional bound. A tie, a negative result or an unfunded pilot makes that moment opt-in.

<a id="item-3.1"></a>
### 3.1 One retrieval kernel, one consumer at a time

- **Where:** `src/core/search.rs` (37,203 lines), `src/core/recall.rs:1234`, the retriever in `src/core/ask.rs:1129`, `src/core/orient.rs:648`, `src/core/index.rs:611`
- **Why:** Two engines; a crash window at index publication (S05)
- **Done when:** One engine by call-graph census. `ask` keeps opposing evidence and abstention, `recall` its path and revision admission, `orient --fast` its strict lexical mode, each pinned by a differential suite with disagreement and refusal cases. The explained score equals the used score. The serving mode is fixed at admission from a declared readiness state and the host's calibration record, by the table of section 2.3: on a one-shot process `orient` and `recall --path` are lexical, and `pack` is hybrid only where the calibration fits its arm allowance. Index publication keeps its present owner and order until the single-pointer design passes a crash and deadlock test
- **Check:** The census; the differential suite; a crash test at publication
- **Areas:** A03 Retrieval, indexing and derived signals

<a id="item-3.2"></a>
### 3.2 One context engine with a rendered budget

- **Where:** `src/core/context.rs`, `primer.rs`, `orient.rs`, `handoff.rs`, `src/pack/mod.rs`
- **Why:** Five selectors; nothing bounds the rendered pack (S06); the primer path admits without a caller-owned snapshot (`src/core/orient.rs:387`, `src/core/primer.rs:821`)
- **Done when:** The selector count is 1; delivered tokens are within budget in every golden; no renderer drops an item; every moment admits against a snapshot
- **Check:** A property test per renderer
- **Areas:** A04 Context delivery

<a id="item-3.3"></a>
### 3.3 The standing folds and typed outcomes

- **Where:** `src/core/bayes.rs`, `src/core/outcome.rs`, `src/core/memory.rs:10883` (the flat 0.8 on `remember`), `src/core/curate.rs`; `src/models/trust.rs:113-122`
- **Why:** Six writers of confidence; `remember` writes a flat 0.8 while import and rule creation already use the class priors (C06, I-22)
- **Done when:** One writer per standing by census; accuracy and usefulness are separate folds, and harmful weighs more than helpful on usefulness (I-23); the prior comes from the class on every write path; an old scalar with no history is kept as a legacy estimate
- **Check:** The census; property tests
- **Areas:** A05 Learning, curation and maintenance

<a id="item-3.5"></a>
### 3.5 The derived authority view, in shadow

- **Where:** `src/models/trust.rs:61-122`; `src/core/memory.rs:945-960`; check receipts are the sentinel results that exist (`memory_sentinel_results` at `src/db/mod.rs:7146`, written by the explicit `ee sentinel check`)
- **Why:** The legacy policy is a one-way door in effect, so it is measured before it is ruled (OD-06)
- **Done when:** A property test covers four cases: a person quoting web text, an anonymous write against a signed import, two agents repeating one transcript, a bare import. A census and a pack diff are reported
- **Check:** The property test; the census report
- **Areas:** A06 Trust, safety and privacy

<a id="item-3.6"></a>
### 3.6 Pure reads take the lock zero times; events split from deliveries

- **Where:** The write gate in `src/db/`; `audit_log`; `src/core/status.rs:3501, 5774`
- **Why:** Reads take the gate 2 to 4 times and several read whole tables (C08, C10)
- **Done when:** A gate counter reads 0 on pure reads; a recorded delivery takes the lock twice, for its receipt and for its transfer fact, and nowhere else; no per-call whole-table read, counted in rows and bytes visited as well as statements. Read and delivery rows leave the permanent chain for new data only once OD-04 has ruled the split: an event left out of a hash chain cannot be put back at its position (astra). Until that ruling every event class the chain receives today is still chained, a recorded delivery adds one compact chained row, inside its receipt transaction, with the store position it was prepared under, and the gate counter is reported apart for reads that write no chain row
- **Check:** The gate counter; a statement, row and byte harness; a census of chained event classes, identical before and after while OD-04 is unruled
- **Areas:** A09 Runtime, operations and performance, A02 Knowledge store and durability, A07 Traceability and explanation

<a id="item-3.7"></a>
### 3.7 One lock, one deadline

- **Where:** `src/db/mod.rs:653-1001`; `src/core/memory.rs:2747-2960, 6602-6611`; `src/core/write_owner.rs`
- **Why:** A polled gate with 38 s and 300 s limits inside 64-attempt loops, and a second lock that allows takeover
- **Done when:** The portable commit fence and a propagated monotonic deadline land first. A blocking wait bounded by the caller's deadline ends in `store_write_busy` with `retryAfterMs`; the `remember` lease is folded in or fenced; model work, scanning and network I/O stay outside the commit section; a job that can outlive its lease is fenced; a commit section has a hold budget of 25 ms at p99, a job with more to write commits in batches and yields the lock between them, and a migration, the one job that cannot, runs in a declared maintenance state that `status` shows
- **Check:** 16 one-shot writers with pause, kill, retry and attach, in repeated waves on each platform, with old and new binaries mixed; the longest hold per operation class, read from the lock's own counter
- **Areas:** A09 Runtime, operations and performance, A02 Knowledge store and durability

<a id="item-3.8"></a>
### 3.8 The cold path, upstream

- **Where:** The embed loader (bead `bd-xayfm`); `src/core/model.rs:40`; `src/core/index.rs:9178`; the coordinated stack upgrade
- **Why:** 2.5 to 3 s per cold process, most of it building the tokenizer
- **Done when:** Positioned row reads and a compact tokenizer give byte-identical embeddings on a fixed set; the embedding step and tokenizer preparation are timed apart; 30 process-cold samples are committed per target
- **Check:** The identity check; the samples
- **Areas:** A03 Retrieval, indexing and derived signals, A09 Runtime, operations and performance

<a id="item-3.9"></a>
### 3.9 Retention classes and bounded upkeep

- **Where:** A retention job; the steward's due work in slices; `status`; `src/cli/mod.rs:67688` (the foreground one-shot that runs decay today); `src/core/rehearse.rs:974`
- **Why:** Nothing prunes the history tables, and decay runs only when someone starts the foreground job or installs the schedule (C09, gap G5)
- **Done when:** Every table and every state-root artifact has an owner, a class and a way out by census, rehearsal directories included; upkeep runs in slices of at most 10 ms after a write's acknowledgement, never inside the `remember` budget; no expiry runs on delivery records before OD-04 is ruled; `status` reports 'never run' as degraded
- **Check:** The census; a simulated month; the slice timing
- **Areas:** A02 Knowledge store and durability, A05 Learning, curation and maintenance, A09 Runtime, operations and performance

<a id="item-3.10"></a>
### 3.10 The registry covers every operation the loop and the console use, with one consent idiom

- **Where:** `src/cli/mod.rs` (110,174 lines): each registered operation's handler moves to its own module under the module map of section 2.11; `--plan` and `--apply` bound to a base digest
- **Why:** 113 commands; about 115 `--dry-run` flags (109 to 117 by the counting method) against 12 `--apply` flags (S08)
- **Done when:** 0 hand-written option builders per transport and 1 consent idiom among registered operations; adding an operation edits 3 hand-written files or fewer; `src/cli/mod.rs` only shrinks, under a size ratchet. The remaining commands convert at item 6.6
- **Check:** A file count over sample changes; a consent-flag census; the ratchet
- **Areas:** A08 Agent contract and integration, A13 Engineering, verification and delivery

<a id="item-3.11"></a>
### 3.11 New stores from a template of the migrated chain

- **Where:** `src/db/mod.rs` migrations; `src/core/backup.rs:2067-2090` (nine historical tables are part of the archive format); `src/db/mod.rs:11170-11206` (V124 fills its audit table with six `COUNT(*)` rows, so they exist on an empty store: probed here on stock SQLite 3.54.1, 6 rows and 0 repairs), `:4759` (seeded TTL policies), `:291-296` (`applied_at`)
- **Why:** A fresh store replays 135 migrations, and stock-SQLite readability is unverified (C16). v1 asked for zero historical tables and an empty diff against a chain-migrated store, which cannot both hold (astra, sol). v2 asked for the nine historical tables to be empty, and the chain itself writes six rows into one of them (astra)
- **Done when:** A fresh store is copied from a release-built template of the fully migrated chain. A committed seed manifest lists, for every table of a chain-migrated empty store, its expected rows and which columns hold a clock value. The gate compares the template with a store migrated through the chain on the same build: the schemas are equal after normalisation, and every table is equal row for row outside the declared clock columns, which must hold a valid timestamp. Three seeded tables are known today: `ee_schema_migrations` (one row per migration), `curation_ttl_policies`, and `memory_timestamp_spelling_repair_v124` (six rows of zero repairs). The eight renamed historical tables are present and empty, and all nine stay in the one inventory backup already classifies. A store built from the template records that it was. No table is dropped; no row of an existing store's historical tables is rewritten; existing archives still restore; stock `sqlite3` opens both; an upgrade snapshots first
- **Check:** The schema-and-data equality gate, with a control that must fail when the V124 table is emptied; an upgraded fixture store with non-zero V124 counts whose rows are byte-identical afterwards; an archive restore test; the open check
- **Areas:** A02 Knowledge store and durability

<a id="item-3.12"></a>
### 3.12 Per-principal focus and task frames in the store

- **Where:** `src/core/focus.rs:477-560`; `src/core/task_frame.rs:1056-1071`
- **Why:** Two agents with active frames in one workspace break frame selection (gap G2)
- **Done when:** 16 agents in one store cause 0 cross-agent failures
- **Check:** A fleet test
- **Areas:** A10 Coordination and sharing, A09 Runtime, operations and performance

<a id="item-3.13"></a>
### 3.13 Back-edges cut, a module map, and a timing trace

- **Where:** `core` to `output` (114 references, tests included); `db` to `core` (six in production code: `src/db/mod.rs:15911, 30085, 30108, 30123, 30141, 45796`; three more in tests); the module map of section 2.11, which places all 23 folders and every top-level file
- **Why:** A split is cheap to keep open and unproven as a gain (SP-01), and the hub files have no stated shape (opus)
- **Done when:** A dependency lint resolves every `crate::` reference to a layer of the map. It shows 0 production references on the two edges this plan cuts (`db` to `core`, `core` to `output`); on every other edge that breaks the map's direction it records today's count as a baseline and fails a change that adds one. Every file over 30,000 lines at the pinned commit carries a size ratchet: there are seven, `src/db/mod.rs` among them. A build timing trace exists for a one-line edit at 3 sites
- **Check:** The lint; the ratchet; the committed trace
- **Areas:** A13 Engineering, verification and delivery

<a id="item-3.14"></a>
### 3.14 The budgets, measured on the default path

- **Where:** The scale harness of item 2.16; the intake of item 2.9
- **Why:** Every latency figure in the four drafts is a target
- **Done when:** p95 for `orient`, `pack`, `recall` and `remember` at S, M and L, with history and 16 agents, cold and warm apart, each met, met within tolerance, or missed with a named cause; the time from a checkpoint to searchable evidence; the process start time and peak memory of a one-shot call; results for `lexical_only` and `hybrid` apart; and the calibration record that admission reads on this host (tokenizer preparation and the embedding step, with its date)
- **Check:** Committed samples
- **Areas:** A09 Runtime, operations and performance, A03 Retrieval, indexing and derived signals, A04 Context delivery, A01 Capture and ingestion

<a id="item-3.15"></a>
### 3.15 The paired pilot on the new kernel, then pre-registration (the parallel track)

- **Where:** The maintainer binary; three task-outcome arms, and the arms of the two automatic moments: session start (none, pointer, 600-token orientation) and pre-edit recall (off, on). Needs OD-03; if unfunded the stage still exits and both automatic moments become opt-in at its gate
- **Why:** A12.1 and the stop rule (SP-28)
- **Done when:** The pilot and its harm list are committed. The confirmatory rule is registered before the acceptance set is opened: the harm denominator, the design alternative, the families claimed and their multiplicity rule, both comparators, the rerun rule and the stop rule. The size comes from a sizing of the whole decision over the pilot's paired three-arm outcomes: tasks are resampled by repository, the three-part rule is applied to both comparators and to the registered families, and the probability that the whole decision passes is reported at each candidate size
- **Check:** The committed run; the registration record and its date
- **Areas:** A12 Evaluation and proof of value, A14 Governance and product direction

<a id="item-3.16"></a>
### 3.16 The resident mode, qualified against the cold path

- **Where:** `src/daemon/mod.rs` (the listener is `cfg(unix)` and bound to one workspace); `--use-daemon`; `src/daemon/service_install.rs:22-26, 145-190` (today's units run a one-shot steward every 60 s, not a resident process)
- **Why:** v1 credited a per-user engine that no item built, and would have recommended a service on the cold measurement alone (neon, astra, sol)
- **Done when:** A command attaches to a running resident process for its workspace with no flag and otherwise works one-shot; a timed-out reply on a write retries under the same operation key; the process exits when idle; a resident service unit exists beside the steward's. Warm p95, attach cost, resident memory and idle CPU are committed at S, M and L. Windows has no listener and says so. A per-user engine waits for its own gate
- **Check:** Committed samples; kill and timeout injection on attach
- **Areas:** A09 Runtime, operations and performance, A03 Retrieval, indexing and derived signals

<a id="item-3.17"></a>
### 3.17 Taint and sensitivity are classified once, at write

- **Where:** `src/policy/mod.rs:1616` (`detect_instruction_like_content`); the read-time filter at `src/core/context.rs:4110-4116, 15182`
- **Why:** I-12 forbids re-screening on a read, `pack` already re-screens, and Stage 1 widened that screen as an interim (opus, astra)
- **Done when:** Each revision stores its taint and sensitivity with the policy epoch that produced them; egress checks the audience and the policy against the stored classification and scans no body. A classification older than the epoch in force is stale. After a change that only loosens the policy, the stored and stricter classification is used. After any other change the item is withheld with `classification_stale`, on a read, on a retry of a recorded delivery and in a replay, until it is reclassified. Applying a policy change reclassifies in the foreground before it returns unless it is deferred; deferred work runs in upkeep slices, most recently delivered first, and `status` shows how many revisions wait. The interim screen of item 1.6 and the pack's read-time scan are removed
- **Check:** A statement and byte census on the five injection surfaces; the canary matrix still leaks 0; a tightened policy with reclassification deferred, then a read, a retry by operation key and a replay before the first upkeep slice: 0 bytes of a canary that only the new policy restricts, with a control build that trusts a stale classification and must leak
- **Areas:** A06 Trust, safety and privacy, A01 Capture and ingestion, A03 Retrieval, indexing and derived signals

**Measurement gates in S3.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Cold one-shot p95 of `orient`, `pack` and `recall` at S, M and L against 300, 400 and 100 ms; and the warm resident mode's p95, resident memory and idle CPU | Cold within 1.5 times the budget; or warm within the budget with at most 400 MB resident and at most 0.1% idle CPU | Attach-only if the cold path is within 1.5 times. If it is not and the warm mode qualifies, setup preselects the resident service. If neither holds, the miss is recorded with its cause and no service is offered (OD-14) |
| Cold query embedding with positioned reads, tokenizer preparation timed apart, and identity of vectors and rankings | Embedding step p95 at most 20 ms; tokenizer preparation at most 100 ms, ceiling 200 ms; byte-identical | Adopt upstream; otherwise qualify a compact model through the retrieval gate (at most 1 point of Recall@10 lost) |
| 16 one-shot writers per platform in 10 repeated waves: lost, duplicated or stale-owner commits; p99 wait; refusals; per-writer starvation | 0 commits wrong; p99 at most 250 ms; no writer starved in any wave | Whether a ticket queue is added |
| Share of warm edit-to-verdict time that a candidate crate boundary would exclude, at 3 edit sites | At least 50% of front-end and codegen time | Whether any crate is split out (OD-20) |
| Read cost against corpus size and against history, varied separately, in rows visited; and month-12 growth against month-1 at fixed knowledge | Slope at most 0.2 (+0.05), and at most 10% (+5) | The retention classes and windows |
| Prior sets compared on the held-out evaluation | Top-10 overlap changes by at most 10%; calibration improves; at most 1 point of Recall@10 lost | The pseudo-count of the prior |
| Checkpoint to searchable evidence, p95 at S, M and L | At most 60 s | Whether intake runs at the checkpoint or in upkeep slices |
| Pilot: paired difference per pre-specified task family against both baselines, and paired losses | A positive point estimate on at least one family, with losses inside the provisional bound | Whether pre-registration proceeds. If the ee arm is negative on every family the stop rule applies: every automatic moment is off by default and explicit packs remain. It does not gate the console |
| Joint probability that the whole shipping decision passes at the registered size, from a resample by repository of the pilot's paired three-arm outcomes | At least 0.80, or the target the owners register with OD-03 | Whether the confirmatory study runs as registered, is re-scoped to the families and comparators the owners accept, or is not run as confirmatory. The last case has its own Stage 6 exit: the pilot is published and benefit is stated as unconfirmed |
| Automatic-moment arms: session start (none, pointer, 600-token orientation) and pre-edit recall (off, on) | Per moment: a positive point estimate on a pre-specified family, with losses inside the provisional bound | The default of each automatic moment from Stage 4 (OD-13). Both interim exceptions to V12 end here: a moment with no positive arm, or an unfunded pilot, is opt-in |
| One-shot process start and peak resident memory for `recall --path` (lexical) and for `pack`, at S, M and L | The first committed run records them; 1.25 times its p95 becomes the regression budget | Whether a slimmer start path becomes a plan item |
| Revisions awaiting reclassification after a deferred policy change at store L; the time upkeep slices take to clear them; stale items released meanwhile | Reported; reported; 0 | Whether a policy change may be deferred by default, or must reclassify in the foreground |

**Targets in S3.**

- `orient` 300 ms, `pack` 400 ms, `recall` 100 ms, `remember` 100 ms at p95 on store L with history (each +20%).
- Writer p99 wait: 250 ms (+50 ms).
- Read-cost slope: 0.2 (+0.05).
- Month-12 growth: 10% of month 1 (+5 points).
- Checkpoint to searchable evidence: 60 s (+30 s).
- Resident memory of the warm mode: 400 MB (+100 MB).

<a id="s4"></a>
## S4 · See and steer

A person has one calm place to see what was offered to which session, decide what needs a human, and correct a lesson once, on records that Stages 2 and 3 made complete. Adoption is one step. No screen offers an action whose backend arrives later.

**Done when the stage:**

- Each of the nine moments this stage serves (1 to 8 and 10) is reached within two navigation actions from the inbox, by at least 90% of participants unaided. Sharing follows at Stage 5 and proof at Stage 6.
- A routine review takes a median of 10 s or less, with 0 unintended approvals in a 20-item session with live arrivals.
- A copy audit finds 0 strings that state a transfer or use fact above its witness, in the console, the terminal and the harness text.
- A clean-machine setup is timed; then a capture is made and the user edits one settings file; then undo runs. It removes the configuration and the processes in setup's ownership inventory (item 4.8) that the user has not edited since, and nothing else. It keeps the store that setup created, everything captured since and the user's later edits. Erasing the store is a separate one-way act and is no part of undo.
- Console read latency and commit-to-screen latency are measured with committed samples.
- No Stage 4 view offers an action that the operation map places in a later stage, and every action a view offers has an operation in the screen-action map.

<a id="item-4.1"></a>
### 4.1 A prototype decides the console technology

- **Where:** The Delivery X-ray with follow, revision stepping and keyboard review, as server-rendered pages with one small module
- **Why:** The product build has no JavaScript step today, and `web/` pins Bun, Next and React (SP-21)
- **Done when:** The prototype is measured against the gate below before any other screen is built
- **Check:** The measurement
- **Areas:** A11 Human experience and steering, A13 Engineering, verification and delivery

<a id="item-4.2"></a>
### 4.2 A session-bound local bridge

- **Where:** `src/serve.rs:1770-1775` (reads bound to the process directory), `:2166` (a workspace in the write body)
- **Why:** The eight-endpoint server cannot back a console as built (C18)
- **Done when:** The session binds one workspace and one principal; routes are `POST /v1/ops/{name}` with `GET` for reads; a single-use launch nonce travels in the URL fragment and becomes a same-site cookie; the origin is `localhost`
- **Check:** A security test: cross-workspace calls, replayed nonces, history and logs
- **Areas:** A06 Trust, safety and privacy, A09 Runtime, operations and performance, A11 Human experience and steering

<a id="item-4.3"></a>
### 4.3 Typed events with opaque cursors

- **Where:** `src/core/subscribe.rs:24-56, 394-400` (polling over the audit table, numeric cursor)
- **Why:** Only memory changes, links and trust transitions are in the feed, and a public sequence leaks hidden events
- **Done when:** Every event of system-model section 9.3 is typed with an actor; a subscription starts after its read cut; decisions and withdrawals are never coalesced away
- **Check:** The catalog against section 9.3; a reconnect and lag test
- **Areas:** A07 Traceability and explanation, A11 Human experience and steering, A09 Runtime, operations and performance

<a id="item-4.4"></a>
### 4.4 The reads the interface needs

- **Where:** Every read the Stage 4 rows of the operation map name (section 4.8). New keyset reads: `memory.list`, `memory.facets`, `memory.get` with lineage, `source.get`, `source.expand`, `evidence.list`, `hold.list`, `conflict.list` (over the recorded `contradicts` links and the open contradiction-review candidates that exist today: `src/curate/mod.rs:508-510`), `event.list`, `outcome.list`, `delivery.diff`, `session.list`, `session.timeline`, `agent.list`, `intake.status`, `workspace.summary`, `store.inventory`, `ops.summary` (with the list of lowered safety controls), `ops.jobs`, `maintenance.list`, `recovery.plan`; and `review.preview` as an asynchronous, budgeted replay. This item builds reads only: the mutations are item 4.13
- **Why:** Four reads are missing in core and two load whole tables (gap C8); v1 used `memory.facets` and the forward preview without building them (neon, opus)
- **Done when:** Each read meets its latency target on store L and writes nothing; `review.preview` replays at most 50 recent requests inside a 2 s budget, reports its progress and is labelled observational
- **Check:** Timing; a write detector
- **Areas:** A11 Human experience and steering, A07 Traceability and explanation, A03 Retrieval, indexing and derived signals

<a id="item-4.5"></a>
### 4.5 One rendering pipeline, with hand-written consequential views

- **Where:** `src/output/mod.rs` (30,252 lines, about 450 renderers); view hints on response types
- **Why:** Human output drops fields the JSON has (S14)
- **Done when:** 0 dropped fields against JSON for the top 20 outputs; the X-ray, the review sheet and evidence are hand-authored
- **Check:** A parity test; goldens from real output
- **Areas:** A11 Human experience and steering, A08 Agent contract and integration

<a id="item-4.6"></a>
### 4.6 The first eleven console interfaces, at the scope this stage's backend serves

- **Where:** UI-01 to UI-10 and UI-14 at their Stage 4 scope in the operation map (section 4.8): no workspace overview, no time control beyond revision stepping and delivery replay, no owner note, no queued delivery. The Inbox shows proposals, holds, recorded contradictions and failed intake; contradictions that nobody asked for arrive with item 5.5
- **Why:** The terminal has a status renderer (`src/output/mod.rs:6620`) but no interactive, receipt-aware surface (S14)
- **Done when:** Each interface has its empty, loading, error and degraded states built and its CLI and JSON twin; an action whose backend arrives later is absent, not disabled
- **Check:** The task test of the exit criteria; a census of console actions against the operation map; a walk-through of the rendered correction flow in which each participant tells apart a delivery offered by the time of the correction, one whose offer was recorded after it, one that was prepared only, and coverage that was not recorded
- **Areas:** A11 Human experience and steering

<a id="item-4.7"></a>
### 4.7 Terminal and harness twins

- **Where:** `ee review`, `ee correct`, `ee show`, `ee open`; the one-line harness notice; an optional status line
- **Why:** Review must work over SSH and without a browser
- **Done when:** A proposal with a diff is decided in the terminal under the rule of item 2.21; a one-way decision opens the approval page of item 4.9, or records `same_uid_confirmed` where the owners' policy accepts it; a typed word is a speed bump and is labelled as one
- **Check:** A timed review of 20 items
- **Areas:** A11 Human experience and steering, A08 Agent contract and integration

<a id="item-4.8"></a>
### 4.8 `ee setup` in one step

- **Where:** `src/core/init.rs`; `src/hooks/installer.rs`; `src/daemon/service_install.rs`; the resident unit of item 3.16
- **Why:** Adoption takes many steps and leaves residue
- **Done when:** One command shows the whole plan before the first change (files, processes, downloads, identity assurance, network effects, the two automatic moments with their defaults and the evidence for each, the undo boundary) and applies it: store, hooks, identity, model choice, the resident service with its gate-decided preselected answer, scheduled upkeep (preselected no), a self-test and a first real result. Undo lists every path ee created under the workspace and the state root, from the inventory of item 2.24, removes the configuration and processes ee owns, and keeps the user's later edits. It keeps the store and everything captured since, unless the owner approves erasure as a separate one-way act
- **Check:** A clean-machine walkthrough that counts commands, edits and seconds; then setup, a capture, a user edit to settings, and undo
- **Areas:** A08 Agent contract and integration, A01 Capture and ingestion

<a id="item-4.9"></a>
### 4.9 The human-act ceremony

- **Where:** A passkey with user verification on the `localhost` origin, behind one verifier interface; a single-purpose approval page that the terminal flows open; the signature and the assurance recorded on each decision
- **Why:** A TTY check and a key file do not separate a person from an agent under one account (SP-14)
- **Done when:** Top-tier and one-way decisions record their assurance and a signature over the plan digest that can be checked later; where none is available the elevation is withheld, or recorded as `same_uid_confirmed` under the owners' policy (OD-07). The ceremony is not a boundary against a process that can modify the verifier under the same account, and the copy says so
- **Check:** A test matrix: ordinary agent credential, replay, changed digest, changed audience
- **Areas:** A06 Trust, safety and privacy, A11 Human experience and steering

<a id="item-4.10"></a>
### 4.10 The non-happy paths and the accessibility stories

- **Where:** The failure states of the mockup set (section 4.9): moved base, revoked evidence, partial intake, compact-only replay, renderer mismatch, damaged store, long migration, missing source. The unavailable store of the workspace switcher is Stage 5 work and is built with item 5.11
- **Why:** All four drafts drew the populated success view (K)
- **Done when:** Each state has a built view; keyboard-only diff review, 400% reflow, high contrast and reduced motion pass
- **Check:** An automated audit in the goldens; a manual keyboard walk
- **Areas:** A11 Human experience and steering

<a id="item-4.11"></a>
### 4.11 A release per green stage

- **Where:** The release recipe of item 1.20
- **Why:** Release lag is scored under L1 and A13
- **Done when:** Each green stage produces a tested candidate for authorisation
- **Check:** The candidate and its verdict
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction

<a id="item-4.12"></a>
### 4.12 A reviewed override for a redaction false positive

- **Where:** `src/policy/`; the review sheet of UI-04; `redaction.review` (the read) and `redaction.override` (the decision); the lowered-controls list of `ops.summary`
- **Why:** A false positive withholds legitimate text with no way out, and v1 promised an override that no item built (neon)
- **Done when:** A person sees the class and position of the withheld span without its value, applies an override as a review-required decision bound to the span digest, and the override joins the list of lowered controls, which Health (UI-14) and `ee status` show from this stage
- **Check:** A seeded false positive; an agent credential is refused
- **Areas:** A06 Trust, safety and privacy, A11 Human experience and steering

<a id="item-4.13"></a>
### 4.13 The mutations the Stage 4 interface needs

- **Where:** Each is a registered operation with a risk class, the approval rule of item 2.21 and an operation key (item 2.10): `intake.retry` and `intake.reconcile` over the cursor of item 2.9; `source.exclude`; `hold.release`; `review.propose` for a change that is not a wording correction (tier, scope, link, contradiction, expiry date, a memory from a span); `check.add` and `check.run` over the sentinel specs and results that exist (`src/core/sentinel.rs`; `ee sentinel check` at `src/cli/mod.rs:10636-10638`); `view.save`; `recovery.apply` over the repair actions and risk classes that exist; `audit.verify` (`ee audit verify`, `src/cli/mod.rs:7377-7378`); and `op.undo`
- **Why:** v2 mapped retry and reconcile to the read-only item 4.4, and left the undo bar, 'add a check', 'exclude a source' and three other screen actions with no operation and no item (astra, neon, opus)
- **Done when:** Every key action of a Stage 4 interface names an operation in the screen-action map, and the builder of this document checks it. A retry resumes from the last committed cursor and is idempotent by operation key. A reconcile reads a changed source into a new source version and never rewrites admitted evidence. An excluded source stops future intake and removes nothing already admitted. A check added to a memory is a sentinel spec, and `check.run` writes its receipt out of band, never on a read. `op.undo` applies the declared inverse of one local, reversible operation by its operation key while the target's head is unchanged, and is itself audited
- **Check:** A census of console actions against the screen-action map: 0 unmapped; a write detector that sees exactly the declared rows for each mutation; a retry sent twice with one key
- **Areas:** A11 Human experience and steering, A01 Capture and ingestion, A08 Agent contract and integration

**Measurement gates in S4.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Console prototype: p95 paint, first-load weight, module weight, accessibility tasks | 150 ms; 150 KB gzip; 25 KB gzip; all pass | Server-rendered pages stay. Otherwise a prebuilt static client, still with no toolchain in the product build |
| Unaided completion of the moments in scope within two navigation actions | At least 90% | Whether four destinations stand, or deliveries become a fifth |
| Unintended approvals in a 20-item review with injected live arrivals | 0 per participant | The key grammar |
| Commit-to-screen p95 with 16 agents | 250 ms | The target stands; 50 ms is adopted only if a user task benefits |
| Reusable tokens in history or logs; cross-workspace reads or writes; cursor-gap disclosures; revoked bodies retained | 0 of each | Stage 4 exit |
| Approval ceremony in the console: median time, error rate, and approvals by an agent credential, a replay or a changed digest | 3 s; under 1%; 0 | The top-tier ceremony per platform (OD-07) |
| Approval from the terminal through the approval page: median time and abandonment | At most 10 s; at most 5% | Whether a native verifier is built behind the same interface (OD-07) |
| Share of active owners who work only over SSH | At least 30% | Whether a richer terminal inspector is built |

**Targets in S4.**

- Console read: 100 ms p95 at the server (+20 ms), 150 ms to paint (+50 ms).
- Setup: 2 minutes, downloads aside (+1 minute).
- Routine review: 10 s median (+5 s).
- Console weight: 150 KB gzip on first load (+50 KB).

<a id="s5"></a>
## S5 · Many hands

Many agents, people and two machines share knowledge and work without colliding. A correction and a withdrawal travel. Memory improves for a user who starts nothing. The interfaces that waited for their backends arrive with them.

**Done when the stage:**

- The collaborator's three jobs pass on two stores through the bundle: review what is shared, see whose knowledge is whose, resolve a conflict; a correction and a withdrawal travel.
- 16 agents in one store cause 0 cross-agent failures, and the coordination read answers in one call.
- A simulated month on the default install runs every upkeep job with no manual command.
- Sixteen of the seventeen interfaces pass the task test, and ten of the eleven moments are served. Proof follows at Stage 6.
- The mesh either passes lifecycle parity on two mixed-version hosts or ships with its limit stated. The score notes say which.

<a id="item-5.1"></a>
### 5.1 Coordination records in the store

- **Where:** `src/core/swarm_*` (about 35,000 lines); leases with a fencing token; handoffs as deliveries
- **Why:** Coordination state is re-derived per call from external tools and forgotten (S10)
- **Done when:** 'Who holds what, what is stale, which handoffs are open' is one read with 0 subprocesses
- **Check:** Timing; a scripted collision answered by one query
- **Areas:** A10 Coordination and sharing

<a id="item-5.2"></a>
### 5.2 Adapters, not built-ins

- **Where:** `ee observe --source <name>`; the parsers for the owners' tools
- **Why:** The surface works only with one person's tools
- **Done when:** It is useful on a machine with none of them; missing or stale inputs give 'dependency state unknown'; 0 external writes
- **Check:** Run it there; fixtures with missing inputs
- **Areas:** A10 Coordination and sharing, A14 Governance and product direction

<a id="item-5.3"></a>
### 5.3 One signed lifecycle format and the offline bundle

- **Where:** The event model in `src/mesh/`; `ee share export` and `ee share import`
- **Why:** Sharing is create-only and needs a tailnet (C12)
- **Done when:** In two stores, revise, concurrent edit, tombstone, withdraw and offline catch-up converge; a concurrent edit becomes a conflict record; the preview equals what is written
- **Check:** A two-store test
- **Areas:** A10 Coordination and sharing, A06 Trust, safety and privacy

<a id="item-5.4"></a>
### 5.4 The mesh at lifecycle parity on two hosts, or a stated limit

- **Where:** `src/mesh/team.rs:5693-5698, 5738-5741, 3760`
- **Why:** The receiver drops non-create operations, stamps stubs as attested, and the steward's daily count is a literal 0
- **Done when:** 0 dropped lifecycle events; 0 attested stubs; an unsupported operation pauses its stream; 0 sockets when sharing is off. 'Offline bundle supported, live mesh limited' is a valid exit, and the score notes say which was reached
- **Check:** A two-host mixed-version test
- **Areas:** A10 Coordination and sharing, A06 Trust, safety and privacy

<a id="item-5.5"></a>
### 5.5 Learning across a fleet

- **Where:** The remember path in `src/core/memory.rs`; the apply path in `src/core/curate.rs`
- **Why:** A fleet duplicates itself (gap C3, S04)
- **Done when:** The neighbour question records links; near duplicates across principals become proposals; contradictions found at write time become records without anyone asking (until this item a contradiction record exists only when someone files one or runs the link suggestion: `src/curate/mod.rs:508-510`); each principal has a write limit; two principals that are the same agent can be merged as an audited alias that rewrites no past attribution
- **Check:** The fleet duplication test; a seeded contradiction; a merge followed by a reach query
- **Areas:** A05 Learning, curation and maintenance, A06 Trust, safety and privacy, A10 Coordination and sharing

<a id="item-5.6"></a>
### 5.6 Upkeep for a user who starts nothing

- **Where:** The slices of item 3.9 on the default install; the scheduled one-shot of `src/daemon/service_install.rs`, by consent
- **Why:** Forgetting is a feature that never runs (I-07)
- **Done when:** On the default install, in a simulated month with writes and no manual command, decay, expiry, proposal TTLs and retention all ran, and `status` shows each last run. A store with no writes reports stale upkeep and names the scheduled one-shot
- **Check:** Install, simulate, read the upkeep report
- **Areas:** A05 Learning, curation and maintenance, A09 Runtime, operations and performance

<a id="item-5.7"></a>
### 5.7 The remaining interfaces, each on its backend item

- **Where:** UI-11, UI-12, UI-13 and UI-16, the queued delivery of UI-09, the workspace overview of UI-01 and the replay export of UI-08, on items 5.8, 5.10 to 5.13 and 5.15
- **Why:** Stage 4 leaves five of seventeen: UI-11, UI-12, UI-13, UI-15 and UI-16
- **Done when:** Sixteen of seventeen pass the task test; UI-15 follows at Stage 6
- **Check:** The task test
- **Areas:** A11 Human experience and steering, A10 Coordination and sharing

<a id="item-5.8"></a>
### 5.8 Owner notes and queued deliveries for a session's next request

- **Where:** `note.offer`, `delivery.queue`, `delivery.capabilities`; a section of its own in a delivery
- **Why:** 'Correct once' needs a way to reach an agent that is working now, and every supported hook is pull-only, so nothing can be pushed into a session (OD-17, neon, kimi)
- **Done when:** A note or a composed pack is queued for a named session and offered at that session's next request, with provenance and expiry; `delivery.capabilities` says per recipient whether ee can prepare, queue or only export, and why; a queued delivery is always a recorded one, and a request to queue a private delivery is refused with a typed reason; nothing is promoted automatically, and no surface says 'sent'
- **Check:** A scripted correction with an active session; a recipient with no hook; a private queue request, which must write no row
- **Areas:** A11 Human experience and steering, A05 Learning, curation and maintenance, A04 Context delivery

<a id="item-5.9"></a>
### 5.9 One procedural home, exported as skills

- **Where:** `procedural_rules`, `procedures`, `plan_recipes` and playbooks become typed kinds of the rule entity; memories stay memories (ADR 0085); an Agent Skills export
- **Why:** Four stores and three CLIs for one idea
- **Done when:** One home by census; no rule is stored as a synthetic memory; the export round-trips
- **Check:** The census; an import of the export
- **Areas:** A05 Learning, curation and maintenance, A08 Agent contract and integration

<a id="item-5.10"></a>
### 5.10 As-of reads and scoped restore

- **Where:** `memory.state_asof`, `time.diff`, `landmark.set`, `restore.preview`, `restore.apply`, over the append-only chain of item 2.20 and the mutation log
- **Why:** UI-12 and the time control need whole-store as-of reads that core does not have (system-model section 9.6), and v1 built them in no stage (neon, opus, astra)
- **Done when:** A view as known at a time, or as true at a time, is exact from the append-only cut of item 2.20 and says 'earlier wording not retained' before it; a restore is a new revision with a preview
- **Check:** A differential test against a store rebuilt from its log; a row edited before the cut
- **Areas:** A07 Traceability and explanation, A02 Knowledge store and durability, A11 Human experience and steering

<a id="item-5.11"></a>
### 5.11 A workspace registry and per-store summaries

- **Where:** A registry of enrolled stores under the user state root; `workspace.list`
- **Why:** The bridge binds one workspace, so an overview must read each store's summary under that store's own authorisation (astra)
- **Done when:** The overview lists each enrolled store with its waiting count, its observation time and an explicit unavailable state, and never one total across stores it could not read
- **Check:** Three stores, one locked and one missing
- **Areas:** A11 Human experience and steering, A09 Runtime, operations and performance

<a id="item-5.12"></a>
### 5.12 Access explanation and simulation; retention plans

- **Where:** `access.explain`, `access.simulate`, `retention.plan`, `retention.apply`, over the egress projection of item 2.7
- **Why:** UI-13 promised an explainer and a simulator that no item built (neon)
- **Done when:** `explain` names the rule that allows or denies each action on an object; `simulate` evaluates the projection under a proposed policy against a bounded set of existing views, streams and replays and shows what would appear or disappear; a retention plan states what it deletes and when
- **Check:** A policy change that restricts one source: the simulation equals the effect after applying it
- **Areas:** A06 Trust, safety and privacy, A11 Human experience and steering

<a id="item-5.13"></a>
### 5.13 Digest, attention rules and configuration consumers

- **Where:** `digest.get`, `attention.get`, `attention.set`, `config.explain` with 'used by', `policy.plan`
- **Why:** UI-16 had no backend item (neon)
- **Done when:** The digest is an aggregation over events for a window; attention rules route each event class to the Inbox, the digest, the status line or an operating-system notice; every configuration key lists its consumers or is reported as unused; `policy.plan` previews a change of policy as a plan that lists the operations, views and deliveries it affects and says whether it tightens, applies under the rule of item 2.21, and starts the reclassification of item 3.17
- **Check:** A week of seeded events; a key with no consumer; a tightening plan whose preview equals its effect
- **Areas:** A11 Human experience and steering, A14 Governance and product direction

<a id="item-5.14"></a>
### 5.14 The derived authority view is enforced, on the owners' ruling

- **Where:** The shadow view of item 3.5; a batch attestation flow in the review sheet
- **Why:** v1 credited 'the legacy policy is ruled and applied' with no item that applied it (neon)
- **Done when:** After OD-06 is ruled, the effective tier governs selection and display, and unattributed top-class rows are offered for attestation in batches. If OD-06 is not ruled the view stays in shadow and the rows that credit enforcement hold
- **Check:** The pack diff before and after; an attestation batch and its undo
- **Areas:** A06 Trust, safety and privacy, A05 Learning, curation and maintenance

<a id="item-5.15"></a>
### 5.15 Portable redacted replay

- **Where:** `replay.export`; the export audience of the egress projection of item 2.7
- **Why:** Bug reports and offline review need one file; v1 named the surface and built it in no item (kimi)
- **Done when:** One self-contained HTML file with an export manifest, a redaction report, an integrity digest and a notice that a later revocation cannot alter a copy already exported. Exporting is a one-way door
- **Check:** An export with one restricted source: the file holds none of its bytes, and the digest verifies
- **Areas:** A07 Traceability and explanation, A11 Human experience and steering, A06 Trust, safety and privacy

**Measurement gates in S5.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Two mixed-version hosts: unauthorised future disclosures, and cursor advances past an unhandled fact | 0 and 0 | The mesh is supported, or ships with its limit stated |
| Fleet duplication test (2 agents, 1 lesson, 100 writes): share consolidated, and false-merge proposals | At least 95%, and at most 2% | Proposals-only stands |
| Precision of contradiction suggestions on adjudicated opposite-polarity and scope-split pairs | At least 95% | Unsolicited conflict suggestions turn on; otherwise only write-time links |
| Cross-principal proposals reaching a reviewer per day in the project's own use | At most 10 at the median | Whether an agent may decide reversible proposals (OD-27), and whether a verified merge check is studied |
| Which collaborator job is blocked most in a trial | Observed | A git-tracked bundle convention or the mesh first (OD-10) |

**Targets in S5.**

- Coordination read: 100 ms (+20 ms).
- Lost lifecycle events: 0 (no tolerance).
- Fleet consolidation: 95% (minus 5 points).

<a id="s6"></a>
## S6 · Prove the defaults and qualify 1.0

The defaults are the ones the evidence earned. Every component has a verdict. The contract is frozen under a written policy, and a 1.0 candidate waits for authorisation.

**Done when the stage:**

- The confirmatory study is published and the defaults match its result. If OD-03 was never funded the stage exits with its limit stated: no study, every automatic moment off by default, ablation verdicts from the retrieval evaluation only and labelled so, and a 1.0 candidate whose release note says that benefit is unproven. If a pilot was funded and the owners then decided against the confirmatory study, as the Stage 3 sizing gate allows, the stage exits with the pilot published, the credit the pilot earned and no more, every automatic moment off by default, and a release note that says benefit is unconfirmed.
- N of N components and always-on surfaces have an ablation verdict, at the level of evidence that exists.
- The accessibility audit has 0 failures and 5 new users complete the first run.
- The intent register has no entry marked 'No', and every re-evaluation is ruled.
- A 1.0 candidate waits for written authorisation.

<a id="item-6.1"></a>
### 6.1 The confirmatory study

- **Where:** The pre-registration of item 3.15; the maintainer binary
- **Why:** A12.1: paired runs against the baselines that are hard to beat
- **Done when:** The tested build and the policy are frozen before the run. The study runs at its registered size and is published whatever it shows; a null or inconclusive result completes it. If the owners decide after the Stage 3 sizing not to run it, the pilot is published in its place with that decision and its reason, and the item is complete with benefit stated as unconfirmed
- **Check:** The committed run with raw results; or the published pilot and the recorded decision
- **Areas:** A12 Evaluation and proof of value

<a id="item-6.2"></a>
### 6.2 A verdict for every component

- **Where:** `src/config/merge.rs:1211-1213` (the lexical, semantic and graph weights) and `:1321-1332` (the graph feature flags); the reranker; the vector arm; the graph rerank at `src/core/context.rs:4153-4165`; session-start content; pre-edit recall; anchors; decoder families
- **Why:** Signals are computed and unmeasured (C17)
- **Done when:** N of N components end in improvement, regression, trade-off or tie; what does not win is off by default
- **Check:** The ablation table
- **Areas:** A12 Evaluation and proof of value, A03 Retrieval, indexing and derived signals

<a id="item-6.3"></a>
### 6.3 Defaults follow the evidence

- **Where:** Session-start content, budgets and automatic surfaces per task family
- **Why:** V12
- **Done when:** Each default cites its run; where the study is null, was never funded, or was not run after a pilot, every automatic moment is off by default and explicit packs remain. A moment whose pilot arm was positive is offered at setup with the pilot cited and labelled unconfirmed
- **Check:** A defaults table with a citation per row
- **Areas:** A04 Context delivery, A12 Evaluation and proof of value, A14 Governance and product direction

<a id="item-6.4"></a>
### 6.4 Proof and case review

- **Where:** UI-15; the personal retrieval evaluation over the arcs of item 2.23 and saved Pack Lab queries; `trial.import`
- **Why:** A user should see whether memory helps on their own work, without a fake number
- **Done when:** Observed counts and controlled comparisons are separate panels with evidence badges; the personal figure appears at 20 cases or more; with it, all seventeen interfaces and all eleven moments are served
- **Check:** Open it with 3, 20 and 200 cases
- **Areas:** A12 Evaluation and proof of value, A11 Human experience and steering

<a id="item-6.5"></a>
### 6.5 The accessibility audit, the first-run test and the unprompted-use probe

- **Where:** The console and the terminal; a scripted agent given only the 500-token description
- **Why:** A11 and L9 cannot pass 8 on the authors' word, and v1 measured completion where the standard asks whether people keep it and whether agents choose it (astra, neon, opus)
- **Done when:** A WCAG 2.2 AA audit has 0 failures; 5 new users complete the first run and are asked after two weeks whether they kept it; the scripted agent is observed over 20 tasks for unprompted use of the loop; the owners score delight on one slice in five
- **Check:** The audit; the test record; the probe transcript
- **Areas:** A11 Human experience and steering, A08 Agent contract and integration

<a id="item-6.6"></a>
### 6.6 The contract is frozen under the compatibility policy

- **Where:** The core tier of the registry; schema ids with a content hash; the delivery record and bundle formats (OD-22); the commands item 3.10 left unconverted
- **Why:** Payload shapes change today under fixed schema ids (gap C5)
- **Done when:** A change to a frozen shape fails a gate unless the id changes; every remaining command is registered or retired from dispatch; a scripted agent recovers from each of the 20 most frequent failure codes in one further call
- **Check:** A mutation probe on one schema; the recovery script
- **Areas:** A08 Agent contract and integration, A14 Governance and product direction

<a id="item-6.7"></a>
### 6.7 Consolidation and retirement, by authorisation

- **Where:** A side-store rebuild rehearsal over the real stores (OD-23); a retirement batch (OD-05)
- **Why:** Both are one-way doors
- **Done when:** The rehearsal shows 0 unexplained differences and an exercised recovery; a batch lists zero-caller evidence per file
- **Check:** The rehearsal report; the ledger
- **Areas:** A02 Knowledge store and durability, A14 Governance and product direction

<a id="item-6.8"></a>
### 6.8 The project uses its own product

- **Where:** `CLAUDE.md` lane lessons as memories with checks, on the `lane doctor` of item 2.25; the project's own fleet on the coordination records of item 5.1
- **Why:** The project keeps its lessons as 1,600 lines of prose (S01)
- **Done when:** Its agents begin with `ee orient`; its own proof panel is reported; a month of its fleet's claims and handoffs is reported with the count of duplicate claims
- **Check:** The guidance size; the panel; the month's report
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction, A10 Coordination and sharing

<a id="item-6.9"></a>
### 6.9 An anchor lens for editors, if the evidence asks for it (off the critical path)

- **Where:** A language-server endpoint over `recall --path`
- **Why:** One protocol reaches every editor (O)
- **Done when:** Built only if anchored memories win their ablation
- **Check:** The ablation row
- **Areas:** A11 Human experience and steering

<a id="item-6.10"></a>
### 6.10 The 1.0 candidate

- **Where:** The release recipe
- **Why:** Scope and contract must close
- **Done when:** A candidate with its verdict, signature checks and recovery evidence, for the platforms and formats actually shipped, waits for authorisation
- **Check:** Install on clean machines of each target
- **Areas:** A13 Engineering, verification and delivery, A14 Governance and product direction

<a id="item-6.11"></a>
### 6.11 Learning over time, measured

- **Where:** The scale harness and the retrieval evaluation, replayed over 100 seeded sessions with outcomes and upkeep
- **Why:** A05.1 asks that usefulness rises with use, and no stage measured it (neon, astra)
- **Done when:** Retrieval quality on the acceptance set is reported at sessions 1, 50 and 100 of the replay
- **Check:** The committed run
- **Areas:** A05 Learning, curation and maintenance, A12 Evaluation and proof of value

<a id="item-6.12"></a>
### 6.12 The audit chain verifies incrementally

- **Where:** The mutation log; `ee audit verify --since-checkpoint`
- **Why:** A07.6 asks for a bounded verification time at scale, and no gate measured it (neon, opus)
- **Done when:** Verification since the last checkpoint is timed on a log of 10 million rows
- **Check:** Committed samples
- **Areas:** A07 Traceability and explanation

**Measurement gates in S6.** A gate decides a choice the evidence cannot settle yet.

| Metric | Threshold | Decides |
|---|---|---|
| Confirmatory study, per registered task family and against each baseline: observed success gain, paired 95% lower bound, one-sided 95% upper bound on paired losses | At least the registered minimum effect, above 0, and at most the registered harm tolerance (5 points and 2% unless the owners register other values before the acceptance set is opened) | Each automatic moment stays on by default for that family; otherwise the stop rule turns it off and explicit packs remain |
| Tokens per solved task against the no-memory arm | At most 1.10 times | The budget defaults |
| Flag-only against withhold-on-missing and withhold-on-drift | Harm falls by at least 1 point with fewer than 0.5 points of rescues lost | Whether to ask the owners to change the I-30 default |
| Precision of the 'test passed after the fix' label on 30 audited arcs | At least 85% | Whether the personal retrieval figure is shown |
| Side-store consolidation over the real operator stores: unexplained differences, and time at store L | 0, and at most 60 s | Whether consolidation is offered (OD-23) |
| Binary size added by the console | At most 1 MB | Whether the console ships in the default binary or as an optional asset |
| Incremental chain verification on 10 million rows | At most 1 s | How often checkpoints are taken |
| Scripted agent recovery from the 20 most frequent failure codes | 20 of 20 in one further call | Which error payloads are rewritten before the freeze |
| Unprompted use of the loop by a scripted agent over 20 tasks, and new users who kept ee after two weeks | Observed, reported with n | Whether Delight and A08 may claim that agents choose it and people keep it |

**Targets in S6.**

- Fleet p99 within 2.0 times the single-agent p99 (+0.5).
- Release lag: no more than one stage behind `main` (no tolerance).
- First-run completion by new users: 5 of 5 (minus 1).

<a id="owner-decisions"></a>
## Owner decisions

The choices only the owners can make. Each has the review's recommendation, how strongly it holds, what a wrong guess would cost, and a need score from 0 (any contributor could decide) to 10 (it waits for the owners).

<a id="od-01"></a>
### OD-01 Licence metadata against the rider: `Cargo.toml:27` says `license = "MIT"` and `LICENSE` carries a rider

- **Recommendation (strong):** Make the metadata match the licence text. What the rider intends is the owners' to say.
- **Cost of a wrong guess:** A wrong licence signal to adopters, on every published artifact.
- **Need:** 10 of 10

<a id="od-02"></a>
### OD-02 A first release after Stage 1, decoupled from closing the bridge plan, then one per green stage (I-52, I-53)

- **Recommendation (strong):** Authorise the exact candidate, tag, assets and channels once Stage 1's tested candidate exists (item 1.20). Send users to the installer, not to the old updater.
- **Cost of a wrong guess:** The newest release stays 792 commits behind the reviewed tree, with a read path that runs workspace code, trust by omission and an update that checks no signature. A bad release rolls forward.
- **Need:** 10 of 10

<a id="od-03"></a>
### OD-03 Spend and task consent for the paired benchmark; and the minimum useful effect, the harm tolerance and the design alternative to register after the pilot

- **Recommendation (strong on running it; the budget is the owners'):** Fund the baseline pilot and the paired pilot. Register a 5-point minimum effect and choose the harm tolerance knowingly: at a true gain of 7 points and true losses of 1%, a 2% bound needs about 1,000 tasks per family and a 3% bound about 400, for one family against one comparator (section 2.10). The size of the whole decision, with both comparators, comes from the paired outcomes of the pilot and is committed before any confirmatory spend; register its target probability with the tolerance. A decision after that sizing not to run the confirmatory study is a valid exit: the pilot is published and benefit is stated as unconfirmed. The pilots block no engineering item.
- **Cost of a wrong guess:** Without it the central claim stays unproven, and both automatic moments become opt-in at the Stage 3 gate. With a rule that the plausible rates cannot pass, a real gain reads as a failure.
- **Need:** 10 of 10

<a id="od-04"></a>
### OD-04 Retention and the audit split (I-27, I-38), in two halves. The split: read and delivery records leave the permanent chain. The windows: delivered text, compact records and the journal

- **Recommendation (strong on the split, moderate on the windows):** Rule the split before item 3.6 ships it at Stage 3: an event left out of a hash chain cannot be put back at its position. Until then keep chaining every event class the chain receives today. Record new deliveries now and expire nothing until the windows are ruled; then pilot 30 days of exact text and 90 days of compact records. Leave existing data alone; prune nothing that exists today without a ruling and a side-store recovery.
- **Cost of a wrong guess:** Until the split is ruled, a read that appends a chained row keeps its lock, and the rows that credit lock-free reads hold. Until the windows are ruled, delivery records only grow, measured and shown in `status`. After them, a question older than the window gets a compact answer only, and pruning cannot be undone.
- **Need:** 10 of 10

<a id="od-05"></a>
### OD-05 A relief valve for the no-deletion rule (I-45)

- **Recommendation (strong):** Keep the rule. Add a retirement ledger: agents propose removals with zero-caller evidence and a consumer census, and the owners approve a batch in one written act.
- **Cost of a wrong guess:** Without it, superseded paths stay in the tree and 'one path per job' keeps a named edge. With it, a bad batch is restored from git.
- **Need:** 10 of 10

<a id="od-06"></a>
### OD-06 What unattributed `human_explicit` rows become (I-22, I-35)

- **Recommendation (strong for new writes, moderate for the legacy policy):** Keep the recorded class. Show a computed effective class beside it. Decide the policy after the Stage 3 shadow census and pack diff; enforce it at Stage 5 (item 5.14) with a one-time attest-in-batch review.
- **Cost of a wrong guess:** Too strict: lessons a person really wrote lose authority until attested. Too loose: agent text keeps the top class.
- **Need:** 9 of 10

<a id="od-07"></a>
### OD-07 What counts as proof of a human act; whether a same-account confirmation may serve over SSH; and whether a native verifier is built beside the browser ceremony

- **Recommendation (strong on rejecting TTY and key-file proofs, moderate on the ceremony; neon would build native presence from the start):** A passkey with user verification on a `localhost` origin for the top tier and one-way doors, which the terminal opens as a single approval page. Elsewhere, record the real assurance and withhold the elevation unless policy accepts it. Build a native verifier (Touch ID, Windows Hello, polkit) behind the same interface only if the Stage 4 gate shows the browser hop fails or takes more than 10 s.
- **Cost of a wrong guess:** Too weak: an agent approves its own rise in authority. Too strong: every approval costs friction, a terminal-only owner needs a browser hop, and SSH-only owners cannot attest. No ceremony is a boundary against a process under the same account.
- **Need:** 9 of 10

<a id="od-08"></a>
### OD-08 A written compatibility policy in place of 'no users, no shims' (I-49)

- **Recommendation (strong):** Compatible within a minor series for the core operations, with one release of notice for a break; schema ids carry a content hash. Rule it before the first alias ships at Stage 2; until then the plan renames nothing.
- **Cost of a wrong guess:** Slower breaking changes before 1.0. Reversible until 1.0.
- **Need:** 9 of 10

<a id="od-09"></a>
### OD-09 How a commit gets a verdict before `main`, where the ledger lives, and whether any compile may run locally (I-46, I-47, I-48)

- **Recommendation (strong on the mechanism, moderate on latency):** Verify the tip tree of each push through the existing lane; keep verdicts in the proof-broker ledger, an ignored path, and move them to a notes ref only on this ruling; add a post-landing watcher. Make the pre-push set required only if the Stage 2 gate passes at the measured landing rate; otherwise the watcher is the gate of record. Open a queue ref, a local exception or a native builder only after measurement.
- **Cost of a wrong guess:** 1,013 commits landed in 31 days, 20 in the busiest hour. A required pre-push verdict that takes longer than the gap between landings refuses most pushes; an advisory one leaves `main` red until the watcher reports.
- **Need:** 8 of 10

<a id="od-10"></a>
### OD-10 Sharing transport and scope (I-09, I-10)

- **Recommendation (moderate; a two-clone bundle prototype would tip it):** One signed format with the whole lifecycle. A signed offline bundle first. A git-tracked bundle directory as an opt-in convention. The mesh opt-in and held to two hosts.
- **Cost of a wrong guess:** Private knowledge committed to a repository cannot be recalled from its history; or the 66,000-line mesh stays create-only.
- **Need:** 8 of 10

<a id="od-11"></a>
### OD-11 Where a new store lives, and what a worktree resolves to

- **Recommendation (moderate; the scripted clone, move, rename and worktree matrix would tip it):** The workspace, self-ignoring through `.ee/.gitignore`. A user-data location as an opt-in. A worktree uses the main checkout's store only when enrolled.
- **Cost of a wrong guess:** A private store staged by accident, or a store that does not follow a moved project. A two-way door for new stores.
- **Need:** 7 of 10

<a id="od-12"></a>
### OD-12 The witness for 'the CLI is useful' (I-08), and whether the console or the collaborator comes first

- **Recommendation (moderate; neon would also require a positive pilot before the console, opus would not):** Witness: the Stage 3 exit without the pilot (the loop and the correction work as written, budgets measured, the retrieval gate holds). Console at Stage 4, sharing at Stage 5. The cheapest way to lift the cap a stage earlier is to pull the offline bundle (item 5.3) into Stage 4.
- **Cost of a wrong guess:** The collaborator and the coordinator stay unserved for one more stage, which holds L1 and A10 at 4 through Stage 4. Swapping the stages delays the owner's console instead.
- **Need:** 7 of 10

<a id="od-13"></a>
### OD-13 The defaults of the two automatic moments, session start and before an edit, before the evidence exists

- **Recommendation (moderate):** Session start: a screened, recorded pointer of at most 200 tokens, on by default, previewed at setup, compared against no pointer and a 600-token orientation in the pilot. Before an edit: recall stays on at 400 tokens, screened and recorded, compared against off in the pilot. Both are named exceptions to V12 that end at the Stage 3 gate; from there each moment is on by default only where its own arm was positive, and opt-in otherwise.
- **Cost of a wrong guess:** Installed users have budgets of 1,200 and 400 tokens today, so any choice is a visible change. Too little may cost tasks; too much costs tokens on every session and every edit.
- **Need:** 6 of 10

<a id="od-14"></a>
### OD-14 Whether setup recommends a resident service, and whether a per-user engine is built

- **Recommendation (strong on no first-call start; neon would build the per-user engine now, sol would keep the per-workspace mode while demand is measured):** Decide by both halves of the gate: preselect the service only if the cold path misses 1.5 times its budgets and the warm per-workspace mode meets them within 400 MB and near-zero idle CPU. Never start a process on a first call. Build a per-user engine only on measured demand.
- **Cost of a wrong guess:** A background process nobody asked for; or a default path that misses its latency targets.
- **Need:** 5 of 10

<a id="od-15"></a>
### OD-15 A private delivery mode, and what happens when a receipt cannot be written

- **Recommendation (moderate):** Offer a preview that leaves no receipt, and an explicit private delivery. When a receipt cannot be committed, on a full disk or with the write lock held past the receipt deadline, release a delivery in the best-effort record mode with `delivery_unrecorded` by default, and answer every other request, one that carries an operation key among them, with a retryable busy reply and no text under either policy; offer a strict policy that withholds, and that also syncs the receipt to disk before release, once its own sync tests pass.
- **Cost of a wrong guess:** Default release: a delivery that the reach query cannot find, though the payload says so. Strict by default: a full disk or a busy writer takes memory away from sessions.
- **Need:** 6 of 10

<a id="od-16"></a>
### OD-16 Whether `stale` and `outdated` count as harm

- **Recommendation (moderate):** They do not lower accuracy standing. They propose a validity or condition change, and they pass the same rate limit and quarantine as every negative signal. `harmful` keeps its heavier weight, on usefulness standing (I-23).
- **Cost of a wrong guess:** Counting them as harm punishes a memory for the code moving. Not counting them leaves a stale memory ranked until reviewed.
- **Need:** 5 of 10

<a id="od-17"></a>
### OD-17 Whether a person's note carried in a later delivery is inside 'not a chat shell' (I-01)

- **Recommendation (moderate):** Yes, as a scoped owner note queued for the session's next request, with provenance, expiry and a dismiss state, in its own section, never promoted automatically.
- **Cost of a wrong guess:** Too loose: the notes become a message channel. Too strict: 'correct once' has no way to reach an agent that is working now.
- **Need:** 5 of 10

<a id="od-18"></a>
### OD-18 Rulings that make the rule text match practice: ADR 0012 (I-15), the mutation risk table (I-24), ADR-before-subsystem (I-50), the surface checklist (I-57), the five metrics (I-11), and the interim read-path screen (I-12)

- **Recommendation (strong):** Adopt the six restatements in section 3.
- **Cost of a wrong guess:** None beyond the record; without them the rule text keeps contradicting the code.
- **Need:** 6 of 10

<a id="od-19"></a>
### OD-19 Whether agents' corroboration alone may raise a memory to Verified

- **Recommendation (strong on the default):** Off by default. If enabled, require two or more independent origin families and an explicit owner policy.
- **Cost of a wrong guess:** Manufactured consensus: two agents fed one transcript promote a false lesson.
- **Need:** 7 of 10

<a id="od-20"></a>
### OD-20 A crate split and stable Rust (I-19)

- **Recommendation (strong):** Keep one package. Split along a boundary only when a timing trace shows it excludes at least half of the front-end and codegen time of typical edits.
- **Cost of a wrong guess:** Splitting early turns about 1,800 crate-private items into API for no measured gain. Waiting costs nothing while the back-edges stay cut.
- **Need:** 4 of 10

<a id="od-21"></a>
### OD-21 The embedder path (I-17): positioned reads and a compact tokenizer upstream, the coordinated stack upgrade, and a smaller default model

- **Recommendation (moderate):** Do the upstream change behind the probe gate. Qualify a smaller model only through the held-out retrieval gate, with its own identity, index and a migration that does not re-embed on a first command.
- **Cost of a wrong guess:** A stack upgrade that destabilises the lane; or a model switch that silently lowers recall.
- **Need:** 5 of 10

<a id="od-22"></a>
### OD-22 Freezing the delivery record and the signed bundle as durable formats

- **Recommendation (moderate):** Version both from the start; freeze them only at 1.0, after the two-host and replay gates pass.
- **Cost of a wrong guess:** A frozen format that cannot carry a needed fact is a one-way door for every peer and every stored receipt.
- **Need:** 7 of 10

<a id="od-23"></a>
### OD-23 A consolidation rebuild for existing stores

- **Recommendation (strong):** Only after a side-store rehearsal over the real operator stores shows no unexplained difference and an exercised recovery; snapshot first.
- **Cost of a wrong guess:** One-way for the store format. Two of 22 operator stores already failed to open in stock SQLite (C16).
- **Need:** 8 of 10

<a id="od-24"></a>
### OD-24 The owners' own tool adapters and fleet probes leave the default build

- **Recommendation (strong):** Move them behind `ee observe` adapters and into the maintainer binary.
- **Cost of a wrong guess:** The owners install one adapter. Without the move, coordination works only on one person's machine.
- **Need:** 6 of 10

<a id="od-25"></a>
### OD-25 An in-product holdout that withholds context from a share of live sessions

- **Recommendation (strong):** Do not build it. Revisit only for an organisation with hundreds of similar sessions a week that asks for it.
- **Cost of a wrong guess:** None from not building it: at one workspace's volume it cannot reach a verdict, and it costs the user context meanwhile.
- **Need:** 2 of 10

<a id="od-26"></a>
### OD-26 Whether ee carries an agent's question to a person and the answer back (I-01)

- **Recommendation (moderate; kimi would design the response sheet now, opus would cut it):** Do not build it. No supported harness emits a typed question or accepts an answer, and the channel would put ee inside the loop. Revisit when a harness exposes both ends. An owner note (OD-17) covers reaching a working agent.
- **Cost of a wrong guess:** Building it early ships a sheet whose answers nobody receives. Not building it leaves agents asking in their own transcript, as today.
- **Need:** 5 of 10

<a id="od-27"></a>
### OD-27 Whether an agent may decide another principal's reversible proposals

- **Recommendation (strong on the default):** Off by default. If enabled: only proposals whose effect is reversible and stays within one tier and scope, never by the proposer, and never for authority, scope, tombstone or share.
- **Cost of a wrong guess:** Off: every cross-principal proposal waits for a person, and the Stage 5 gate counts them. On: two agents can approve each other's changes of meaning.
- **Need:** 6 of 10

