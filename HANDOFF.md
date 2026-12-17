# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: 26705757-9e42-4735-87c3-4a91a7cce0e6
Updated UTC: 2026-12-17T03:09:47.937479+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: rivaldiff-groq-live-telemetry
Status: in_progress
Source state: Git branch main at 0839de0 (same as origin/main) plus uncommitted edits to HANDOFF.md, README.md, docs/responsible-ai.md and docs/devpost-page.md, and the dry-run fixes listed under Completed; legacy checklist preserved at scratch/HANDOFF_61bdc4c_legacy.md on the original author's machine

## Objective

Run live 5-repeat Groq free-tier telemetry benchmark via scripts/measure_runs.py, fix QuotaTracker TPM window deadlock and retired Groq fallback model discovered during the run, and wire measured figures into docs.

## Acceptance criteria

- QuotaTracker expires cached remaining_tokens using Groq x-ratelimit-reset-tokens (capped at 60s) instead of permanently locking out providers
- llm_providers.yaml uses active verified Groq model qwen/qwen3.8-27b with checked_at=2026-12-16 limits (rpd=100, tpm=8000)
- scripts/measure_runs.py completed 5 repeats x S1/S2/S3 (0 replayed attempts) writing token_runs.csv, token_stats.csv, and ai-disclosure.generated.md
- Measured medians and savings wired into docs/ai-disclosure.md, docs/devpost-page.md, and README.md with zero leaked API keys anywhere on disk
- make lint, mypy --strict app/, and targeted pytest suites pass

## Completed

- Fixed QuotaTracker TPM deadlock in router.py, openai_compat.py, and base.py; added 12 tests in tests/unit/test_quota_tracker.py
- Probed active Groq models and replaced HTTP 404 qwen/qwen3-32b with verified qwen/qwen3.8-27b; updated Groq limits with checked_at=2026-12-16
- Executed 5-repeat live Groq benchmark (15 runs, 0 replayed attempts, EUR 0.00): S1 3169 prompt / 2010 completion median (80.4%/94.7% saved), S2 3758 prompt / 2441 completion median (84.5%/96.0% saved), S3 0 tokens (100% saved)
- Updated docs/ai-disclosure.md, docs/devpost-page.md, README.md, docs/judge-quickstart.md, docs/architecture.mmd, blueprint.md, and test_full_demo_run.py
- Verified make lint, mypy --strict app/ (49 files), 55 pytest tests, and clean zero-secret check
- Committed and pushed the telemetry work as 0839de0 (includes docs/architecture.{svg,png} re-exported with the qwen3.8-27b label)
- Render: GROQ_API_KEY added and GIT_SHA set to 0839de0 in the dashboard by the team; /healthz reports 0839de0 and /readyz lists both Groq and both Gemini models as available
- Gemini EEA: team decided to keep the free-tier Gemini key as a backup behind Groq; recorded as a known open issue (not resolved) in docs/responsible-ai.md, docs/devpost-page.md and the README status table

- Fixed three dry-run blockers in the working tree (uncommitted, not deployed): neutral scenario cards on the start page; battlecard.md exports the founder's edit instead of the AI text and omits rejected text; align.py no longer pairs text across two different plans (S2 now has 33 material chunks, golden file and replay_call1.json regenerated with groq_gpt_oss_120b)

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/backend/app/llm/providers/base.py
- /Users/leonhardaudie/RivalDiff/backend/app/llm/providers/openai_compat.py
- /Users/leonhardaudie/RivalDiff/backend/app/llm/router.py
- /Users/leonhardaudie/RivalDiff/backend/app/config/llm_providers.yaml
- /Users/leonhardaudie/RivalDiff/backend/tests/unit/test_quota_tracker.py
- /Users/leonhardaudie/RivalDiff/backend/tests/integration/test_full_demo_run.py
- /Users/leonhardaudie/RivalDiff/docs/benchmark/token_runs.csv
- /Users/leonhardaudie/RivalDiff/docs/benchmark/token_stats.csv
- /Users/leonhardaudie/RivalDiff/docs/ai-disclosure.generated.md
- /Users/leonhardaudie/RivalDiff/docs/ai-disclosure.md
- /Users/leonhardaudie/RivalDiff/docs/devpost-page.md
- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/docs/architecture.mmd
- /Users/leonhardaudie/RivalDiff/blueprint.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: cd /Users/leonhardaudie/RivalDiff && make lint — ruff check ., ruff format --check . (85 files), and eslint . exited 0
- passed: cd /Users/leonhardaudie/RivalDiff/backend && uv run mypy --strict app/ — Success: no issues found in 49 source files
- passed: cd /Users/leonhardaudie/RivalDiff/backend && uv run pytest tests/unit/test_phase8_scripts.py tests/unit/test_free_only_policy.py tests/unit/test_quota_tracker.py tests/integration/test_router_chaos.py tests/integration/test_full_demo_run.py -v — 55 passed in 9.36s
- passed: uv run python ../scripts/measure_runs.py --base-url http://127.0.0.1:8019 --scenarios s1 s2 s3 --repeats 5 --stances canonical --delay 52 — 15/15 runs completed (0 replayed attempts); S1 median 3169 in / 2010 out (80.4%/94.7% saved), S2 median 3758 in / 2441 out (84.5%/96.0% saved), S3 0 tokens (100% saved)
- passed (2026-12-17 UTC, live Render): one S1 demo run reached AWAITING_HUMAN_REVIEW with 3 signals; Call #1 served by groq_gpt_oss_120b, HTTP 200 on first attempt, 2257 ms, 2136 prompt / 1192 completion tokens, not replayed. That run later returned 404 (the Render SQLite file is ephemeral; the likely cause is a server restart or idle spin-down)
- passed (live Render): CORS allows https://rivaldiff-alpha.vercel.app; https://rivaldiff-cloa-x.vercel.app is not allowed, so share only the alpha link
- passed (2026-12-17 UTC, live Render, via the API): AI dry run by Claude Code, NOT a participant session and NOT benchmark data; nothing was written to the benchmark CSVs. S1 and S2 reached COMPLETED (4 drafts each, Call #2 served by groq_gpt_oss_120b), S3 reached NO_MATERIAL_CHANGE with 0 LLM calls; audit events are linked by prev_hash in all three (hashes not recomputed)
- observed in the dry run: S2 Call #1 started seconds after S1 was rate-limited on Groq and served by gemini_31_flash_lite (first answer schema_invalid, second ok)
- observed in the dry run: drafts contained wrong numbers. S1 said a 63% increase (8 to 10 euros is 25%); S2 compared 5 seats at 45 euros although Cadenza now has a 10-seat minimum. Both numbers were flagged unsupported_number. S2 also said 49 euros "regardless of team size" (the plan covers 25), which was not flagged
- passed (2026-12-17 UTC, live site, in a browser): second AI dry run of S1-S3 through the UI, NOT benchmark data; results, fixes and open problems are in docs/benchmark/dry-run-2026-12-17.md
- passed after the dry-run fixes, on Windows: ruff check and format, mypy --strict app/, 338 pytest tests, eslint, tsc, 33 vitest tests; S2 replay journey also clicked through in a local browser
- not tested: the groq_qwen3_27b fallback on live Render, the Playwright smoke test in e2e/, and the dry-run fixes on the live site (not deployed)

## Constraints and decisions

- GROQ_API_KEY is set in the Render dashboard and in a gitignored local .env; it is not in git. Rotate it after judging
- GIT_SHA on Render is set by hand: update it after each deployed commit
- Gemini stays enabled on Render as a backup; the EEA paid-services restriction still applies and is disclosed, not resolved
- Benchmark data must come from real, consenting participants who are not team members (protocol.md sections 2 and 9); none has been recorded, and raw_timings.csv and quality_scores.csv contain headers only
- During benchmark sessions: do not deploy or change Render settings (a restart erases runs), leave at least a minute between runs, and download audit.json as soon as each run ends

## Remaining work

- Before any participant session: commit and deploy the dry-run fixes to BOTH Render and Vercel (the scenario cards come from the backend, with a fallback copy in the frontend)
- Decide on the open problems in docs/benchmark/dry-run-2026-12-17.md (invented claims, false "Unverified quote" warnings, onboarding sheet gaps). The S2 token figures in docs were measured before the diff fix
- Review, commit and push the uncommitted doc edits; update GIT_SHA on Render once, on the final commit
- Human-only: fix the recording-deletion date in docs/benchmark/consent_form.md (says Dec 16, 2026, already past) and in protocol.md section 8 before anyone signs
- Human-only: run 6 timed participant sessions (P1-P3), blind-grade them, then scripts/benchmark_report.py -> docs/time-saved-report.md + human-judgment.md metrics
- docs/demo-video-script.md is linked from README.md but is not in git; whoever has the file must commit it
- docs/judge-quickstart.md line 48 tells operators to allow the cloa-x origin, but Render does not; add it on Render or drop it from the doc
- Human-only: verify Gemini AI Studio limits, add legal student names, record <=3:00 demo video + gate GIF, tag v1.0-submission, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Deploy the dry-run fixes, fix the consent form date, then run the 6 timed P1-P3 sessions (docs/benchmark/protocol.md), grade them, and run python scripts/benchmark_report.py
2. Click through one full run on the live site after deploying, then record the <=3:00 demo video and gate GIF
3. Clear remaining TODO(team) items, commit and push, update GIT_SHA on Render, tag v1.0-submission, run clean-room & gitleaks checks, and submit on Devpost by Fri Dec 18 12:00 CET

## Blockers

None recorded.
