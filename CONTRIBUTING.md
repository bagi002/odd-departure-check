# How we work

## The way of a change

1. **Issue.** Every change starts with one.
2. **Branch** from `dev`: `feature/short-name`, `fix/…`, `docs/…` or `chore/…`, lowercase with
   hyphens and without the issue number.
3. **Commits** name the issue: `#12 feat(monitor): add speed limit check`.
4. **Pull request to `dev`**, with `Closes #12`.
5. **Pipeline and review.** The check *PR gate* must pass and one teammate must approve. A new
   push needs a new approval.
6. **Squash and merge.** The issue is closed and GitHub deletes the branch.
7. **Delete your local copy** of the branch. See [below](#finished-branches).

Nobody pushes to `dev` or `main` directly, and nobody opens a pull request to `main`. The
release pipeline is the only way from `dev` to `main`.

Merge within a day or two. Small pull requests get better reviews. To catch up with `dev`, run
`git fetch origin && git merge origin/dev`.

## Finished branches

A branch lives as long as its pull request. After the merge nobody needs it: GitHub deletes it by
itself, and you delete the copy on your computer:

```bash
git switch dev && git pull --prune
git branch -D docs/short-name
```

`-D` is needed because we squash: Git does not see that the branch was merged. So check first that
the pull request really is merged.

- Do not continue on a merged branch. Start a new one from `dev`.
- If a pull request is closed without a merge, its author deletes the branch.
- `main`, `dev` and `gh-pages` (the published documentation) always stay.

## Commit messages

`#<issue> <type>(<scope>): <what it does>`, in the imperative.

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `style`, `chore`, `ci`.

## Reviewing

Approving means: I understand it, and it can be merged. Look for:

- Does it do what the issue asks?
- Requirements: can you name the test that decides each one? Does every number have a reason?
- Architecture: does each element satisfy a requirement, and have a test case?
- Code: is there a test that would fail without the change?
- Is the documentation still true after this change?

## Releasing

Actions → *Release* → *Run workflow* on `dev`, or:

```bash
gh workflow run release.yml --ref dev -f bump=patch     # or minor, major
gh workflow run release.yml --ref dev -f dry_run=true   # try it without pushing
```

The pipeline checks `dev`, merges it into `main` with the new number in `VERSION`, tags it,
creates the GitHub release, merges `main` back into `dev` and publishes the documentation. Make
a release for each milestone, so that what was handed in stays available.

## The rules in GitHub

They are files in `infrastructure/github`. See its
[README](infrastructure/README.md#repository-settings).
