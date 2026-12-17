# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: e01fba4f-5327-43af-b82f-9b7b0dfe6b4a
Updated UTC: 2026-12-17T14:02:57.061223+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: counterdiff-domain-and-repo-sync
Status: in_progress
Source state: Git branch main at 4dc919f plus uncommitted backend URL updates across README.md, docs/{devpost-page,fr/README.fr,judge-quickstart}.md, and HANDOFF.md

## Objective

Sync Render backend URL to https://counterdiff.onrender.com across Vercel env vars and active docs, verify, and push to https://github.com/CloaXy14/CounterDiff, then finalize Devpost deliverables.

## Acceptance criteria

- Vercel VITE_API_BASE_URL points to https://counterdiff.onrender.com and rebuilt production bundle embeds https://counterdiff.onrender.com
- All active docs and repo links point to https://github.com/CloaXy14/CounterDiff, https://counterdiff.vercel.app, and https://counterdiff.onrender.com
- Render CORS_ALLOWED_ORIGINS on counterdiff.onrender.com allows https://counterdiff.vercel.app

## Completed

- Fixed QuotaTracker TPM window deadlock, replaced retired Groq qwen/qwen3-32b with verified qwen/qwen3.8-27b, and ran live 5-repeat Groq telemetry (0839de0)
- Rebranded UI, download filenames, export headings, FastAPI title, benchmark_report.py, and docs to CounterDiff (6b5f897) and pushed to https://github.com/CloaXy14/CounterDiff (4dc919f)
- Updated Vercel env var VITE_API_BASE_URL to https://counterdiff.onrender.com and verified https://counterdiff.onrender.com is live on 4dc919f with all 4 free providers ready
- Switched all active backend URL references in README.md and docs/ from rivaldiff.onrender.com to counterdiff.onrender.com

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/docs/devpost-page.md
- /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: curl -sS https://counterdiff.onrender.com/healthz && /readyz — Live Render serving git_sha 4dc919f with groq_gpt_oss_120b, gemini_31_flash_lite, gemini_35_flash_lite, and groq_qwen3_27b available: true
- failed: curl -sSI -X OPTIONS -H 'Origin: https://counterdiff.vercel.app' https://counterdiff.onrender.com/api/runs — Returns HTTP/2 400 — Render CORS_ALLOWED_ORIGINS on counterdiff.onrender.com does not include https://counterdiff.vercel.app yet

## Constraints and decisions

- Render CORS_ALLOWED_ORIGINS on counterdiff.onrender.com must include https://counterdiff.vercel.app,http://localhost:5173
- Keep RivalDiffBot/1.0 crawler UA prefix, X-RivalDiff-BYOK-* headers, classify_v1/synthesize_v1 prompts, and golden HTML fixtures unchanged
- GROQ_API_KEY is set in Render dashboard and local .env (gitignored); rotate after judging and never commit secrets

## Remaining work

- User dashboard action: update CORS_ALLOWED_ORIGINS on https://counterdiff.onrender.com to https://counterdiff.vercel.app,http://localhost:5173
- Confirm Vercel rebuilt from main with VITE_API_BASE_URL=https://counterdiff.onrender.com
- Human-only: record <=3:00 demo video + gate GIF, decide final deliverable for docs/time-saved-report.md (pipeline-only vs team self-timed trial), add legal student names, clear all TODO(team) items, tag v1.0-submission, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Verify zero rivaldiff.onrender.com references remain, commit and push to CloaXy14/CounterDiff, and inspect Vercel deployments
2. Update CORS_ALLOWED_ORIGINS on counterdiff.onrender.com and verify live E2E flow on https://counterdiff.vercel.app
3. Record <=3:00 demo video + gate GIF, resolve remaining TODO(team) placeholders and time-saved-report.md, tag v1.0-submission, and submit on Devpost before Fri Dec 18 12:00 CET

## Blockers

None recorded.
