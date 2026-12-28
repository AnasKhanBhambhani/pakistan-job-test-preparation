# Pakistan Job Test Preparation — Vercel site

Live: https://pakistan-job-test-preparation.vercel.app
Vercel project: pakistan-job-test-preparation (team muhammad-anas-dev), production deployment dpl_FWxGacVLD7vQx4fU3hwgj9t7t1hS (2026-12-29, dropdown light-mode border fix).
SSO deployment protection was disabled so the site is public.

Source: `build.py` regenerates `public/` from data extracted through the artifact's declared actions
(getcatalog + startquiz custom qids 1..4329). 47 tests/jobs, 4,329 MCQs, 49 routes.
Rebuild: `python3 build.py`. Redeploy: upload every file in `public/` with the Vercel connector
`upload_file` (sha1 digest), then `create_deployment` with file sha/size references,
name pakistan-job-test-preparation, target production.
When a custom domain is bought, add it to this Vercel project and update the canonical/sitemap
base URL in build.py, then rebuild and redeploy.

## GitHub -> Vercel auto-deploy pipeline (setup in progress, 2026-12-29)
- Intended repo: https://github.com/AnasKhanBhambhani/pakistan-job-test-preparation (branch main)
- Repo layout: build.py + source-data.json + vercel.json (framework null, outputDirectory public) + public/ (79 static files, routes are directories with index.html).
- build.py is self-contained: it reads source-data.json in the repo root and regenerates public/. Verified identical rebuild.
- Future workflow: edit build.py/source-data.json -> `python3 build.py` -> push to GitHub main -> Vercel auto-deploys production.
- BLOCKER: Muse GitHub App cannot create repositories (403 Resource not accessible by integration on POST /user/repos). Anas must create the empty public repo once (github.com/new, name pakistan-job-test-preparation, no README/gitignore/license), ensure the Muse GitHub App has access to it (All repositories or select it), then Muse pushes the snapshot and links Vercel via create_git_project (team muhammad-anas-dev) for auto-deploy on every push. Note: existing Vercel project was created by file upload; create_git_project may create/reuse a git-linked project — verify production domain stays pakistan-job-test-preparation.vercel.app after linking, and disable SSO deployment protection if re-enabled.
