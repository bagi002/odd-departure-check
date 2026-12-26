---
name: write-issue-and-pr
description: Write GitHub issues, branch names, commit messages and pull request descriptions for this repository, and open them with gh. Use it whenever work is planned as an issue, committed, or proposed as a pull request.
---

# Write issues and pull requests

The workflow is in `CONTRIBUTING.md`: issue → branch from `dev` → commits → pull request to `dev` →
green pipeline and one approval → squash merge.

Use `gh`. Show the text before you open anything, unless you were asked to open it directly.

## Issue

One issue is one result that can be merged within a day or two. Otherwise split it.

Title: `[TYPE] What will be true afterwards`, with `FEAT`, `BUG`, `DOCS`, `INFRA` or `QUESTION`.

```markdown
## Description
What needs to be done.

## Goal
Why it matters. Name the requirement, use case or milestone (REQ-…, UC-…, Milestone 1).

## Proposed solution
How to approach it. Leave it out if the choice is open.

## Acceptance criteria
- [ ] Something a reviewer can check with yes or no
- [ ] …
```

- Somebody who was not in the discussion must understand it.
- Search first: `gh issue list --search "…" --state all`.
- A bug adds: steps to reproduce, expected and actual result, commit, scenario, route and seed.

```bash
gh issue create --title "[FEAT] …" --body-file issue.md --assignee @me
```

## Branch

```bash
git fetch origin && git switch -c feature/speed-limit-check origin/dev
```

`feature/`, `fix/`, `docs/` or `chore/`, lowercase with hyphens, no issue number.

## Commit

```text
#<issue> <type>(<scope>): <imperative, lowercase, no full stop>

Why, if the change does not explain itself.
```

- Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `style`, `chore`, `ci`. The scope is
  mandatory: `monitor`, `requirements`, `architecture`, `tests`, `ci`.
- One logical change for each commit. Test code and the code it tests belong together.
- Name the test case or requirement: `#12 feat(monitor): implement TC-UNIT-004 stale input`

## Pull request

Before you open it: run `make check`, merge `origin/dev`, and read your own diff.

Title: `#<issue> [TYPE] What changes`. It becomes the commit message on `dev`.

Fill in `.github/pull_request_template.md`:

- **Related issue:** `Closes #12`. The issue closes when the pull request is merged.
- **Changes:** what is different now, and why this way. Start with what the reviewer should look at.
  Do not list files.
- **Traceability:** the IDs that were added or changed.
- **Testing:** what you ran and what it showed. Tick only what you did.
- **AI assistance:** what the AI wrote and how it was checked. The final report needs this, so be
  concrete.

```bash
gh pr create --base dev --title "#12 [FEAT] …" --body-file pr.md
```

- The base is always `dev`. A pull request to `main` fails the pipeline.
- Ask for a review once *PR gate* is green.
- Answer every review comment, with a change or a reason. Do not force-push during a review.
- Never approve your own work, and never merge without an approval.
