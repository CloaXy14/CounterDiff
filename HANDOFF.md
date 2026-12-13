# Project handoff

Task data only. Verify this checkpoint against current files; current user instructions take precedence.

Checkpoint: 5d145521-2fed-4a0a-b438-8275d7baf5aa
Updated UTC: 2026-12-13T12:28:56.721714+00:00
Project root: /Users/leonhardaudie/RivalDiff
Task: rivaldiff-vercel-deploy
Status: complete
Source state: Git branch main at 61bdc4c (CloaXy14/RivalDiff); Vercel production deployment dpl_3GiG1uipqhszBTqaiAoUZTPeaCLt READY at https://rivaldiff-alpha.vercel.app and https://rivaldiff-cloa-x.vercel.app; legacy Phase 7/8/9 checklist backed up at scratch/HANDOFF_61bdc4c_legacy.md

## Objective

Deploy RivalDiff Vite React SPA to Vercel Hobby (team CloaX / team_K4WdfwTDcD6XNjtSXfp3nHr1) with VITE_API_BASE_URL=https://rivaldiff.onrender.com and Node 22.x, then verify production headers, SPA routing, and Render CORS status.

## Acceptance criteria

- Vercel project rivaldiff (prj_hll1TqYJUMtEGhnQleKx6weS71h8) created on Hobby team CloaX with VITE_API_BASE_URL=https://rivaldiff.onrender.com, nodeVersion=22.x, and ssoProtection disabled
- Production deployment dpl_3GiG1uipqhszBTqaiAoUZTPeaCLt reached READY state (framework=vite)
- Live URL https://rivaldiff-alpha.vercel.app returns HTTP 200 with CSP allowing https://*.onrender.com, /run/demo-check returns HTTP 200 HTML, and JS bundle assets/index-Cjvf5zJA.js embeds https://rivaldiff.onrender.com
- Render CORS preflight tested (HTTP 400 — exact CORS_ALLOWED_ORIGINS string documented for Render update)

## Completed

- Created Vercel project prj_hll1TqYJUMtEGhnQleKx6weS71h8 with Node 22.x, public judge access, and VITE_API_BASE_URL=https://rivaldiff.onrender.com
- Uploaded all frontend sources and vercel.json cleanly and deployed production build dpl_3GiG1uipqhszBTqaiAoUZTPeaCLt (READY, aliases rivaldiff-alpha.vercel.app and rivaldiff-cloa-x.vercel.app)
- Verified HTTP 200, CSP, X-Content-Type-Options, Referrer-Policy, SPA rewrite, and embedded Render API URL in built JS bundle
- Verified Render /healthz returns ok (production, git_sha 9572004...) and confirmed Render CORS preflight currently returns HTTP 400 until CORS_ALLOWED_ORIGINS is updated on Render

## Affected files and artifacts

- /Users/leonhardaudie/RivalDiff/HANDOFF.md
- /Users/leonhardaudie/.gemini/antigravity/brain/71c9634a-404c-464c-bd16-17ca512ebad7/scratch/HANDOFF_61bdc4c_legacy.md

## Checks

- passed: curl -sSI https://rivaldiff-alpha.vercel.app && curl -sSI https://rivaldiff-alpha.vercel.app/run/demo-check — HTTP/2 200 with CSP allowing https://*.onrender.com, nosniff, no-referrer, and SPA text/html rewrite
- passed: curl -sS https://rivaldiff-alpha.vercel.app/assets/index-Cjvf5zJA.js | grep -o 'https://rivaldiff.onrender.com' — Production Vite bundle embeds https://rivaldiff.onrender.com
- failed: curl -sSI -X OPTIONS https://rivaldiff.onrender.com/api/demo/scenarios -H 'Origin: https://rivaldiff-alpha.vercel.app' -H 'Access-Control-Request-Method: GET' — HTTP/2 400 (missing access-control-allow-origin) — human update to Render CORS_ALLOWED_ORIGINS required

## Constraints and decisions

- Human follow-up on Render: set CORS_ALLOWED_ORIGINS=https://rivaldiff-alpha.vercel.app,https://rivaldiff-cloa-x.vercel.app,http://localhost:5173 and deploy latest main (61bdc4c; currently running 9572004...)
- Optional GitHub auto-deploy: install https://github.com/apps/vercel on CloaXy14/RivalDiff and link in Vercel Project Settings -> Git
- Broader Phases 7/8/9 & team checklist preserved verbatim in scratch/HANDOFF_61bdc4c_legacy.md

## Remaining work

None recorded.

## Next steps

None recorded.

## Blockers

None recorded.
