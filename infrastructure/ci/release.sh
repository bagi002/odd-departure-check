#!/usr/bin/env bash
# Release the checked commit of dev: release.sh patch | minor | major [--dry-run]
#
#   1. merge the commit into main, with the new number in VERSION
#   2. tag that merge commit vX.Y.Z
#   3. merge main back into dev
#
# Run by the Release pipeline. HEAD must be the commit that passed the checks.
source "$(dirname "$0")/common.sh"

bump="${1:-}"
dry_run="${2:-}"
IFS=. read -r major minor patch <VERSION
case "$bump" in
  major) version="$((major + 1)).0.0" ;;
  minor) version="$major.$((minor + 1)).0" ;;
  patch) version="$major.$minor.$((patch + 1))" ;;
  *) echo "usage: $0 patch|minor|major [--dry-run]" >&2; exit 2 ;;
esac
tag="v$version"
source_commit="$(git rev-parse HEAD)"

if git ls-remote --exit-code --tags origin "refs/tags/$tag" >/dev/null; then
  echo "Tag $tag exists already." >&2
  exit 1
fi
git fetch origin main dev

section "Merge $source_commit into main as $tag"
git checkout -B main origin/main
git merge --no-ff --no-commit "$source_commit"
echo "$version" >VERSION
git add VERSION
git commit -m "release: $tag"
git tag -a "$tag" -m "Release $tag"

section "Merge main back into dev"
git checkout -B dev origin/dev
git merge --no-ff -m "release: merge $tag back into dev" main

if [[ "$dry_run" == --dry-run ]]; then
  section "Dry run: nothing pushed"
  git log --oneline --graph -8 main dev
  exit 0
fi

# All or nothing: main, dev and the tag move together.
git push --atomic origin main dev "refs/tags/$tag"
if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
  echo "tag=$tag" >>"$GITHUB_OUTPUT"
fi
