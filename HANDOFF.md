# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: 10e0fe38-7ded-4ea9-99b1-b2f9d321f848
Updated UTC: 2026-12-14T11:06:46.882174+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: rivaldiff-phase-8-deliverables
Status: in_progress
Source state: Git branch main at 6ef0116 plus uncommitted Phase 8 doc updates/additions; Vercel live at https://rivaldiff-alpha.vercel.app (dpl_3GiG1uipqhszBTqaiAoUZTPeaCLt); Render live at https://rivaldiff.onrender.com (still running 9572004 pending human Render CORS/GROQ_API_KEY/GIT_SHA update); full legacy team checklist preserved at scratch/HANDOFF_61bdc4c_legacy.md

## Objective

Finish all remaining agent-buildable Phase 8 deliverables (docs/demo-video-script.md, docs/fr/README.fr.md, embedding architecture.png, syncing README.md, THIRD_PARTY.md, docs/judge-quickstart.md, docs/devpost-page.md, blueprint.md §2.1, and docs/ai-disclosure.md) without fabricating measured benchmark or live telemetry figures.

## Acceptance criteria

- docs/demo-video-script.md created matching blueprint.md §11.4-§11.5 (2:50 runtime, ≤3:00 cap, two-person secret scrub, .srt captions checklist)
- docs/fr/README.fr.md created with mandatory English Summary header (Rule R5.1), 60-second FR quickstart, architecture image, HETIC compliance, and doc links
- README.md embeds docs/architecture.png, links https://rivaldiff-alpha.vercel.app and all Phase 8 docs, preserves #crawling-policy and #team, and updates node:22-alpine alongside THIRD_PARTY.md
- docs/judge-quickstart.md, docs/devpost-page.md, blueprint.md §2.1, and docs/ai-disclosure.md synced with Vercel URL, docs/architecture.mmd, and Claude Code + Antigravity dev entries
- Markdown/link/prose/secret verification, make lint, and test_phase8_scripts.py + test_phase5_scripts.py (24 tests) exit 0

## Completed

- Created /Users/leonhardaudie/RivalDiff/docs/demo-video-script.md (storyboard, voice-over draft, revoked-key BYOK rule, secret-scrub checklist)
- Created /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md (English Summary header, French quickstart, architecture PNG, compliance table, links)
- Updated README.md with Vercel URL, embedded docs/architecture.png, updated docs/scripts tree, deliverables table, roadmap status, and node:22-alpine
- Synced THIRD_PARTY.md (node:22-alpine), docs/judge-quickstart.md (Vercel URL & committed replay note), docs/devpost-page.md (Vercel URL & FR link), blueprint.md §2.1 (synced to docs/architecture.mmd), and docs/ai-disclosure.md (added Claude Code & Antigravity Phase 8/Vercel rows)
- Verified 0 TBD/TODO/FIXME in strict docs, 0 banned slop words, 0 secrets, valid relative links/anchors, make lint clean, and 24/24 Phase 5/8 script tests passed

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/docs/demo-video-script.md
- /Users/leonhardaudie/RivalDiff/docs/fr/README.fr.md
- /Users/leonhardaudie/RivalDiff/README.md
- /Users/leonhardaudie/RivalDiff/THIRD_PARTY.md
- /Users/leonhardaudie/RivalDiff/docs/judge-quickstart.md
- /Users/leonhardaudie/RivalDiff/docs/devpost-page.md
- /Users/leonhardaudie/RivalDiff/blueprint.md
- /Users/leonhardaudie/RivalDiff/docs/ai-disclosure.md
- /Users/leonhardaudie/RivalDiff/HANDOFF.md

## Checks

- passed: python3 markdown/link/prose/secret verifier — 0 TBD/TODO/FIXME in strict files, 0 banned words in README/video script, 0 secrets, balanced fences, 0 unescaped $, all relative links and anchors valid
- passed: cd /Users/leonhardaudie/RivalDiff && make lint — ruff check ., ruff format --check . (84 files), and eslint . exited 0
- passed: cd /Users/leonhardaudie/RivalDiff/backend && uv run pytest tests/unit/test_phase8_scripts.py tests/unit/test_phase5_scripts.py -v — 24 passed in 21.59s

## Constraints and decisions

- No benchmark timings, participant quality scores, or live token medians were fabricated; CSVs remain header-only until human benchmark and make measure run
- Remaining TODO(team) markers in docs/devpost-page.md, docs/human-judgment.md, and docs/responsible-ai.md correspond exclusively to human decisions/measurements (video URL, gate GIF, benchmark report, Day 8 token stats, Gemini EEA decision, legal team names)

## Remaining work

- Human-only (Render): set CORS_ALLOWED_ORIGINS=https://rivaldiff-alpha.vercel.app,https://rivaldiff-cloa-x.vercel.app,http://localhost:5173, add free GROQ_API_KEY, set GIT_SHA to latest main, redeploy Render, and test S1/S2/S3 in incognito
- Human-only (Compliance): decide Gemini EEA policy (docs/responsible-ai.md line 84 TODO) and verify live Groq + AI Studio RPM/TPM/RPD limits (checked_at in llm_providers.yaml + docs/ai-disclosure.md)
- Human-only (Day 8 telemetry & benchmark): run make measure (writing token_runs.csv, token_stats.csv, ai-disclosure.generated.md and embedding into ai-disclosure.md + devpost-page.md); run 6 timed sessions (P1-P3), blind-grade CSVs, run python3 scripts/benchmark_report.py -> docs/time-saved-report.md, and fill human-judgment.md cognitive results
- Human-only (Video & Freeze): record <=3:00 demo video + gate GIF on https://rivaldiff-alpha.vercel.app, secret-scrub frame by frame, upload YouTube + EN .srt captions, fill legal names in README.md#team and Devpost, tag v1.0-submission, and submit by Fri Dec 18 12:00 CET

## Next steps

1. Commit and push these Phase 8 documentation changes to main, then apply Render CORS_ALLOWED_ORIGINS, GROQ_API_KEY, and redeploy main on Render
2. Verify S1, S2, and S3 in incognito on https://rivaldiff-alpha.vercel.app, resolve the Gemini EEA question, and update checked_at provider limits
3. Run make measure and the 6 timed P1-P3 benchmark sessions, generate docs/time-saved-report.md, record the <=3:00 video, replace remaining TODO(team) placeholders, and complete Phase 9 release freeze (v1.0-submission)

## Blockers

None recorded.
