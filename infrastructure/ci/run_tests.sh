#!/usr/bin/env bash
# Stages 3 to 5: run_tests.sh unit | integration | qa
# Runs the tests in src/<package>/test/<level> and writes build/junit/<level>.xml.
source "$(dirname "$0")/common.sh"

level="${1:-}"
case "$level" in
  unit | integration | qa) ;;
  *) echo "usage: $0 unit|integration|qa" >&2; exit 2 ;;
esac

if [[ "$level" == unit ]]; then
  section "Tests of the infrastructure tools"
  python3 -m pytest -q -p no:cacheprovider infrastructure/tests
fi

section "Tests of the project: $level"
mapfile -t folders < <(find src -type d -path "*/test/$level" | sort)
if [[ ${#folders[@]} -eq 0 ]]; then
  echo "No src/<package>/test/$level folder yet, nothing to run."
  exit 0
fi

mkdir -p "$BUILD/junit"
# The pipeline brings the workspace from the build stage. On your machine, build what changed.
if [[ -n "${CI:-}" && -f "$BUILD/ros/install/setup.bash" ]]; then
  build_image
else
  build_ros
fi
in_ros "source build/ros/install/setup.bash && python3 -m pytest -v -p no:cacheprovider \
  --import-mode=importlib --junitxml=build/junit/$level.xml ${folders[*]}"
