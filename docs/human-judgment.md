# Human Judgment by Design

CounterDiff is built so that **the agent drafts and the founder decides**. Between reading the evidence and producing anything strategic, the run stops at the **Strategic Stance Gate**. The founder judges each signal before seeing the AI's opinion, then sees the AI's claim and the case against it side by side, and must choose a verdict and explain it in their own words. No battlecard or copy draft exists until every signal has a recorded decision, and the server enforces this, not just the UI.

Every statement below describes the code as built (checked against `main` on 2026-12-12). Where the design spec ([`blueprint.md`](../blueprint.md) §6) is not built, this document says so.

- [Who does what: agent vs founder](#who-does-what-agent-vs-founder)
- [The gate, step by step](#the-gate-step-by-step)
- [Why the gate looks like this](#why-the-gate-looks-like-this)
- [What the server enforces](#what-the-server-enforces)
- [How the decision shapes the output](#how-the-decision-shapes-the-output)
- [Cognitive metrics](#cognitive-metrics)
- [Limits](#limits)

## Who does what: agent vs founder

| Stage | Deterministic code (0 tokens) | AI model (free tier) | Founder |
|---|---|---|---|
| 1. Ingest | Fetches public pages (robots.txt, SSRF guard), extracts blocks, scrubs PII | — | Chooses competitors and URLs, enters positioning |
| 2. Diff | Aligns blocks, masks noise, scores materiality; stops at 0 tokens when nothing is material | — | — |
| 3. Classification | Checks every quote against the diff, computes evidence strength, copies provenance | Call #1: proposes signals with a change type, severity, confidence and a mandatory "Why you might ignore this" counter-interpretation | — |
| 4. Stance Gate | Holds the run in `AWAITING_HUMAN_REVIEW`, validates every decision, logs everything | — (nothing is generated here) | Gut verdict, final verdict, stance, rationale, optional overrides of the AI's change type and severity |
| 5. Synthesis | Builds the input from stored decisions only, checks stance fidelity, flags numbers and comparative claims | Call #2: drafts battlecard entries and copy for **Material Threats only** | Accepts, edits or rejects each draft |
| Audit | Hash-chained log of every event, exported as JSON and Markdown | — | Owns the record |

The AI never authors provenance: `source_url`, `section_label`, snapshot hashes and quotes shown as evidence come from deterministic data.

## The gate, step by step

For every signal the AI proposes, plus any diff chunk the founder promotes from the "Not analyzed by AI" list:

1. **Step A: evidence first (AI read hidden).** The founder sees only the verbatim before/after diff and records a gut read: *threat*, *noise* or *unsure* (keys `1`, `2`, `3`). The AI's classification is not rendered in the page until this step is done (`Gate.tsx`: Step B and C are "strictly NOT rendered until Step A is resolved"). The founder may skip the blind step; the skip is recorded.
2. **Step B: AI read and counter-interpretation, side by side.** The AI's claim and the amber "Why you might ignore this" card have equal width on screens ≥ 768 px. On mobile the counter-interpretation is stacked **first**, so the skeptical view is read before the alarming one. The counter card names the alternative explanation (e.g. A/B test, temporary promotion, regional variation) and how to confirm it ("Confirm by: …"). Each quote carries a verification badge, and the deterministic evidence strength is shown next to the model's self-reported confidence, with an overconfidence warning when the gap exceeds 0.35. Self-reported confidence above 0.9 is lowered to 0.9 unless the cited chunks span at least 2 sections or 2 URLs; the overconfidence warning still uses the model's original score.
3. **Step C: decide.** The founder picks a final verdict: **Material Threat**, **Ignore (noise)** or **Needs more evidence**. A Material Threat also needs a stance: **Ignore**, **Match**, **Counter-Position** or **Double Down on Differentiator**. Selecting a stance shows a fixed trade-off card (upside, downside, best when; `frontend/src/content/stances.ts`). The founder writes a one-sentence rationale and may override the AI's change type or severity.
Below-threshold edits are never hidden: the sidebar has a collapsed "Minor changes (n)" list with their before/after text, next to "Not analyzed by AI".

4. **Submit.** Only when every signal is decided. A summary shows how many verdicts of each kind were given and on how many signals the final verdict differs from the gut read.

## Why the gate looks like this

| Cognitive risk | Countermeasure in CounterDiff | Measured as |
|---|---|---|
| **Anchoring / automation bias**: the founder adopts the AI's severity | Blind-first Step A; the API refuses to change a gut verdict once a decision is saved (409) | `gut_final_changed`, `gut_skipped` |
| **Panic / confirmation bias**: every change looks like a threat | The counter-interpretation is mandatory (a signal without one fails schema validation and never reaches the gate), has equal visual weight, and comes first on mobile | `verdict_mix` (share of noise / needs-more-evidence) |
| **Over-trust in fluent AI text** | Per-quote verification badge; a Material Threat on an unverified quote is blocked until the founder ticks a manual check; deterministic evidence strength next to model confidence; overconfidence warning | `unverified_overrides` |
| **Rubber-stamping** | A rationale is required for every verdict: 20–280 characters, at least 5 words, not a generic phrase ("ok", "agree", "looks good", "same as ai" …), and not copied from the AI's reasoning or counter-argument (fuzzy match ≥ 85 % is rejected) | `rationale_median_chars`, `rationale_rejections` |
| **Unclear trade-offs** | Fixed stance trade-off cards shown when a stance is selected | — |
| **Human input with no effect** | Stance and rationale go into Call #2 and are echoed on every output card ("Because you decided: …"); a stance-fidelity validator replaces any battlecard entry whose stance differs from the founder's | Stance mismatches are repaired, never shown |
| **Acting too early** | "Needs more evidence" is a first-class verdict that produces an evidence checklist instead of copy | Count of checklists on the Outputs screen |

## What the server enforces

The UI can be bypassed; the server cannot. These rules live in the API, not the frontend:

| Rule | Where | Response |
|---|---|---|
| The run state can only change through the state machine | `app/core/state_machine.py` | 409 `illegal_transition` |
| `POST /synthesize` before decisions are submitted | `routes_synthesis.py` + state machine | 409 |
| Gut verdict changed after the decision is saved | `routes_gate.py` | 409 "Cannot change blind gut verdict after decision is saved" |
| Stance missing on a Material Threat, or given on another verdict | `SignalDecisionIn` (`app/llm/schemas.py`) | 422 |
| Rationale too short, generic, or under 5 words | `SignalDecisionIn` | 422 |
| Rationale copied from the AI (fuzzy match ≥ 85 %) | `routes_gate.py` | 422 "Use your own words: why does this fit your buyers?" |
| Material Threat on an ungrounded quote without a manual check | `routes_gate.py` | 422 "This quote wasn't found in the source. Check the diff first." |
| Submitting with undecided signals | `routes_gate.py` | 422 "N of M decided" |
| Call #2 input built from the request body | Never: `orchestrator.py` reads Material Threat decisions from SQLite | — |

`backend/tests/integration/test_gate_enforcement.py` covers these rules, including that the Call #2 prompt contains no signal marked noise or needs-more-evidence.

## How the decision shapes the output

- **Only Material Threats reach Call #2.** If the founder marks nothing as a Material Threat, Call #2 is never made (the run ends in `COMPLETED_NO_ACTION`, 0 extra tokens).
- **The stance changes the talk track.** Call #2 receives each threat with its stance and rationale. The validator checks that every battlecard entry applies the founder's stance; a missing or mismatched entry is replaced by the deterministic template entry for that stance.
- **The rationale is visible on every card** as "Because you decided: …", next to the verified before/after quotes.
- **Needs more evidence → checklist, not copy.** Deferred signals get an evidence checklist on the Outputs screen.
- **Drafts stay drafts.** Every copy suggestion carries a `DRAFT` watermark until the founder accepts, edits or rejects it individually; numbers not found in the sources and comparative claims are flagged.
- **Everything is on the record.** Gut verdict, final verdict, stance, rationale, overrides, manual quote checks, time on signal and draft reviews are appended to a hash-chained audit log (`audit.json`, `audit.md`), checkable with `scripts/verify_audit.py`.

## Cognitive metrics

`compute_cognitive_metrics()` (`backend/app/core/audit.py`) computes these per run. They appear on the Audit screen ("Cognitive & Gate Metrics") and in `audit.json`:

| Metric | Meaning |
|---|---|
| `signals_total` | Signals at the gate (AI-proposed + founder-promoted) |
| `gut_final_changed` | Signals where the final verdict differs from the blind gut read |
| `gut_skipped` | Signals where the founder skipped the blind step |
| `overrides` | Signals where the founder changed the AI's change type or severity |
| `unverified_overrides` | Signals with an unverified quote that the founder marked as a threat or manually checked |
| `mean_time_per_signal_ms` | Mean time spent per decision |
| `verdict_mix` | Count of Material Threat / Ignore (noise) / Needs more evidence |
| `rationale_median_chars` | Median length of the saved rationales, in characters |
| `rationale_rejections` | Save attempts blocked by the rationale checks (too short, generic, copied from the AI, or the server rejecting the rationale), counted per signal by the gate and stored in the `decision_saved` audit event |

These are **reported, not optimized**: a faster gate is not the goal.

### Results from the benchmark sessions

> **TODO(team, after the benchmark sessions):** fill this table from the benchmark runs (protocol: [`docs/benchmark/protocol.md`](benchmark/protocol.md)) and the demo rehearsals. Do not type numbers by hand; take them from the runs' `audit.json` files.

| Scenario | Runs | Signals | Gut→final change rate | Not marked Material Threat | Overrides | Unverified overrides | Mean time per signal | Median rationale length | Rationale rejections |
|---|---|---|---|---|---|---|---|---|---|
| S1 Pricing overhaul | … | … | … | … | … | … | … | … | … |
| S2 Enterprise pivot | … | … | … | … | … | … | … | … | … |

S3 (noise only) never reaches the gate: it stops at the diff with 0 tokens.

## Limits

- **Rejection counts come from the browser.** The gate counts blocked save attempts and sends the count with the decision; a client that skips the gate UI (e.g. a script calling the API) reports 0, and reloading the page restarts the count for signals not yet saved. The share of signals not marked Material Threat is derived from `verdict_mix`.
- **The blind step can be skipped.** This is deliberate (founders may already have seen the page), but a skipped step removes the anchoring protection for that signal. Skips are counted.
- **Rationale checks catch lazy text, not bad reasoning.** A real sentence that is wrong still passes; the gate makes the founder think, it cannot think for them.
- **Severity is relative to the positioning the founder enters.** Vague positioning gives vague severity.
- **Small sample.** Cognitive metrics come from a small benchmark (3 participants, synthetic scenarios) and should be read as indicative.
