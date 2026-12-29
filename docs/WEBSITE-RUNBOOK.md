<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# themes.static-site-generator.com Website Runbook

Domain: themes.static-site-generator.com · Repository: sebastienrousseau/ssg-themes.github.io · Worker: ssg-themes
Last verified: 2026-12-26

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. It is a host in the
`static-site-generator.com` zone. Zone-wide settings are kept in the
[runbook of the main site](https://github.com/sebastienrousseau/static-site-generator.github.io/blob/main/docs/WEBSITE-RUNBOOK.md)
and are not repeated here.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `ssg-themes` is now `static-site-generator-themes` and
  `ssg-themes-preview` is now `static-site-generator-themes-preview`;
  earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route
  `themes.static-site-generator.com/*` (`wrangler.jsonc`; 2026-12-26
  `npx wrangler@4.168.0 deploy --dry-run` passes for both).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` answers `/404/` and `/fr/404/` with
  status 404; 2026-12-26 `wrangler dev`: both 404, `/no-such-page/` 404,
  `/fr/nope/` 404 with the French page).
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/build.yml`, jobs `preview` and `production`;
  `scripts/deploy.sh` checks nine addresses after each deployment).
- [x] Deploy token created by the owner and stored as a secret (2026-12-26
  `gh secret list`: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`).
- [x] GitHub Pages off; GitHub holds the source only (2026-12-26 `gh api
  repos/{owner}/{repo}/pages`: 404, and the live checks pass afterwards).

## 2. Cloudflare zone

- [x] Host proxied (2026-12-26 `curl -I`: `server: cloudflare`).
- [x] Retired paths answer 301. `scripts/edge_files.py` writes them to
  `_redirects`, 1,711 rules against a limit of 2,000, and the build fails
  above it (2026-12-26 `wrangler dev`: `/academic/ar/` 301 to `/academic/`).
- [ ] `/index.html` and a missing trailing slash in one 301. The Worker answers
  307 (2026-12-26 `wrangler dev`: `/blog` 307 to `/blog/`). Pending: owner zone
  rule.
- [x] Security headers come from the zone (2026-12-26: HSTS, Referrer-Policy,
  Permissions-Policy, X-Frame-Options). The Content Security Policy is in each
  page. No `_headers` file is uploaded.
- [ ] Asset cache rule covers this host. Pending: check after the first
  production deployment.
- [x] security.txt (`.well-known/security.txt`, copied by `scripts/build.sh`).

## 3. Build

- [x] ssg pinned in `.github/ssg-version`, and a daily workflow proposes the
  next release.
- [x] Unpublished outputs left out (`public/.assetsignore`, written by
  `scripts/edge_files.py`).
- [x] No development host in the output (`scripts/seo_audit.py`).

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use `/x/`; titles up to 60;
  descriptions of 110 to 160, unique; one h1 (2026-12-26 `make check-seo` and
  `make check-seo-proof`: 504 indexable pages, 0 findings, 5,040 points of
  5,040). An earlier entry ticked the description rule while the audit
  accepted 70 characters; the audit now enforces 110.
- [x] Thin sample pages of the demos are noindex (`scripts/index_policy.py`:
  208 pages).
- [x] noindex on the 404 pages; not in the sitemap.
- [x] JSON-LD valid, with fields and types checked against schema.org and
  Google's rules (`make check-schema`: 778 pages).
- [x] llms.txt, for the gallery and for every theme.
- [x] Image alt, width and height; social cards from cloudcdn.pro.

## 5. Search consoles

- [x] Google and Bing: sitemap submitted again on 2026-12-26, after v0.0.8.
- [x] Ahrefs: the sitemap is a named source of the site audit (2026-12-26).
- [ ] Ahrefs: a complete audit. The one of 2026-12-26 stopped at 399 internal
  addresses, when the month's crawl credits ran out.

## 6. Release

- [x] v0.0.8 merged as pull request 86 and released (2026-12-26).

## 7. Verification (live domain, after deploy)

- [x] `scripts/deploy.sh check https://themes.static-site-generator.com` passes
  (2026-12-26, nine addresses).

## Going back

`npx wrangler@4.168.0 rollback --env=production` restores the previous version
of the Worker. GitHub Pages is off, so it is no longer a way back.

## Log

- 2026-12-26: move to Workers static assets prepared on feat/v0.0.8 and tested
  locally.
- 2026-12-26: v0.0.8 live on Workers, and GitHub Pages turned off.
- 2026-12-26: Cloudflare adds its JavaScript Detections script to each page of
  the zone. The page policy blocks it, which logs one console error. The owner
  chose to leave the zone setting as it is.
