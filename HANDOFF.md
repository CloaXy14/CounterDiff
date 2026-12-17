# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: c828e1f9-3dc5-40d2-9117-355907bd575a
Updated UTC: 2026-12-17T11:52:40.049302+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: counterdiff-domain-and-repo-sync
Status: in_progress
Source state: Git branch main ahead of origin (https://github.com/CloaXy14/CounterDiff.git) at 6b5f897 plus URL/domain sync across App.tsx, url_guard.py, README.md, docs/{devpost-page,responsible-ai,judge-quickstart,fr/README.fr}.md, and HANDOFF.md

## Objective

Point git remote, GitHub links, and live domain URLs to https://github.com/CloaXy14/CounterDiff and https://counterdiff.vercel.app, verify tests/build, and push main, then complete the timed benchmark, demo video, and Devpost submission.

## Acceptance criteria

- Git remote origin points to https://github.com/CloaXy14/CounterDiff.git and main pushes cleanly
- All active GitHub repo links and live frontend links point to CloaXy14/CounterDiff and https://counterdiff.vercel.app
- Targeted backend tests and full frontend lint/vitest/build pass
- Render CORS_ALLOWED_ORIGINS allows https://counterdiff.vercel.app before running live participant benchmark or recording video

## Completed

- Fixed QuotaTracker TPM window deadlock, replaced retired Groq qwen/qwen3-32b with verified qwen/qwen3.8-27b, and ran live 5-repeat Groq telemetry (0839de0)
- Rebranded UI, download filenames, export headings, FastAPI title, benchmark_report.py, and docs to CounterDiff (6b5f897)
- Updated git origin remote to https://github.com/CloaXy14/CounterDiff.git and updated active GitHub/Vercel URLs to CloaXy14/CounterDiff and https://counterdiff.vercel.app

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/frontend/src/App.tsx
- /Users/leonhardaudie/RivalDiff/backend/app/ingest/url_guard.py
- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/docs/devpost-page.md
- /Users/leonhardaudie/RivalDiff/docs/responsible-ai.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: curl -sSI https://counterdiff.vercel.app — Returns HTTP/2 200 with CSP and security headers
- failed: curl -sSI -X OPTIONS -H 'Origin: https://counterdiff.vercel.app' https://rivaldiff.onrender.com/api/runs — Returns HTTP/2 400 — Render CORS_ALLOWED_ORIGINS does not include https://counterdiff.vercel.app yet

## Constraints and decisions

- Render CORS_ALLOWED_ORIGINS must be updated in Render dashboard to https://counterdiff.vercel.app,https://rivaldiff-alpha.vercel.app,http://localhost:5173 and both Render/Vercel must deploy from CloaXy14/CounterDiff
- Keep RivalDiffBot/1.0 crawler UA prefix, X-RivalDiff-BYOK-* headers, classify_v1/synthesize_v1 prompts, and golden HTML fixtures unchanged
- GROQ_API_KEY is set in Render dashboard and local .env (gitignored); rotate after judging and never commit secrets
- Benchmark data must come strictly from real consenting non-team participants (docs/benchmark/protocol.md)

## Remaining work

- User dashboard action: update CORS_ALLOWED_ORIGINS on Render (include https://counterdiff.vercel.app) and ensure Render + Vercel deploy latest commit from CloaXy14/CounterDiff
- Human-only: run 6 timed participant sessions (P1-P3), blind-grade deliverables, then run scripts/benchmark_report.py -> docs/time-saved-report.md + human-judgment.md metrics
- Human-only: record <=3:00 demo video + gate GIF, add legal student names, clear all TODO(team) items, tag v1.0-submission, update GIT_SHA on Render, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Update CORS_ALLOWED_ORIGINS on Render to include https://counterdiff.vercel.app and verify Render + Vercel serve the CounterDiff build from CloaXy14/CounterDiff
2. Run 6 timed P1-P3 sessions per docs/benchmark/protocol.md, compile docs/time-saved-report.md, and populate human-judgment.md metrics
3. Record <=3:00 demo video + gate GIF, clear all TODO(team) items, tag v1.0-submission, and submit on Devpost before Fri Dec 18 12:00 CET

## Blockers

None recorded.
