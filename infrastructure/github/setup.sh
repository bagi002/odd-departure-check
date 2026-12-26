#!/usr/bin/env bash
# Configure the GitHub repository: setup.sh [owner/repo]
# Needs gh with admin rights, and the branches main and dev on GitHub. Safe to run again.
source "$(dirname "$0")/../ci/common.sh"
repo="${1:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"

section "Default branch and merging"
gh repo edit "$repo" --default-branch dev --delete-branch-on-merge \
  --enable-squash-merge --enable-merge-commit=false --enable-rebase-merge=false
gh api --silent --method PATCH "repos/$repo" \
  -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY

section "GitHub Pages, deployed by the pipelines"
if ! gh api --silent "repos/$repo/pages" 2>/dev/null; then
  gh api --silent --method POST "repos/$repo/pages" -f build_type=workflow
fi

section "Deploy key of the release pipeline"
if [[ "$(gh secret list --repo "$repo" --json name --jq '.[].name')" == *RELEASE_DEPLOY_KEY* ]]; then
  echo "RELEASE_DEPLOY_KEY exists already."
else
  folder="$(mktemp -d)"
  trap 'rm -rf "$folder"' EXIT
  ssh-keygen -q -t ed25519 -N "" -C "release pipeline" -f "$folder/key"
  gh repo deploy-key add "$folder/key.pub" --repo "$repo" --title "release pipeline" --allow-write
  gh secret set RELEASE_DEPLOY_KEY --repo "$repo" <"$folder/key"
fi
