#!/usr/bin/env bash
# Apply the rules in rulesets/ to GitHub: protect.sh [on | off] [owner/repo]
# "off" keeps the rules but does not enforce them. Safe to run again after a change.
source "$(dirname "$0")/../ci/common.sh"
case "${1:-on}" in
  on) enforcement=active ;;
  off) enforcement=disabled ;;
  *) echo "usage: $0 [on|off] [owner/repo]" >&2; exit 2 ;;
esac
repo="${2:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"

for file in infrastructure/github/rulesets/*.json; do
  rule="$(python3 -c 'import json, sys
rule = json.load(open(sys.argv[1])); rule["enforcement"] = sys.argv[2]
print(json.dumps(rule))' "$file" "$enforcement")"
  name="$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["name"])' "$file")"
  id="$(gh api "repos/$repo/rulesets" --jq ".[] | select(.name == \"$name\") | .id")"
  if [[ -n "$id" ]]; then
    gh api --silent --method PUT "repos/$repo/rulesets/$id" --input - <<<"$rule"
  else
    gh api --silent --method POST "repos/$repo/rulesets" --input - <<<"$rule"
  fi
  echo "$enforcement: $name"
done
