# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: d1f45693-c5ee-44e6-88d0-21c169df1b92
Updated UTC: 2026-12-16T13:38:59.105505+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: rivaldiff-groq-live-telemetry
Status: in_progress
Source state: Git branch main at 9c5e6a4 plus uncommitted QuotaTracker fix, llm_providers.yaml update, test_quota_tracker.py, docs/benchmark/token_{runs,stats}.csv, docs/ai-disclosure.generated.md, and synced docs; legacy checklist preserved at scratch/HANDOFF_61bdc4c_legacy.md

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

## Constraints and decisions

- GROQ_API_KEY was held strictly in process memory during local runs and never written to disk or git history; user should rotate the key after judging and set it in Render env vars
- Remaining human-only items: re-export docs/architecture.{svg,png} via make diagram on CI/local mmdc, add GROQ_API_KEY + deploy pushed commits on Render, run 6 timed participant sessions (P1-P3) -> benchmark_report.py, resolve Gemini EEA policy TODO, fill legal names, record <=3:00 video, tag v1.0-submission, and submit by Fri Dec 18 12:00 CET

## Remaining work

- Commit and push QuotaTracker fix, updated llm_providers.yaml, measured CSVs/docs, and untracked docs/demo-video-script.md; add GROQ_API_KEY and redeploy main on Render
- Human-only: run 6 timed participant sessions (P1-P3) -> scripts/benchmark_report.py -> docs/time-saved-report.md + human-judgment.md metrics
- Human-only: verify Gemini AI Studio limits, resolve Gemini EEA policy TODO, add legal student names, record <=3:00 demo video + gate GIF, run make diagram for updated qwen3.8-27b label, tag v1.0-submission, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Commit & push all changes on main, add GROQ_API_KEY in Render dashboard and deploy latest main (fixes QuotaTracker TPM deadlock & updates fallback to qwen/qwen3.8-27b)
2. Run the 6 timed P1-P3 benchmark sessions (docs/benchmark/protocol.md), run python3 scripts/benchmark_report.py, and record the <=3:00 demo video
3. Clear remaining TODO(team) items, tag v1.0-submission, run clean-room & gitleaks checks, and submit on Devpost by Fri Dec 18 12:00 CET

## Blockers

None recorded.
