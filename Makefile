# validate.py needs tomllib, which is Python 3.11+. macOS ships 3.9 at
# /usr/bin/python3, so hardcoding that path made `make check-structure`
# impossible to run locally while CI passed. Override with `make PYTHON=...`.
PYTHON ?= python3

.PHONY: help check-chrome check-aaa check-pa11y check-lighthouse check-audit check-responsive check-links check-schema check-cloudcdn check-wordlist build build-research build-saas build-docs build-blog build-ide check check-contrast check-weight check-structure clean preview

help:
	@echo "SSG theme showcase"
	@echo ""
	@echo "  make build            Build all themes into public/"
	@echo "  make build-research   Build the Research theme"
	@echo "  make build-product    Build the Product theme"
	@echo "  make build-dashboard  Build the Dashboard theme"
	@echo "  make build-investment Build the Investment theme"
	@echo "  make build-ecommerce  Build the Ecommerce theme"
	@echo "  make build-portfolio  Build the Portfolio theme"
	@echo "  make build-saas       Build the SaaS theme"
	@echo "  make build-docs       Build the Docs theme"
	@echo "  make build-generator  Build the Generator theme"
	@echo "  make build-app        Build the App theme"
	@echo "  make build-blog       Build the Blog theme"
	@echo "  make build-advisor    Build the Advisor theme"
	@echo "  make build-academic   Build the Academic theme"
	@echo "  make build-cli        Build the CLI theme"
	@echo "  make build-audio      Build the Audio theme"
	@echo "  make build-science    Build the Science theme"
	@echo "  make build-payments   Build the Payments theme"
	@echo "  make build-club       Build the Club theme"
	@echo "  make build-accounting Build the Accounting theme"
	@echo "  make build-opensource Build the Opensource theme"
	@echo "  make build-specification Build the Specification theme"
	@echo "  make build-platform   Build the Platform theme"
	@echo "  make build-font       Build the Font theme"
	@echo "  make build-planner    Build the Planner theme"
	@echo "  make build-security   Build the Security theme"
	@echo "  make build-ai         Build the AI theme"
	@echo "  make build-data       Build the Data theme"
	@echo "  make build-consulting Build the Consulting theme"
	@echo "  make build-ide        Build the IDE theme"
	@echo "  make build-banking    Build the Banking theme"
	@echo "  make check            Run every gate (structure, contrast, weight, audit, responsive, aaa)"
	@echo "  make check-readability Readability and content-first gates on the build"
	@echo "  make check-cloudcdn   Verify local theme rasters against the CloudCDN checkout"
	@echo "  make clean            Remove build output"
	@echo "  make screenshots      Recapture the gallery screenshots from the build"

build:
	@bash scripts/build.sh all

build-blog:
	@bash scripts/build.sh blog

build-research:
	@bash scripts/build.sh research

.PHONY:

.PHONY: build-product build-dashboard build-investment build-ecommerce build-portfolio build-app build-generator build-advisor

build-product:
	@bash scripts/build.sh product

build-dashboard:
	@bash scripts/build.sh dashboard

build-investment:
	@bash scripts/build.sh investment

build-ecommerce:
	@bash scripts/build.sh ecommerce

build-portfolio:
	@bash scripts/build.sh portfolio

build-saas:
	@bash scripts/build.sh saas

build-docs:
	@bash scripts/build.sh docs

build-advisor:
	@bash scripts/build.sh advisor

build-ide:
	@bash scripts/build.sh ide

.PHONY: build-academic build-cli build-audio build-science build-payments build-club build-accounting build-opensource build-specification build-platform build-font build-planner build-security build-ai build-banking build-data build-consulting

build-academic:
	@bash scripts/build.sh academic

build-cli:
	@bash scripts/build.sh cli

build-audio:
	@bash scripts/build.sh audio

build-science:
	@bash scripts/build.sh science

build-payments:
	@bash scripts/build.sh payments

build-club:
	@bash scripts/build.sh club

build-accounting:
	@bash scripts/build.sh accounting

build-opensource:
	@bash scripts/build.sh opensource

build-specification:
	@bash scripts/build.sh specification

build-platform:
	@bash scripts/build.sh platform

build-font:
	@bash scripts/build.sh font

build-planner:
	@bash scripts/build.sh planner

build-security:
	@bash scripts/build.sh security

build-ai:
	@bash scripts/build.sh ai

build-data:
	@bash scripts/build.sh data

build-consulting:
	@bash scripts/build.sh consulting

build-app:
	@bash scripts/build.sh app

build-generator:
	@bash scripts/build.sh generator

build-banking:
	@bash scripts/build.sh banking

# `check-weight` needs a build to inspect, so it depends on one. The other
# two gates read source and run standalone.
check: test check-structure check-contrast check-wordlist build check-copy check-weight check-sri check-a11y-report check-chrome check-audit check-responsive check-aaa check-links check-pa11y check-schema check-seo check-seo-proof
	@echo "All gates passed."

# Unit tests for the scripts that rewrite built HTML, and for the theme
# JavaScript that runs logic of its own. Standard library only (unittest,
# node:test), so they need nothing installed and run first.
.PHONY: test
test:
	@PYTHONDONTWRITEBYTECODE=1 $(PYTHON) -m unittest discover -s tests/unit -v
	@node --test tests/unit/*.test.mjs

.PHONY: check-sri check-a11y-report

# The generator's own per-theme accessibility report must list no issues.
check-a11y-report:
	@$(PYTHON) scripts/a11y_report.py

# Every local integrity hash in public/ recomputed from the file it pins;
# post-build passes rewrite HTML and assets after the generator signs them.
check-sri:
	@$(PYTHON) scripts/verify_sri.py public

check-links:
	@bash scripts/linkcheck.sh

check-schema:
	@$(PYTHON) scripts/structured_data.py public

# Titles, descriptions, headings, canonical and hreflang, social tags,
# sitemap coverage and duplicate text across the whole domain. Give
# THEMES="research saas" to report only those themes' pages.
.PHONY: check-seo
check-seo:
	@$(PYTHON) scripts/seo_audit.py public $(THEMES)

# Every indexable page rated out of ten, and the result proved in Lean 4.
.PHONY: check-seo-proof
check-seo-proof:
	@bash scripts/seo_proof.sh

# This is intentionally separate from `check`: CI does not clone the sibling
# CloudCDN repository. Override its location with CLOUDCDN_ROOT when needed.
check-cloudcdn:
	@$(PYTHON) scripts/cloudcdn_images.py

# The password-generator themes ship their Diceware list packed inside
# main.js; this decodes each one with the page's own decoder and requires a
# byte-identical match with the source list in themes/<theme>/wordlist/.
# See scripts/diceware-wordlist.mjs.
check-wordlist:
	@node scripts/diceware-wordlist.mjs

check-structure: check-docs
	@$(PYTHON) scripts/validate.py

# README sections in the order of the standard template, no unfilled template
# token, links to files that exist, and one version everywhere.
.PHONY: check-docs
check-docs:
	@$(PYTHON) scripts/check_docs.py

check-contrast:
	@$(PYTHON) scripts/contrast.py

check-weight:
	@$(PYTHON) scripts/pageweight.py

# One header, footer and base asset set per theme and locale — see scripts/chrome.py.
check-chrome:
	@$(PYTHON) scripts/chrome.py

# Mirrors the deployed URL prefix before auditing — see scripts/audit.sh.
check-audit:
	@bash scripts/audit.sh

# Every discovered page x 13 viewports x 2 colour schemes, measured not screenshotted.
check-responsive:
	@bash tests/responsive/run.sh

# What a browser actually paints: rendered contrast against real backgrounds,
# 44px targets, heading order, and reflow at 11 widths in both schemes.
check-aaa:
	@bash tests/aaa/run.sh

# The family every visitor sees, measured in a browser on every page: text,
# form controls, code, generator chrome and SVG text in the two Skeletonic
# stacks. Part of check-aaa; this runs it alone.
.PHONY: check-fonts
check-fonts:
	@AAA_SUITES=fonts AAA_BATCHES=1 bash tests/aaa/run.sh

# Readability and content first, on the built site. check-copy reads the
# words of every page (scripts/readability.py: reading ease, sentence and
# paragraph length, the answer in the first 50 words, no throat-clearing);
# content-first.mjs reads the layout in a browser at 390x844 and 1440x900
# and with JavaScript off (the h1 and opening paragraph first, above the
# fold, at 16px/1.5, uncovered). Themes awaiting their rewrite report as
# PENDING. content-first is also part of check-aaa.
.PHONY: check-copy check-readability
check-copy:
	@$(PYTHON) scripts/readability.py

check-readability: check-copy
	@AAA_SUITES=content-first AAA_BATCHES=$${AAA_BATCHES:-4} bash tests/aaa/run.sh

# axe + htmlcs at WCAG2AAA over every built page. The two runners disagree
# often enough to be worth running both, and neither overlaps much with the
# rendered-contrast suite above.
check-pa11y:
	@bash scripts/pa11y.sh

# Mobile and desktop Lighthouse at minScore 1.0. Kept out of `check` because
# each profile wants three runs per page and a quiet machine; CI runs it alone.
.PHONY: screenshots

screenshots: build ## Recapture the gallery screenshots from the built themes
	@bash scripts/screenshots.sh

# Pictures of each theme's elements for its page in the gallery: capture from
# the build, encode into the CloudCDN checkout, record in showcase/shots.json.
# CDN=/path/to/cloudcdn.pro
.PHONY: theme-shots demo
theme-shots:
	@test -n "$(CDN)" || { echo "error: set CDN to the cloudcdn.pro checkout" >&2; exit 1; }
	@bash scripts/theme_shots.sh elements "$(CDN)"

# The README's demo, named after VERSION. Publish it on cloudcdn.pro first.
demo:
	@test -n "$(CDN)" || { echo "error: set CDN to the cloudcdn.pro checkout" >&2; exit 1; }
	@bash scripts/theme_shots.sh demo "$(CDN)"

check-lighthouse:
	@bash scripts/lighthouse.sh

clean:
	@rm -rf public dist

# Serve the built site the way it is published: at the root of its own
# host. Previously the showcase lived under a path, so a preview had to
# mirror that prefix or every root-absolute URL 404'd.
# Served by python rather than `npx http-server`. Every gate already serves
# the site this way, so previewing it needs no second mechanism and no
# network fetch; `npx --yes` downloads a package to hand over a static file
# server the standard library already provides.
preview: build ## Serve the built site as published, on :8099
	@echo "  http://127.0.0.1:8099/"
	@$(PYTHON) -m http.server 8099 --bind 127.0.0.1 -d public

contrast:
	@$(PYTHON) scripts/audit-contrast.py

validate:
	@$(PYTHON) scripts/validate-frontmatter.py
