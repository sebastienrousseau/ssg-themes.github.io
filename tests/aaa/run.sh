#!/usr/bin/env bash
set -euo pipefail

# Measures the AAA claims the themes make, against the built site. The page
# set is discovered from public/ (see pages.mjs), so every theme shipped in
# themes/ is visited and a new one is covered the day it lands.
#
# The repository's other gates read source: `contrast.py` checks the tokens a
# stylesheet declares, which is necessary but not sufficient — a token can
# pass in isolation and still be rendered on a ground it was never paired
# with. These four suites check what a browser actually paints, in both
# colour schemes:
#
#   modes.mjs   every theme in light, dark and system modes, including proof
#               that an explicit choice overrides the operating-system mode
#   header-words.mjs  no word in a site header splits across two lines, on
#               every home page at 11 widths
#   still.mjs   Generator and Dashboard, visited often enough to see a layout
#               shift that depends on when a script runs
#   finder.mjs  the gallery search, in both languages and without JavaScript
#   a11y.mjs    every rendered text run against its real computed background
#               (7:1, or 4.5:1 for large text), every non-inline target at
#               44x44, heading order, landmarks, accessible names
#   reflow.mjs  every page x 11 viewports x 2 schemes, asserting no horizontal
#               scrolling and no element wider than the viewport
#   focus.mjs   tabs every page at 7 widths and hit-tests each focus ring, so
#               2.4.11 and 2.4.12 are decided by paint order rather than by
#               rectangle overlap - a skip link above the masthead overlaps it
#               legitimately, and only elementFromPoint can tell the two apart
#
# Requires Playwright. `npm install --no-save @playwright/test` then
# `npx playwright install chromium` if it is absent.

cd "$(git rev-parse --show-toplevel)"
PORT="${AAA_PORT:-8732}"
export BASE="http://127.0.0.1:${PORT}"

[[ -d public ]] || { echo "error: run \`make build\` first" >&2; exit 1; }
# CI installs Playwright under tests/responsive for the other browser gates;
# locally it is usually at the repository root. Accept either rather than
# making the caller install the same thing twice.
#
# NODE_PATH does not help here: it is honoured by CommonJS require() and
# ignored by ESM import, and these suites are ESM. ESM resolves by walking
# node_modules directories upward from the importing *file*, so the package
# has to be reachable on that path - hence the symlink rather than a variable.
NM=""
for candidate in node_modules tests/responsive/node_modules; do
  if [[ -d "${candidate}/@playwright/test" ]]; then
    NM="${PWD}/${candidate}"
    break
  fi
done
# The install has disappeared mid-run more than once on a memory-pressured
# machine, and the failure surfaces as a module-not-found trace that says
# nothing about its cause. `npm ci` is idempotent and the lockfile is right
# here, so restore it rather than making a person read a stack trace.
if [[ -z "${NM}" && -f tests/responsive/package-lock.json ]]; then
  echo "playwright: not installed, restoring from tests/responsive/package-lock.json" >&2
  (cd tests/responsive && npm ci >/dev/null 2>&1) || true
  [[ -d "tests/responsive/node_modules/@playwright/test" ]] \
    && NM="${PWD}/tests/responsive/node_modules"
fi
if [[ -z "${NM}" ]]; then
  echo "error: @playwright/test not installed — see the header of this file" >&2
  exit 1
fi
if [[ "${NM}" != "${PWD}/tests/aaa/node_modules" ]]; then
  ln -sfn "${NM}" tests/aaa/node_modules
fi
echo "playwright: ${NM}"

# Refuse to run if something else already holds the port: a failed bind is
# silent, and the suite would then measure whatever site that process serves.
if lsof -nP -iTCP:"${PORT}" -sTCP:LISTEN >/dev/null 2>&1; then
  echo "error: port ${PORT} is already in use; set PORT to a free port" >&2
  exit 1
fi

python3 -c '
import functools, http.server, sys
class S(http.server.ThreadingHTTPServer): request_queue_size = 128
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory="public")
S(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
' "${PORT}" >/dev/null 2>&1 &
SERVER=$!
trap 'kill "${SERVER}" 2>/dev/null || true' EXIT
for _ in $(seq 1 40); do
  curl -sf "http://127.0.0.1:${PORT}/docs/" >/dev/null && break
  sleep 0.25
done

node tests/aaa/selftest.mjs
node tests/aaa/composition-selftest.mjs
node tests/aaa/targets-selftest.mjs
node tests/aaa/focus-selftest.mjs
node tests/aaa/modes-selftest.mjs
node tests/aaa/content-first-selftest.mjs
node tests/aaa/modes.mjs
node tests/aaa/header-words.mjs
node tests/aaa/finder.mjs
node tests/aaa/still.mjs

# The page-walking gates run in AAA_BATCHES groups, each in its own browser.
# One Chromium held open across every page grows past what a constrained
# machine has free and the OS kills it — and a gate killed partway reports
# nothing at all, which reads as silence rather than as failure. Restarting
# between groups bounds the peak. Twelve groups keep even the focus walk to
# roughly 22 pages per Chromium on GitHub's constrained hosted runners. Set
# AAA_BATCHES=1 for a single pass on a machine with ample memory.
BATCHES="${AAA_BATCHES:-12}"
# AAA_PART=k/n runs only the batches whose index is k modulo n, so CI can
# split one long suite across n jobs; every batch still runs in exactly
# one of them. The default, 0/1, runs them all.
PART="${AAA_PART:-0/1}"
PART_K="${PART%/*}"
PART_N="${PART#*/}"
if [[ ! "${PART_K}" =~ ^[0-9]+$ || ! "${PART_N}" =~ ^[1-9][0-9]*$ ]] || (( PART_K >= PART_N )); then
  echo "error: AAA_PART must be k/n with 0 <= k < n, not '${PART}'" >&2
  exit 1
fi
run_batched() {
  local gate="$1" i attempt log
  for (( i = 0; i < BATCHES; i++ )); do
    (( i % PART_N == PART_K )) || continue
    log="$(mktemp -t "aaa-${gate}-${i}.XXXXXX")"
    for attempt in 1 2; do
      echo "${gate}: batch $((i + 1))/${BATCHES} (attempt ${attempt}/2)"
      if AAA_SLICE="${i}/${BATCHES}" node "tests/aaa/${gate}.mjs" 2>&1 | tee "${log}"; then
        break
      fi
      # Accessibility failures are deterministic and must never be retried
      # away. Hosted Chromium can occasionally exit without an assertion,
      # however; one fresh process distinguishes that from a real defect.
      if grep -Eq '(^| )FAIL([ :]|$)' "${log}" || (( attempt == 2 )); then
        echo "::error title=AAA ${gate} batch failed::${gate} batch $((i + 1))/${BATCHES} exited unsuccessfully"
        rm -f "${log}"
        return 1
      fi
      echo "::warning title=AAA ${gate} browser retry::${gate} batch $((i + 1))/${BATCHES} exited without an assertion; retrying in a fresh browser"
      sleep 2
    done
    rm -f "${log}"
    # Give the runner a moment to reap Chromium's renderer processes before
    # the next isolated browser starts.
    sleep 1
  done
}

# Composition: cropped or stretched images, a photograph used twice on one
# page, and text laid over text. None of the other suites can see any of it.
#
# AAA_SUITES runs a subset. CI runs one suite per job, in parallel: run in
# sequence in one job, the five outgrew its time limit at ~420 pages.
#
# fonts: the computed family of every text-bearing element, form control,
# code block and inline SVG text on every page, against the two Skeletonic
# stacks (see tests/aaa/fonts.mjs). About 45 s for the whole site.
#
# content-first: the h1 and opening paragraph come first in the DOM, sit
# above the fold at 390x844 uncovered, are set at 16px/1.5 or more, and
# render with JavaScript off (see tests/aaa/content-first.mjs).
for suite in ${AAA_SUITES:-a11y reflow focus gradient composition fonts content-first}; do
  case "${suite}" in
    a11y | reflow | focus | gradient | composition | fonts | content-first) run_batched "${suite}" ;;
    *) echo "error: unknown AAA suite '${suite}'" >&2; exit 1 ;;
  esac
done
