#!/usr/bin/env bash
# Stage 1: build the ROS 2 packages in src/ and the documentation.
source "$(dirname "$0")/common.sh"

section "ROS 2 packages"
if has_packages; then
  build_ros
else
  echo "No package.xml under src/ yet, nothing to build."
fi

section "Documentation"
"$ROOT/infrastructure/ci/docs.sh"
