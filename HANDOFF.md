# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: 635b7f0b-d970-4da4-b70c-1e18ae9cd236
Updated UTC: 2026-12-17T11:21:52.639812+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: counterdiff-rebrand-and-submission
Status: in_progress
Source state: Git branch main at 3819490 (same as origin/main) plus uncommitted local rebrand edits (CounterDiff) across frontend/, backend/, scripts/benchmark_report.py, e2e/smoke.spec.ts, LICENSE, THIRD_PARTY.md, README.md, and docs/

## Objective

Rebrand RivalDiff to CounterDiff cleanly across UI, exports, API title, and public docs without breaking live URLs or prompt hashes, then complete the timed benchmark, demo video, and Devpost submission.

## Acceptance criteria

- Frontend UI, exports, OpenAPI title, benchmark_report.py, and public/judge docs display CounterDiff while live URLs, X-RivalDiff-BYOK-* headers, RivalDiffBot/1.0, prompt files, and golden HTML fixtures remain unchanged
- make lint, backend mypy --strict app/, full pytest suite, and frontend vitest + tsc + vite build all pass
- All 6 timed participant sessions (P1-P3), blind quality scores, <=3:00 demo video, and Devpost TODO(team) items completed before tagging v1.0-submission

## Completed

- Fixed QuotaTracker TPM window deadlock, replaced retired Groq qwen/qwen3-32b with verified qwen/qwen3.8-27b, and ran live 5-repeat Groq telemetry (0839de0)
- Deployed dry-run fixes to Render (6c37141) and Vercel (rivaldiff-alpha.vercel.app) with all 4 free providers ready
- Cleaned up README.md, deleted video script notes, fixed consent deletion date to Dec 18, and synced onboarding + CORS docs (19803da, 3819490)
- Rebranded user- and judge-facing strings, download filenames, markdown export headers, FastAPI title, benchmark_report.py, and docs to CounterDiff

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/frontend/index.html
- /Users/leonhardaudie/RivalDiff/frontend/src/App.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/pages/Setup.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/pages/Progress.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/pages/Audit.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/pages/NoChange.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/pages/Outputs.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/tests/app.test.tsx
- /Users/leonhardaudie/RivalDiff/frontend/src/tests/phase6.test.tsx
- /Users/leonhardaudie/RivalDiff/e2e/smoke.spec.ts
- /Users/leonhardaudie/RivalDiff/backend/app/export/audit_md.j2
- /Users/leonhardaudie/RivalDiff/backend/app/export/battlecard_md.j2
- /Users/leonhardaudie/RivalDiff/backend/app/main.py
- /Users/leonhardaudie/RivalDiff/backend/tests/integration/test_full_demo_run.py
- /Users/leonhardaudie/RivalDiff/backend/tests/unit/test_free_only_policy.py
- /Users/leonhardaudie/RivalDiff/backend/tests/unit/test_phase8_scripts.py
- /Users/leonhardaudie/RivalDiff/scripts/benchmark_report.py
- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/THIRD_PARTY.md
- /Users/leonhardaudie/RivalDiff/LICENSE
- /Users/leonhardaudie/RivalDiff/docs/devpost-page.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/docs/ai-disclosure.md
- /Users/leonhardaudie/RivalDiff/docs/human-judgment.md
- /Users/leonhardaudie/RivalDiff/docs/responsible-ai.md
- /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md
- /Users/leonhardaudie/RivalDiff/docs/architecture.mmd
- /Users/leonhardaudie/RivalDiff/docs/benchmark/consent_form.md
- /Users/leonhardaudie/RivalDiff/docs/benchmark/how_rivaldiff_works.md
- /Users/leonhardaudie/RivalDiff/docs/benchmark/protocol.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: curl -sS https://rivaldiff.onrender.com/healthz && /readyz — Live Render serving 6c37141 prior to CounterDiff rebrand; redeploy needed once committed and pushed

## Constraints and decisions

- Keep live URLs (rivaldiff-alpha.vercel.app, rivaldiff.onrender.com, github.com/CloaXy14/RivalDiff), X-RivalDiff-BYOK-* headers, RivalDiffBot/1.0, classify_v1/synthesize_v1 prompts, and golden HTML fixtures unchanged
- GROQ_API_KEY is set in Render dashboard and local .env (gitignored); rotate after judging and never commit secrets
- Commit/push to origin/main requires Render manual/auto deploy + Vercel redeploy so live CounterDiff branding takes effect before video/benchmark
- Benchmark data must come strictly from real consenting non-team participants (docs/benchmark/protocol.md)

## Remaining work

- Run local verification suite (make lint, mypy --strict app/, pytest, frontend test + build, git grep check)
- Commit/push CounterDiff rebrand to origin/main and deploy both Vercel frontend and Render backend
- Human-only: run 6 timed participant sessions (P1-P3), blind-grade deliverables, then run scripts/benchmark_report.py -> docs/time-saved-report.md + human-judgment.md metrics
- Human-only: record <=3:00 demo video + gate GIF, add legal student names, clear all TODO(team) items, tag v1.0-submission, update GIT_SHA on Render, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Finish running make lint, mypy --strict app/, pytest, and frontend npm run test && npm run build locally
2. Once user approves, commit/push CounterDiff changes to origin/main and update live Vercel + Render deployments
3. Run 6 timed P1-P3 sessions, generate time-saved-report.md, record <=3:00 demo video + gate GIF, clear TODO(team) placeholders, and submit on Devpost

## Blockers

None recorded.
