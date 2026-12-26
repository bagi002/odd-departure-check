#!/usr/bin/env bash
# Build the documentation: build/docs/html with needs.json inside.
# Every warning is an error: broken links, missing fields, wrong IDs.
source "$(dirname "$0")/common.sh"

rm -rf "$BUILD/docs/html"
python3 -m sphinx -W --keep-going --quiet -b html \
  -d "$BUILD/docs/doctrees" docs "$BUILD/docs/html"
echo "Documentation: build/docs/html/index.html"
