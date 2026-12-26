#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Deploys public/ to Cloudflare Workers and checks what the host answers.
# Usage: deploy.sh preview|production        (CI only: it holds the token)
#        deploy.sh check <url>               (reads a live or local site)
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
WRANGLER="wrangler@4.168.0"

# -q: a personal .curlrc that follows redirects would hide them. Retried: a
# new version takes a few seconds to reach every location.
# expect <url> <status> [redirect target]
expect() {
  local url="$1" want="$2 ${3:-}" got="" _
  for _ in 1 2 3 4 5 6; do
    got="$(curl -q -s -o /dev/null -w '%{http_code} %{redirect_url}' "${url}" || true)"
    [[ "${got}" == "${want}" ]] && { echo "  ok    ${url} ${got}"; return 0; }
    sleep "${CHECK_WAIT:-5}"
  done
  echo "  FAIL  ${url}: '${got}', expected '${want}'" >&2
  return 1
}

check() {
  local base="${1%/}" failed=0 old new
  read -r old new _ < public/_redirects
  expect "${base}/" 200 || failed=1
  expect "${base}/fr/" 200 || failed=1
  expect "${base}/themes/blog/" 200 || failed=1
  expect "${base}/blog/" 200 || failed=1
  expect "${base}/.well-known/security.txt" 200 || failed=1
  expect "${base}/404/" 404 || failed=1
  expect "${base}/no-such-page/" 404 || failed=1
  expect "${base}/blog/_headers" 404 || failed=1
  expect "${base}${old}" 301 "${base}${new}" || failed=1
  return "${failed}"
}

case "${1:-}" in
  preview)
    log="$(mktemp)"
    npx --yes "${WRANGLER}" deploy --env="" | tee "${log}"
    check "$(grep -oE 'https://[a-z0-9.-]+\.workers\.dev' "${log}" | head -1)"
    ;;
  production)
    npx --yes "${WRANGLER}" deploy --env=production
    check "https://themes.static-site-generator.com"
    ;;
  check) check "$2" ;;
  *) echo "usage: deploy.sh preview|production|check <url>" >&2; exit 2 ;;
esac
