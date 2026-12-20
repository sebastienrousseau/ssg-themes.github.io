# validate.py needs tomllib, which is Python 3.11+. macOS ships 3.9 at
# /usr/bin/python3, so hardcoding that path made `make check-structure`
# impossible to run locally while CI passed. Override with `make PYTHON=...`.
PYTHON ?= python3

.PHONY: help check-chrome check-aaa check-pa11y check-lighthouse check-audit check-responsive check-links check-schema check-cloudcdn check-wordlist build build-apex build-atlas build-kinetic build-lucid build-quill build-stablo build-voxt check check-contrast check-weight check-structure clean preview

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
	@echo "  make build-passphrase  Build the Passphrase theme"
	@echo "  make build-noir       Build the Noir theme"
	@echo "  make build-relay      Build the Relay theme"
	@echo "  make build-prism      Build the Prism theme"
	@echo "  make build-quill      Build the Quill theme"
	@echo "  make build-curio      Build the Curio theme"
	@echo "  make build-signal     Build the Signal theme"
	@echo "  make build-stablo     Build the Stablo theme"
	@echo "  make build-steward    Build the Steward theme"
	@echo "  make   Build the Velocity theme"
	@echo "  make build-visage     Build the Visage theme"
	@echo "  make build-vista      Build the Vista theme"
	@echo "  make build-profile    Build the Profile theme"
	@echo "  make build-fleet      Build the Fleet theme"
	@echo "  make build-keystone   Build the Keystone theme"
	@echo "  make build-spectrum   Build the Spectrum theme"
	@echo "  make build-enclave    Build the Enclave theme"
	@echo "  make build-journal    Build the Journal theme"
	@echo "  make build-entropy    Build the Entropy theme"
	@echo "  make build-vault      Build the Vault theme"
	@echo "  make build-remit      Build the Remit theme"
	@echo "  make build-ride       Build the Ride theme"
	@echo "  make build-statement  Build the Statement theme"
	@echo "  make build-launch     Build the Launch theme"
	@echo "  make build-digest     Build the Digest theme"
	@echo "  make build-passkey    Build the Passkey theme"
	@echo "  make build-toolkit    Build the Toolkit theme"
	@echo "  make build-metadata   Build the Metadata theme"
	@echo "  make build-orbit      Build the Orbit theme"
	@echo "  make build-specimen   Build the Specimen theme"
	@echo "  make build-studio     Build the Studio theme"
	@echo "  make build-syntax     Build the Syntax theme"
	@echo "  make build-pipeline   Build the Pipeline theme"
	@echo "  make build-scaffold   Build the Scaffold theme"
	@echo "  make build-almanac    Build the Almanac theme"
	@echo "  make build-document   Build the Document theme"
	@echo "  make build-keyless    Build the Keyless theme"
	@echo "  make build-arena      Build the Arena theme"
	@echo "  make build-avela  Build the Assistant theme"
	@echo "  make build-workspace  Build the Workspace theme"
	@echo "  make build-waveform   Build the Waveform theme"
	@echo "  make build-handbook   Build the Handbook theme"
	@echo "  make build-manual     Build the Manual theme"
	@echo "  make build-counsel    Build the Counsel theme"
	@echo "  make build-lapis      Build the Lapis theme"
	@echo "  make build-voxt       Build the Voxt theme"
	@echo "  make build-settlement Build the Settlement theme"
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

.PHONY: build-cadence build-cipher build-control-centre build-covenant build-hearth build-intent build-kairo build-noir build-curio build-relay build-passphrase build-signal build-steward build-visage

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

build-visage:
	@bash scripts/build.sh visage

build-voxt:
	@bash scripts/build.sh voxt

.PHONY: build-vista build-profile build-fleet build-keystone build-spectrum build-enclave build-journal build-entropy build-vault build-remit build-ride build-statement build-launch build-digest build-passkey build-toolkit build-metadata build-orbit build-specimen build-studio build-syntax build-pipeline build-scaffold build-almanac build-document build-keyless build-arena build-avela build-settlement build-workspace build-waveform build-handbook build-manual build-counsel build-lapis

build-vista:
	@bash scripts/build.sh vista

build-profile:
	@bash scripts/build.sh profile

build-fleet:
	@bash scripts/build.sh fleet

build-keystone:
	@bash scripts/build.sh keystone

build-spectrum:
	@bash scripts/build.sh spectrum

build-enclave:
	@bash scripts/build.sh enclave

build-journal:
	@bash scripts/build.sh journal

build-entropy:
	@bash scripts/build.sh entropy

build-vault:
	@bash scripts/build.sh vault

build-remit:
	@bash scripts/build.sh remit

build-ride:
	@bash scripts/build.sh ride

build-statement:
	@bash scripts/build.sh statement

build-launch:
	@bash scripts/build.sh launch

build-digest:
	@bash scripts/build.sh digest

build-passkey:
	@bash scripts/build.sh passkey

build-toolkit:
	@bash scripts/build.sh toolkit

build-metadata:
	@bash scripts/build.sh metadata

build-orbit:
	@bash scripts/build.sh orbit

build-specimen:
	@bash scripts/build.sh specimen

build-studio:
	@bash scripts/build.sh studio

build-syntax:
	@bash scripts/build.sh syntax

build-pipeline:
	@bash scripts/build.sh pipeline

build-scaffold:
	@bash scripts/build.sh scaffold

build-almanac:
	@bash scripts/build.sh almanac

build-document:
	@bash scripts/build.sh document

build-keyless:
	@bash scripts/build.sh keyless

build-arena:
	@bash scripts/build.sh arena

build-avela:
	@bash scripts/build.sh avela

build-workspace:
	@bash scripts/build.sh workspace

build-waveform:
	@bash scripts/build.sh waveform

build-handbook:
	@bash scripts/build.sh handbook

build-manual:
	@bash scripts/build.sh manual

build-counsel:
	@bash scripts/build.sh counsel

build-lapis:
	@bash scripts/build.sh lapis

build-relay:
	@bash scripts/build.sh relay

build-passphrase:
	@bash scripts/build.sh passphrase

build-settlement:
	@bash scripts/build.sh settlement

# `check-weight` needs a build to inspect, so it depends on one. The other
# two gates read source and run standalone.
check: test check-structure check-contrast check-wordlist build check-weight check-sri check-a11y-report check-chrome check-audit check-responsive check-aaa check-links check-pa11y check-schema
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
# THEMES="apex atlas" to report only those themes' pages.
.PHONY: check-seo
check-seo:
	@$(PYTHON) scripts/seo_audit.py public $(THEMES)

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
