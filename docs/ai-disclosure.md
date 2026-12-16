# AI Disclosure Statement

RivalDiff uses free-tier and open-weight models at runtime for signal classification (Call #1) and stance-conditioned synthesis (Call #2). Fetching, HTML extraction, PII redaction, noise masking, block alignment, materiality scoring, citation verification, and the Strategic Stance Gate run in deterministic Python at 0 tokens.

No paid API, paid plan or credits are used at runtime; enforced by `test_free_only_policy.py`.

## Runtime Models

> **Benchmark status:** Live 5-repeat telemetry executed on **2026-12-16** via `scripts/measure_runs.py` (`make measure` profile: `n=5` repeats × `S1`/`S2`/`S3`, `0` replayed attempts, `€0.00` runtime cost). Full auto-generated table: [`docs/ai-disclosure.generated.md`](ai-disclosure.generated.md) · CSV: [`docs/benchmark/token_stats.csv`](benchmark/token_stats.csv) / [`token_runs.csv`](benchmark/token_runs.csv).

| Model | Provider | Role in RivalDiff | Plan | Calls per run | Tokens per run |
|---|---|---|---|---|---|
| `openai/gpt-oss-120b` (open-weight) | Groq | Primary for Call #1 (classification) and Call #2 (synthesis) | Groq free tier | 0–2 | Measured median: `3,169` prompt / `2,010` completion (`5,179` total) on `S1`; `3,758` prompt / `2,441` completion (`6,199` total) on `S2` |
| `gemini-3.1-flash-lite` | Google AI Studio | Fallback #1 for Call #1 and Call #2 (best S1 grounding in Dec 2026 recordings) (replaces retired `gemini-2.5-flash`) | Free tier (unpaid) | 0 unless fallback | Recorded replay baseline: `2,275` in / `1,107` out on `S1` |
| `gemini-3.5-flash-lite` | Google AI Studio | Fallback #2 for Call #1 and Call #2 (replaces retired `gemini-2.5-flash-lite`) | Free tier (unpaid) | 0 unless fallback | Recorded replay baseline: `2,936` in / `1,098` out on `S2` |
| `qwen/qwen3.8-27b` (open-weight) | Groq | Fallback #3 (replaces retired/404 `qwen/qwen3-32b`) | Groq free tier | 0 unless fallback | `0` in `S2`; invoked on `S1` #5 Call 2 after `429` (`1,016` / `1,988` prompt on invalid JSON attempts) |
| `meta-llama/llama-3.3-70b-instruct:free` (open-weight) | OpenRouter | Optional fallback (off in production) | `:free` model | 0 | — |
| `qwen3:8b` (open-weight) | Ollama (local) | Self-host option | Local, open-weight | 0–2 | Reported by local Ollama usage |
| — | — | Stages 1, 2, 4, citation verifier, synthesis validators, and template fallback | Deterministic Python | 0 | 0 |

### Measured Live Token Usage (`2026-12-16`, `n=5` per scenario, €0.00)

Source: [`docs/ai-disclosure.generated.md`](ai-disclosure.generated.md) (`GIT_SHA` = `9c5e6a4`, `0` replayed attempts, `1` run dropped to `0`-token `template_fallback` on `S1` #5 after a `429`):

| Scenario | Call | n | Prompt tok (med / p90) | Completion tok (med / p90) | Reasoning tok (med / p90) | Attempts (med) | Fallback rate | Latency ms (med) | Calls/run (mean) | Saved vs clean / raw HTML (med %) |
|---|---|---|---|---|---|---|---|---|---|---|
| `s1` | `call1` | 5 | `2136` / `5102` | `1192` / `2215` | `383` / `468` | 1 | 0.2 | 3158 | — | — |
| `s1` | `call2` | 5 | `1033` / `3004` | `815` / `1787` | `132` / `385` | 1 | 0.2 | 2527 | — | — |
| `s1` | `run` | 5 | `3169` / `8106` | `2010` / `4002` | `513` / `761` | 2 | 0.2 | 5683 | `2.0` | **80.4% / 94.7%** |
| `s2` | `call1` | 5 | `2720` / `2720` | `1860` / `1996` | `492` / `735` | 1 | 0.0 | 4818 | — | — |
| `s2` | `call2` | 5 | `1038` / `1184` | `647` / `889` | `79` / `127` | 1 | 0.0 | 1905 | — | — |
| `s2` | `run` | 5 | `3758` / `3904` | `2441` / `2885` | `619` / `814` | 2 | 0.0 | 6299 | `2.0` | **84.5% / 96.0%** |
| `s3` | `run` | 5 | `0` / `0` | `0` / `0` | `0` / `0` | 0 | 0.0 | 0 | `0.0` | **100.0% / 100.0%** |

### Provider Free-Tier Limits Verification

- **Groq (`checked_at: 2026-12-16`):** Live response headers on `openai/gpt-oss-120b` and `qwen/qwen3.8-27b` verified `x-ratelimit-limit-requests: 100` (`100` RPD) and `x-ratelimit-limit-tokens: 8000` (`8,000` TPM), updated in `backend/app/config/llm_providers.yaml`. Active chat model list also showed `qwen/qwen3-32b` unavailable (`HTTP 404`), replaced by `qwen/qwen3.8-27b`.
- **Google AI Studio & OpenRouter:** Console limits for `gemini-3.1-flash-lite` and `gemini-3.5-flash-lite` still remain to be verified against the AI Studio console (`checked_at: unverified_default`).

## Design Envelope (Hard Caps and Expected Ranges Before Measurement)

From `blueprint.md §8.6` (hard caps enforced in `backend/app/core/telemetry.py` and `backend/app/llm/router.py`):

| Item | Hard cap (enforced) | Expected range (design estimate, replaced by measured medians on Day 8) |
|---|---|---|
| Call #1 input | 5,000 tokens | 1,500–3,000 (≈ 900 fixed prompt + 100 positioning + 40–60 per chunk) |
| Call #1 output (incl. reasoning) | 2,000 | 800–1,600 |
| Call #2 input | 4,000 | 1,200–2,500 |
| Call #2 output | 2,500 | 1,000–2,000 |
| Calls per run | 2 | S1/S2 full run: 2 · all signals dismissed: 1 · S3: 0 |
| Tokens per full run | 13,500 | ≈ 4,500–9,000 |
| Cost per run | €0.00 | €0.00 |

## Development-Time AI (Declared per Rule R1.3)

| Tool | Used by | Used for | How output was reviewed |
|---|---|---|---|
| Antigravity agent (Claude & Gemini models) | team lead | drafting and validating `blueprint.md` and `Phase.md` (architecture, specs, sprint & phase roadmap) | reviewed and edited by all team members on Dec 8–9, 2026 |
| Antigravity / Teamwork orchestrator and specialist subagents (Claude & Gemini models) | engineering team | Phase 0 root scaffolding, CI workflow, secret-redaction policy skeleton, and React/Vite frontend shell | Verified with `ruff`, `mypy --strict`, `pytest`, `eslint`, `vitest`, `vite build`, and manual review against `blueprint.md` |
| Antigravity / Teamwork specialist subagents (Claude & Gemini models) | engineering team | Phase 1 synthetic HTML scenario fixtures, YAML noise/lexicon rules, deterministic extractor, and diff engine (zero-token Python) | Verified with Hypothesis property tests, unit tests (`test_normalize`, `test_noise`, `test_extractor`, `test_materiality`), and frozen S1–S3 golden diffs |
| Antigravity agent (Gemini model) | engineering team | Phase 2 free-only provider registry, resilient HTTP router/breaker/chaos, Pydantic schemas, prompt sketches, citation verifier, synthesis validators, template fallback, and telemetry | Verified with `make lint`, `mypy --strict` (`31` files), and `101` passing pytest unit/golden/`respx` chaos/injection tests |
| Antigravity coordinator + specialist `phase3_worker` subagents (Gemini models) | engineering team | Phase 3 SQLite 9-table persistence, state machine, SHA-256 audit hash chain, Jinja2 exports, 5-stage orchestrator, FastAPI gate/runs/synthesis/health/demo APIs, and E2E integration tests | Verified with `make lint` (`68` backend files), `mypy --strict app/` (`44` files), `114` passing pytest tests, and `scripts/verify_audit.py` |
| Antigravity Teamwork orchestrator and specialist subagents (`Neon Medium`/`flash`, `Neon High`/`inherit`, `Carbon High`/`pro` Gemini models) | engineering team | Phase 4 4-screen React SPA (`Setup`, `Progress`, `NoChange`, blind-first `Gate`, `Outputs`, `Audit`), Zod schemas, memory-only BYOK context/modal, Frugality Meter, Vite proxy, and React component/gate/BYOK/outputs tests | Verified with `make lint`, `npm run lint && npm run test && npm run build` (`4` Vitest files, `19` passing tests), `114` passing pytest tests, live S1/S2/S3 backend E2E walkthroughs + `48` Zod-validated payloads, and independent Gate 2 review/challenge |
| Antigravity agent (Gemini models) | engineering team | Authoring root `README.md` (60-second quickstart, 4 zero-cost modes, pipeline overview, HETIC rule matrix, crawling policy, third-party attribution, and team eligibility framing) | Verified against `blueprint.md`, `Phase.md`, `THIRD_PARTY.md`, `demo/scenarios/*/scenario.json`, automated markdown/link/secret checks, and `make lint` |
| Antigravity Teamwork orchestrator and specialist subagents (Gemini models) | engineering team | Phase 5 containerization (`backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `docker-compose.yml`), €0.00 `render.yaml`/`vercel.json` hosting configs, `record_replay.py`/`naive_token_baseline.py`/`export_diagram.sh` scripts, `test_replay_prompt_hash.py` & `test_phase5_scripts.py`, Playwright `e2e/` smoke suite & `e2e.yml`, `docs/judge-quickstart.md`, and Phase 5 `README.md`/`THIRD_PARTY.md` updates | Verified against `blueprint.md` and `Phase.md` via `make lint`, `pytest` (incl. `test_replay_prompt_hash.py` and `test_phase5_scripts.py`), `npm run test && npm run build`, static config/TypeScript validation, and placeholder/secret scans |
| Antigravity Teamwork orchestrator and specialist subagents (Claude & Gemini models) | engineering team | Phase 6 live URL ingestion (`denylist.yaml`, `url_guard.py` SSRF & IP pinning, RFC 9309 `robots.py`, zero-cookie `fetcher.py` & bot-wall stop, `pii.py` redactor), stored/pasted baseline orchestration (`orchestrator.py`, `routes_runs.py`, `repo.py`), Phase 6 frontend states (`schemas.ts`, `Setup.tsx`, `Progress.tsx`, `Gate.tsx`) with Operate-mode UI polish, unit/integration tests (`test_url_guard_ssrf.py`, `test_robots_policy.py`, `test_pii_redaction.py`, `test_bot_wall.py`, `test_phase6_live_ingest.py`, `phase6.test.tsx`), and Phase 6 docs (`README.md`, `THIRD_PARTY.md`, `docs/ai-disclosure.md`) | Verified with `ruff`, `mypy --strict app/`, `pytest` (incl. `test_replay_prompt_hash.py` and `test_injection_fixture.py`), `npm run lint && npm run test && npm run build`, and placeholder/compliance checks |
| Claude Code (Claude models) | engineering team | PRs #1–#13: CI/gitleaks/`npm audit` Node 22 upgrades, Gemini 3.1/3.5 Flash-Lite migration, S1/S2 replay recordings, E2E timing fixes, `BodySizeLimitMiddleware` + hourly TTL purge, Dependabot & PR template, Phase 8 scripts (`measure_runs.py`, `benchmark_report.py`) & benchmark kit, code-verified architecture diagram (`docs/architecture.{mmd,svg,png}`), `responsible-ai.md`, `human-judgment.md`, `devpost-page.md`, and F5/F15/F17/`0.9`-cap/cognitive-metrics implementation | Verified with GitHub Actions CI & E2E Smoke workflows, `gitleaks`, `npm audit`, `322` backend tests, `ruff`, `mypy --strict`, `31` Vitest tests, Playwright S1 replay verification, and independent code review |
| Antigravity agent (Gemini models) | engineering team | Vercel Hobby deployment (`rivaldiff-alpha.vercel.app`, `dpl_3GiG1uipqhszBTqaiAoUZTPeaCLt`) and remaining Phase 8 written deliverables (`docs/demo-video-script.md`, `docs/fr/README.fr.md`, embedding `docs/architecture.png`, syncing `README.md`, `THIRD_PARTY.md`, `docs/judge-quickstart.md`, `docs/devpost-page.md`, and `blueprint.md §2.1`) | Verified live Vercel HTTP/CSP/bundle checks, markdown link & prose checks, `make lint`, and `pytest` Phase 5 & Phase 8 script suites |
| Antigravity agent (Gemini models) | engineering team | Fixed `QuotaTracker` TPM window expiration (`router.py`, `openai_compat.py`, `base.py` + `test_quota_tracker.py`), replaced retired Groq `qwen/qwen3-32b` with verified `qwen/qwen3.8-27b` (`llm_providers.yaml`), ran live 5-repeat Groq telemetry (`scripts/measure_runs.py`), and wired measured numbers into `docs/ai-disclosure.md`, `docs/devpost-page.md`, and `README.md` | Verified with `ruff`, `mypy --strict app/` (`49` files), `37` pytest router/quota/policy/demo tests, `n=5` live Groq measurements (`0` replayed attempts), and zero-secret scan |

## Third-Party Code

All runtime and development open-source libraries are declared in [`THIRD_PARTY.md`](../THIRD_PARTY.md) and used under their respective licenses (`MIT`, `BSD-3-Clause`, `Apache-2.0`, `PSF`, `MPL-2.0`).

- Frontend application scaffold derives from the `npm create vite@latest` React-TypeScript (`react-ts`) template — pre-existing open-source, used under its MIT licence.
- Every Python and Node dependency is pre-existing open-source, used under its licence as listed in [`THIRD_PARTY.md`](../THIRD_PARTY.md).
