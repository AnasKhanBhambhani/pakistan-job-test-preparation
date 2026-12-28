# Pakistan Job Test Preparation — Vercel site

Live: https://pakistan-job-test-preparation.vercel.app
Repo: https://github.com/AnasKhanBhambhani/pakistan-job-test-preparation (branch main)
Vercel project: pakistan-job-test-preparation (team muhammad-anas-dev), git-linked to the repo above.
SSO deployment protection is disabled so the site is public.
The old file-upload project was renamed to pakistan-job-test-preparation-legacy (no longer used).

## Auto-deploy pipeline (live since 2026-12-29)
Every push to GitHub `main` automatically starts a Vercel production deployment.
Future workflow: edit `build.py` / `source-data.json` -> `python3 build.py` (regenerates `public/`)
-> push to GitHub `main` -> Vercel auto-deploys. No manual upload needed.

## Source
`build.py` regenerates `public/` from `source-data.json` (47 tests/jobs, 4,329 MCQs, 49 routes).
Repo layout: build.py + source-data.json + vercel.json (framework null, outputDirectory public)
+ public/ (79 static files; routes are directories with index.html).
When a custom domain is bought, add it to the Vercel project and update the canonical/sitemap
base URL in build.py, then rebuild and push.

## Domain note (2026-12-29)
`pakistan-job-test-preparation.vercel.app` is still attached to the legacy project; the alias was
manually assigned to the git project's production deployment. Until the domain is moved in the
Vercel dashboard (legacy project -> Settings -> Domains -> remove, then add it to the git-linked
project), after each push verify the main domain points at the newest production deployment and
re-assign the alias if needed. The git project's own production domain
`pakistan-job-test-preparation-omega.vercel.app` always updates automatically.
