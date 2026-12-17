# Devpost page: copy source

Paste each section below into the matching Devpost field. Outline from [`blueprint.md`](../blueprint.md) §11.2.

> **Before pasting**, replace every `TODO(team)` (search this file for `TODO`). Open items: video link, gate GIF, measured time-saved numbers (benchmark), and team names. Then click every link from an incognito window (§11.1 "Done when").

---

## Tagline

Know what your competitors changed. Decide what it means. €0 per run.

## Inspiration

Early-stage founders and solo CMOs check competitor pricing pages and homepages by hand: open tabs, try to remember what changed, compare by eye, update the battlecard. It goes wrong in two ways. **Signals get missed**: a €2 per-seat price rise or a removed free plan disappears inside a redesigned page. And when a change *is* spotted, founders often **overreact**: they match a price cut or copy a feature claim that turns out to be a temporary promo, an A/B test or a reworded sentence.

We wanted an agent that does the tedious part (finding what changed) and refuses to do the part that belongs to the founder (deciding what it means).

## What it does

CounterDiff runs a 5-stage pipeline. Stages 1–2 are plain Python and cost 0 tokens; AI models only ever see the changed text, and nothing strategic is generated until the founder has decided.

1. **Public snapshot ingest.** Fetches public B2B pages (robots.txt respected, SSRF-guarded, personal data scrubbed), or loads one of three synthetic demo scenarios, or takes pasted page text.
2. **Noise-filtered structural diff.** Block-level diff of the old and new page, with cookie banners, timestamps and boilerplate masked, and a materiality score per change. **If nothing material changed, the run stops here at 0 tokens.**
3. **Signal classification.** One free-tier AI call on the changed chunks only. Each signal must come with verbatim quotes and a "Why you might ignore this" counter-interpretation; a deterministic verifier checks every quote against the diff.
4. **Strategic Stance Gate.** A hard pause enforced by the server. For each signal, the founder gives a blind gut verdict, then sees the AI's read next to the counter-argument, then picks a verdict, a stance (Ignore, Match, Counter-Position, Double Down) and a one-sentence rationale.
5. **Stance-conditioned synthesis.** A second free-tier call drafts battlecard entries and landing-page copy for the approved threats only, shaped by the founder's stance and rationale. Every draft stays a `DRAFT` until reviewed, and every step lands in a hash-chained Decision Audit Log.

`TODO(team): add the gate GIF here (Step A blind verdict → Step B reveal → Step C stance).`

## How we built it

![CounterDiff architecture](https://raw.githubusercontent.com/CloaXy14/CounterDiff/main/docs/architecture.png)

- **Deterministic first, AI last.** Fetching, extraction, PII scrubbing, diffing, materiality, quote verification, provenance, token counting, the gate and the audit log are plain Python. Classification and drafting are the only jobs given to an AI model.
- **The AI never authors provenance.** Source URLs, section labels, snapshot hashes and quotes come from the diff, not from model output.
- **Free-tier router.** Raw REST calls to free tiers only (Groq, Google AI Studio, optional OpenRouter `:free`, local Ollama), with a fallback chain, circuit breakers, per-run token caps, one schema-repair retry, and a labelled Cached Replay when every provider is exhausted. The backend refuses to start if a paid model or a non-zero price is configured, and `test_free_only_policy.py` checks it in CI.
- **Stack:** FastAPI + Pydantic + SQLite on Render (Frankfurt), React + Vite + Tailwind SPA on Vercel, Docker Compose for local runs, GitHub Actions CI with gitleaks, ruff, strict mypy, pytest, vitest and a Playwright end-to-end test.

## Human judgment by design

The gate is in the middle of the workflow, after the AI has read the evidence and before anything strategic exists. It is built to make the founder think, not to click faster:

- **Blind first.** The founder records a gut verdict on the raw diff before the AI's opinion is shown. The API refuses to change it afterwards.
- **The case against, at equal weight.** Every AI claim comes with a mandatory "Why you might ignore this" card, side by side (and shown first on mobile).
- **No rubber stamps.** A real one-sentence rationale is required; generic text ("ok", "looks good") and text copied from the AI are rejected by the server.
- **Decisions change the output.** Only Material Threats reach the second AI call; the founder's stance changes the talk track, and their rationale is printed on every card ("Because you decided: …"). "Needs more evidence" produces a checklist instead of copy.
- **Measured, not optimized.** Gut→final change rate, overrides, unverified-quote overrides and time per signal are logged per run.

Full write-up: [Human Judgment](https://github.com/CloaXy14/CounterDiff/blob/main/docs/human-judgment.md)

## Time saved

`TODO(team, after the benchmark): headline numbers from docs/time-saved-report.md (median manual vs CounterDiff time per scenario, Δ %, recall / false positives). Generated by scripts/benchmark_report.py; do not type numbers by hand.`

Time at the Stance Gate is deliberately not optimized: the report shows it separately.

Full report: [Time-Saved Report](https://github.com/CloaXy14/CounterDiff/blob/main/docs/time-saved-report.md)

> The time-saved figures come from a small benchmark (3 participants, synthetic scenarios) and should be read as indicative.

## Frugality

- **0–2 AI calls per run.** A full run makes 2 calls; if the founder marks nothing as a threat, 1; if nothing material changed (scenario S3), **0 calls and 0 tokens**.
- **Diff-only prompts.** Only changed chunks above the materiality threshold are sent, never whole pages — cutting tokens vs clean text / raw HTML by **80.4% / 94.7%** on S1, **84.5% / 96.0%** on S2, and **100.0% / 100.0%** on S3 (measured `n=5` per scenario in [`docs/ai-disclosure.generated.md`](https://github.com/CloaXy14/CounterDiff/blob/main/docs/ai-disclosure.generated.md)).
- **Hard caps per run:** 5,000 input tokens for Call #1, 4,000 for Call #2, 13,500 tokens in total. Measured live Groq medians (`openai/gpt-oss-120b`, `n=5`): **3,169 prompt / 2,010 completion** (`5,179` total) on S1, **3,758 prompt / 2,441 completion** (`6,199` total) on S2, and **0** on S3.
- **€0.00 per run**, shown live in the Frugality Meter. No paid API, paid plan or credits are used at runtime.
- **Bring your own free key** (kept in browser memory only), **Cached Replay**, or **fully local** with Ollama.

## Responsible AI

- **Public data only.** CounterDiff reads public pages, respects robots.txt (RFC 9309), stops at bot walls instead of bypassing them, sends no cookies, and identifies itself as `RivalDiffBot`.
- **Data minimization.** Personal data found on pages is scrubbed before storage or any AI call; only changed chunks leave the server; runs are deleted after 7 days or on request.
- **Provider caveats, with dated quotes.** Free AI tiers may keep and review prompts; the founder is warned under every text field that is sent to a model, and can self-host with Ollama. **Known open issue:** Google's terms allow only its paid services for apps offered to users in the EEA, Switzerland or the UK, and our demo keeps a free-tier Gemini key as a backup behind Groq. We have not resolved this; a real launch would need the paid tier or no Gemini.
- **18 failure modes documented**, from A/B tests and regional pricing to prompt injection, each with its status (Built / Partial / Documented).
- **Limitations:**

> CounterDiff compares public web pages; it cannot see prices behind logins, in images or PDFs, or on pages that only render with JavaScript (paste mode covers those). It cannot tell an A/B test or a regional price from a permanent change with a single fetch, so it says so explicitly and asks you to decide. Its AI classifications come from free-tier models that make mistakes; every quote is checked against the source, but interpretations are opinions, and its self-reported confidence is not calibrated. Severity is relative to the positioning you enter. Copy suggestions are drafts that may need legal review before publication, especially if they name a competitor. The time-saved figures come from a small benchmark (3 participants, synthetic scenarios) and should be read as indicative.

Full write-up: [Responsible AI](https://github.com/CloaXy14/CounterDiff/blob/main/docs/responsible-ai.md)

## AI Disclosure

| Model | Provider | Role | Plan |
|---|---|---|---|
| `openai/gpt-oss-120b` (open-weight) | Groq | Primary for both calls | Free tier |
| `gemini-3.1-flash-lite` | Google AI Studio | Fallback #1 | Free tier |
| `gemini-3.5-flash-lite` | Google AI Studio | Fallback #2 | Free tier |
| `qwen/qwen3.8-27b` (open-weight) | Groq | Fallback #3 | Free tier |
| `qwen3:8b` (open-weight) | Ollama (local) | Self-host option | Local |
| — | Deterministic Python | Ingest, diff, verifier, gate, validators, template fallback | 0 tokens |

Across `n=5` live repeats per scenario on Groq free tier (`€0.00`), runs averaged **2.0 calls/run** on S1 (`5,179` median total tokens) and S2 (`6,199` median total tokens), and **0.0 calls / 0 tokens** on S3. Development-time AI tools are listed in the full statement.

Full statement: [AI Disclosure](https://github.com/CloaXy14/CounterDiff/blob/main/docs/ai-disclosure.md)

## Challenges we ran into

- **Free models break structured output.** On the enterprise-pivot scenario, free models regularly returned more chunk IDs than the schema allows or invalid JSON. We added one schema-repair re-prompt in the router and a deterministic template fallback, so a bad answer never reaches the gate.
- **Models retired mid-hackathon.** Google retired `gemini-2.5-flash` and `gemini-2.5-flash-lite` for new keys during the build; we moved to `gemini-3.1-flash-lite` / `gemini-3.5-flash-lite` and re-recorded the replay fixtures.
- **Keeping a free server safe.** An open "fetch this URL" endpoint is an SSRF risk; we built per-hop re-validation, IP pinning, port and private-range blocks, and request-size caps.
- **A gate that is more than a button.** Making the human step meaningful (blind first, counter-argument at equal weight, rationale checks, stance fidelity) took more design work than any AI call.

## Accomplishments that we're proud of

- A run with no material change costs **0 tokens**, and every run costs **€0.00**.
- The human checkpoint is **enforced by the server**: a modified client cannot skip it or inject unapproved signals into the second AI call.
- Every quote the founder sees is **checked against the source**, and every decision is in a **hash-chained, verifiable audit log**.
- Judges can test it **without any key**: one-click demo scenarios, Cached Replay and template synthesis.

## What we learned

- Most of the work in an "AI agent" is the deterministic code around the model: extraction, diffing, validation and fallbacks.
- Free tiers change fast (quotas, model retirements, data terms); the router has to expect it.
- Human-in-the-loop only works if the human's input visibly changes the output.

## What's next

- Scheduled watching via GitHub Actions, with a weekly Slack digest of new signals.
- Double fetch a minute apart to flag A/B-tested blocks automatically.
- Wayback Machine baselines, so a first run has something to compare against.

## Try it out

- **Live demo:** https://counterdiff.vercel.app (backend: https://counterdiff.onrender.com; first load may take ~45 s while the free server wakes up)
- **Demo video:** `TODO(team): YouTube link`
- **Code:** https://github.com/CloaXy14/CounterDiff
- **Judge quickstart (all paths €0):** https://github.com/CloaXy14/CounterDiff/blob/main/docs/judge-quickstart.md
- **French documentation (EN summary):** https://github.com/CloaXy14/CounterDiff/blob/main/docs/fr/README.fr.md

## Built with

python, fastapi, pydantic, react, vite, tailwind, sqlite, groq, gemini, ollama, render, vercel

## Team & eligibility

`TODO(team): names and roles.`

Built at HETIC for the AI Agents for Founders Challenge 2026. All members are 18+ higher-education students.
