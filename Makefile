# validate.py needs tomllib, which is Python 3.11+. macOS ships 3.9 at
# /usr/bin/python3, so hardcoding that path made `make check-structure`
# impossible to run locally while CI passed. Override with `make PYTHON=...`.
PYTHON ?= python3

.PHONY: help check-chrome check-aaa check-pa11y check-lighthouse check-audit check-responsive check-links check-schema check-cloudcdn check-wordlist build build-apex build-atlas build-kinetic build-lucid build-quill build-stablo build-velocity build-voxt check check-contrast check-weight check-structure clean preview

help:
	@echo "SSG theme showcase"
	@echo ""
	@echo "  make build            Build all themes into public/"
	@echo "  make build-apex       Build the Apex theme"
	@echo "  make build-atlas      Build the Atlas theme"
	@echo "  make build-cadence    Build the Cadence theme"
	@echo "  make build-cipher     Build the Cipher theme"
	@echo "  make build-control-centre  Build the Control Centre theme"
	@echo "  make build-covenant   Build the Covenant theme"
	@echo "  make build-hearth     Build the Hearth theme"
	@echo "  make build-intent     Build the Intent theme"
	@echo "  make build-kairo      Build the Kairo theme"
	@echo "  make build-kaishi     Build the Kaishi theme"
	@echo "  make build-kinetic    Build the Kinetic theme"
	@echo "  make build-lucid      Build the Lucid theme"
	@echo "  make build-jspassgen  Build the jspassgen theme"
	@echo "  make build-noir       Build the Noir theme"
	@echo "  make build-passmcp    Build the passmcp theme"
	@echo "  make build-prism      Build the Prism theme"
	@echo "  make build-quill      Build the Quill theme"
	@echo "  make build-curio      Build the Curio theme"
	@echo "  make build-signal     Build the Signal theme"
	@echo "  make build-stablo     Build the Stablo theme"
	@echo "  make build-steward    Build the Steward theme"
	@echo "  make build-velocity   Build the Velocity theme"
	@echo "  make build-visage     Build the Visage theme"
	@echo "  make build-vista      Build the Vista theme"
	@echo "  make build-sebastienrousseau  Build the sebastienrousseau site theme"
	@echo "  make build-corrallib  Build the corrallib site theme"
	@echo "  make build-jspassgen-site  Build the jspassgen.com site theme"
	@echo "  make build-audioanalyser  Build the audioanalyser.pro site theme"
	@echo "  make build-kyberlib  Build the kyberlib.com site theme"
	@echo "  make build-rustlogs  Build the rustlogs.com site theme"
	@echo "  make build-vrdlib    Build the vrdlib.com site theme"
	@echo "  make build-crypto-service  Build the crypto-service.co site theme"
	@echo "  make build-pain001   Build the pain001.com site theme"
	@echo "  make build-eaglerex  Build the eaglerex.com site theme"
	@echo "  make build-camt053   Build the camt053.com site theme"
	@echo "  make build-static-site-generator  Build the static-site-generator.com site theme"
	@echo "  make build-hshlib    Build the hshlib.com site theme"
	@echo "  make build-password-generator  Build the password-generator.pro site theme"
	@echo "  make build-minifunctions  Build the minifunctions.com site theme"
	@echo "  make build-voxt       Build the Voxt theme"
	@echo "  make check            Run every gate (structure, contrast, weight, audit, responsive, aaa)"
	@echo "  make check-cloudcdn   Verify local theme rasters against the CloudCDN checkout"
	@echo "  make clean            Remove build output"
	@echo "  make screenshots      Recapture the gallery screenshots from the build"

build:
	@bash scripts/build.sh all

build-quill:
	@bash scripts/build.sh quill

build-stablo:
	@bash scripts/build.sh stablo

build-apex:
	@bash scripts/build.sh apex

build-atlas:
	@bash scripts/build.sh atlas

.PHONY: build-kaishi build-prism

.PHONY: build-cadence build-cipher build-control-centre build-covenant build-hearth build-intent build-kairo build-noir build-curio build-passmcp build-jspassgen build-signal build-steward build-visage

build-cadence:
	@bash scripts/build.sh cadence

build-cipher:
	@bash scripts/build.sh cipher

build-control-centre:
	@bash scripts/build.sh control-centre

build-covenant:
	@bash scripts/build.sh covenant

build-hearth:
	@bash scripts/build.sh hearth

build-intent:
	@bash scripts/build.sh intent

build-kairo:
	@bash scripts/build.sh kairo

build-kaishi:
	@bash scripts/build.sh kaishi

build-kinetic:
	@bash scripts/build.sh kinetic

build-lucid:
	@bash scripts/build.sh lucid

build-noir:
	@bash scripts/build.sh noir

build-prism:
	@bash scripts/build.sh prism

build-curio:
	@bash scripts/build.sh curio

build-signal:
	@bash scripts/build.sh signal

build-steward:
	@bash scripts/build.sh steward

build-velocity:
	@bash scripts/build.sh velocity

build-visage:
	@bash scripts/build.sh visage

build-voxt:
	@bash scripts/build.sh voxt

.PHONY: build-vista build-sebastienrousseau build-corrallib build-jspassgen-site build-audioanalyser build-kyberlib build-rustlogs build-vrdlib build-crypto-service build-pain001 build-eaglerex build-camt053 build-static-site-generator build-hshlib build-password-generator build-minifunctions

build-vista:
	@bash scripts/build.sh vista

build-sebastienrousseau:
	@bash scripts/build.sh sebastienrousseau

build-corrallib:
	@bash scripts/build.sh corrallib

build-jspassgen-site:
	@bash scripts/build.sh jspassgen-site

build-audioanalyser:
	@bash scripts/build.sh audioanalyser

build-kyberlib:
	@bash scripts/build.sh kyberlib

build-rustlogs:
	@bash scripts/build.sh rustlogs

build-vrdlib:
	@bash scripts/build.sh vrdlib

build-crypto-service:
	@bash scripts/build.sh crypto-service

build-pain001:
	@bash scripts/build.sh pain001

build-eaglerex:
	@bash scripts/build.sh eaglerex

build-camt053:
	@bash scripts/build.sh camt053

build-static-site-generator:
	@bash scripts/build.sh static-site-generator

build-hshlib:
	@bash scripts/build.sh hshlib

build-password-generator:
	@bash scripts/build.sh password-generator

build-minifunctions:
	@bash scripts/build.sh minifunctions

build-passmcp:
	@bash scripts/build.sh passmcp

build-jspassgen:
	@bash scripts/build.sh jspassgen

# `check-weight` needs a build to inspect, so it depends on one. The other
# two gates read source and run standalone.
check: test check-structure check-contrast check-wordlist build check-weight check-sri check-a11y-report check-chrome check-audit check-responsive check-aaa check-links check-pa11y check-schema
	@echo "All gates passed."

# Unit tests for the scripts that rewrite built HTML. Standard library only
# (unittest), so they need nothing installed and run first.
.PHONY: test
test:
	@PYTHONDONTWRITEBYTECODE=1 $(PYTHON) -m unittest discover -s tests/unit -v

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

check-structure:
	@$(PYTHON) scripts/validate.py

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
