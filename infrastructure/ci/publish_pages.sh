#!/usr/bin/env bash
# Put build/docs/html on the gh-pages branch: publish_pages.sh dev | main
# The branch keeps both channels; the workflow then deploys build/pages.
#
#   index.html   status page of dev and main
#   dev/         documentation of the dev branch, replaced every night
#   main/        documentation of the last release, replaced by a release
source "$(dirname "$0")/common.sh"

channel="${1:-}"
case "$channel" in
  dev | main) ;;
  *) echo "usage: $0 dev|main" >&2; exit 2 ;;
esac
repo_url="${REPO_URL:-https://github.com/bagi002/odd-departure-check}"
pages="$BUILD/pages"

git worktree remove --force "$pages" 2>/dev/null || true
if git fetch origin gh-pages 2>/dev/null; then
  git worktree add --force -B gh-pages "$pages" origin/gh-pages
else
  git worktree add --force --orphan -B gh-pages "$pages"
fi

rm -rf "${pages:?}/$channel"
cp -R "$BUILD/docs/html" "$pages/$channel"
touch "$pages/.nojekyll"
python3 infrastructure/traceability/traceability.py site --root "$pages" --repo-url "$repo_url"

git -C "$pages" add --all
git -C "$pages" commit --quiet -m "docs($channel): publish $(cat VERSION) from $(git rev-parse --short HEAD)"
git -C "$pages" push origin gh-pages
