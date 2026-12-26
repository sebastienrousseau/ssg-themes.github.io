#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Takes the gallery's pictures from the built site into a CloudCDN checkout.
# Usage: theme_shots.sh elements|demo <cloudcdn-checkout>
#   elements  every theme's elements, for its page in the gallery
#   demo      the README's demo, named after VERSION
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
KIND="$1"
CDN="$2"
PORT="${SHOT_PORT:-8733}"
[[ -d public ]] || { echo "error: run \`make build\` first" >&2; exit 1; }

captures="$(mktemp -d)"
python3 -m http.server "${PORT}" --bind 127.0.0.1 -d public >/dev/null 2>&1 &
server=$!
trap 'kill "${server}" 2>/dev/null || true; rm -rf "${captures}"' EXIT
for _ in $(seq 1 40); do
  curl -sf "http://127.0.0.1:${PORT}/" >/dev/null && break
  sleep 0.25
done

export BASE="http://127.0.0.1:${PORT}"
case "${KIND}" in
  elements)
    SHOT_OUT="${captures}" node tests/aaa/elements.mjs
    python3 scripts/theme_shots.py encode "${captures}" "${CDN}"
    ;;
  demo)
    DEMO_OUT="${captures}" DEMO_CDN="${CDN}" node tests/aaa/demo.mjs
    magick -delay 220 -loop 0 "${captures}"/[0-9].png -quality 78 -define webp:method=6 \
      "${CDN}/clients/static-site-generator/v1/images/demo-themes-$(<VERSION).webp"
    ;;
  *) echo "error: unknown pictures '${KIND}'" >&2; exit 2 ;;
esac
