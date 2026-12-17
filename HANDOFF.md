# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: 3e0b96ac-3d50-498a-beb7-b17af7e36562
Updated UTC: 2026-12-17T04:27:51.155577+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: rivaldiff-submission-prep
Status: in_progress
Source state: Git branch main at 6c37141 with staged/committed doc cleanup across README.md, Phase.md, blueprint.md, HANDOFF.md, docs/ai-disclosure.md, docs/fr/README.fr.md, docs/judge-quickstart.md, and docs/benchmark/{consent_form.md,protocol.md,how_rivaldiff_works.md}

## Objective

Finish remaining HETIC 2026 deliverables, timed participant study (P1-P3), demo video, and final release checks for RivalDiff.

## Acceptance criteria

- All 6 timed participant sessions (P1-P3) and blind quality scores are recorded in raw_timings.csv and quality_scores.csv and compiled into docs/time-saved-report.md
- All TODO(team) placeholders in README.md and docs/ are resolved before tagging v1.0-submission

## Completed

- Fixed QuotaTracker TPM window deadlock, replaced retired Groq qwen/qwen3-32b with verified qwen/qwen3.8-27b, ran live 5-repeat Groq telemetry (0839de0)
- Committed and deployed dry-run fixes to Render (6c37141, all 4 Groq/Gemini free models available) and Vercel (rivaldiff-alpha.vercel.app)
- Removed project-phase roadmap mentions from README.md and cleaned up unused doc references across docs/
- Updated recording deletion date to Dec 18, 2026 in docs/benchmark/consent_form.md and docs/benchmark/protocol.md, added Unverified quote + Not analyzed by AI notes to how_rivaldiff_works.md, and synced CORS docs in docs/judge-quickstart.md

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md
- /Users/leonhardaudie/RivalDiff/docs/ai-disclosure.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/docs/benchmark/consent_form.md
- /Users/leonhardaudie/RivalDiff/docs/benchmark/protocol.md
- /Users/leonhardaudie/RivalDiff/docs/benchmark/how_rivaldiff_works.md
- /Users/leonhardaudie/RivalDiff/blueprint.md
- /Users/leonhardaudie/RivalDiff/Phase.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: curl -sS https://rivaldiff.onrender.com/healthz && /readyz — Live Render serving git_sha 6c37141 with groq_gpt_oss_120b, gemini_31_flash_lite, gemini_35_flash_lite, and groq_qwen3_27b available: true
- passed: curl -sS https://rivaldiff-alpha.vercel.app — Live Vercel Hobby serving /assets/index-L-gVI4jC.js with Accept guard and neutral scenario cards
- passed: cd /Users/leonhardaudie/RivalDiff/frontend && npm run test && npm run lint && npm run build — 6 Vitest files (32 tests) passed, eslint exited 0, tsc --noEmit && vite build succeeded (prior commit check)

## Constraints and decisions

- GROQ_API_KEY is set in Render dashboard and local .env (gitignored); rotate after judging and never commit secrets
- GIT_SHA on Render is set manually; update on the final release commit
- Gemini stays enabled on Render as backup behind Groq; EEA restriction documented as a known open issue
- Benchmark data must come strictly from real consenting non-team participants (docs/benchmark/protocol.md)

## Remaining work

- Decide on remaining dry-run open items in docs/benchmark/dry-run-2026-12-17.md (invented claims, split-chunk unverified warnings, Step A headline/severity visibility)
- Human-only: run 6 timed participant sessions (P1-P3), blind-grade deliverables, then run scripts/benchmark_report.py -> docs/time-saved-report.md + human-judgment.md metrics
- Human-only: verify Google AI Studio limits, add legal student names, record <=3:00 demo video + gate GIF, tag v1.0-submission, and submit on Devpost by Fri Dec 18 12:00 CET

## Next steps

1. Run the 6 timed P1-P3 sessions per docs/benchmark/protocol.md, fill raw_timings.csv and quality_scores.csv, and run python3 scripts/benchmark_report.py
2. Record <=3:00 demo video + gate GIF, fill team names and measured metrics to clear all TODO(team) items
3. Tag v1.0-submission, update GIT_SHA on Render, run clean-room/gitleaks verification, and submit on Devpost before Fri Dec 18 12:00 CET

## Blockers

None recorded.
