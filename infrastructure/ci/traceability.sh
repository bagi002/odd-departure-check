#!/usr/bin/env bash
# Combine needs.json with the test results: traceability.sh dev | main | local
# Needs build/docs/html (docs.sh) and reads build/junit and docs/tests/evidence.
source "$(dirname "$0")/common.sh"

channel="${1:-local}"
report="$(python3 infrastructure/traceability/traceability.py collect \
  --needs "$BUILD/docs/html/needs.json" \
  --junit "$BUILD/junit" docs/tests/evidence \
  --out "$BUILD/docs/html/traceability.json" \
  --channel "$channel" --version "$(cat VERSION)" --commit "$(git rev-parse HEAD)" "${@:2}")" || status=$?
echo "$report"
if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
  echo "$report" >>"$GITHUB_STEP_SUMMARY"
fi
exit "${status:-0}"
