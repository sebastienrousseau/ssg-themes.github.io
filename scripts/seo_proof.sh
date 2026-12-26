#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
# Rates every indexable page of public/ out of ten and proves the result in
# Lean 4: seo_facts.py measures, .github/lean/SeoRules.lean holds the rules,
# SeoProofs.lean the statements. Prints each page that loses a point.
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
export PATH="${HOME}/.elan/bin:${PATH}"
WORK="$(mktemp -d)"
trap 'rm -rf "${WORK}"' EXIT
cp .github/lean/*.lean .github/lean/lean-toolchain "${WORK}/"

python3 scripts/seo_facts.py public "${WORK}/SeoFacts.lean"
cd "${WORK}"
export LEAN_PATH="${WORK}"
lean -o SeoRules.olean SeoRules.lean
lean -o SeoFacts.olean SeoFacts.lean
lean SeoReport.lean | while read -r word address rule; do
  [[ "${word}" == lost ]] || { echo "${word} ${address} ${rule}"; continue; }
  echo "  FAIL  ${rule}: $(grep "^${address} " SeoFacts.lean.txt | cut -d' ' -f2)"
done
lean SeoProofs.lean | tee proof.log
lean DesignSystemProofs.lean

# The kernel's own axioms only: no `sorry`, no trusted compiler.
if grep -qE 'sorryAx|ofReduceBool|trustCompiler' proof.log || ! grep -q 'ready_for_search' proof.log; then
  echo "error: the proof rests on something unproved" >&2
  exit 1
fi
echo "seo proof: every indexable page scores 10/10"
