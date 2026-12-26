# Infrastructure

| Folder | Content |
|---|---|
| `ci/` | The scripts that the pipelines run. They run on your machine too. |
| `docker/` | The ROS 2 container that builds and tests `src/` |
| `traceability/` | Coverage and results of requirements, architecture and tests, and the status page |
| `github/` | Repository rules as files |
| `tests/` | Tests of the tools in this folder |

## Pipelines

GitHub reads pipelines from `.github/workflows`. Those files only say when and in which order,
the work is done by the scripts in `ci/`.

| Stage | Script |
|---|---|
| 1 Build | `build.sh`: ROS 2 packages, and the documentation with every warning as an error |
| 2 Static checks | `static.sh`: provided inputs unchanged, ruff, shellcheck, actionlint |
| 3 Unit tests | `run_tests.sh unit`: also the tests of these tools |
| 4 Integration tests | `run_tests.sh integration` |
| 5 QA tests | `run_tests.sh qa` |

`quality-gate.yml` holds the five stages. `pr.yml`, `nightly.yml` and `release.yml` all call it.

| After the stages | Nightly | Release |
|---|---|---|
| Version, tag, `dev` → `main` → `dev` | | `release.sh` |
| Documentation | `docs.sh`, channel `dev` | `docs.sh`, channel `main` |
| Traceability | `traceability.sh dev` | `traceability.sh main` |
| GitHub Pages | `publish_pages.sh dev` | `publish_pages.sh main` |

The branch `gh-pages` stores the published site: `dev/`, `main/` and the status page. The
nightly run publishes even when a test fails, so that the status page shows the failure.

## Traceability

`traceability.py collect` reads `needs.json` from the documentation build and the JUnit files of
the test stages and of `docs/tests/evidence`.

| Question | Counts as yes when |
|---|---|
| Is a requirement covered by architecture? | An `arch` element satisfies it, or all requirements it is split into are covered |
| Is a requirement covered by a test? | A test case verifies it, or all requirements it is split into are covered |
| Does a requirement pass? | It is covered, and every test of it and of its parts passed |
| Is an architecture element tested? | It has a test case of its own |
| Does a test case pass? | It has a result, and all its runs passed. Skipped is not passed. |

It also lists problems: requirements that refine each other in a circle, results without a test
case, and tests that name no test case. `--strict` makes every gap an error; no pipeline uses it
yet.

## Repository settings

`github/setup.sh` configures the repository: `dev` as the default branch, squash merges, GitHub
Pages, and the deploy key of the release pipeline.

`github/protect.sh` turns the rules on:

| Rule file | Effect |
|---|---|
| `rulesets/dev.json` | Changes only through a pull request, with one approval and a green *PR gate* |
| `rulesets/main.json` | Only the release pipeline can change `main` |
| `rulesets/tags.json` | Only the release pipeline can create or change `v*` tags |

The release pipeline pushes with a deploy key, stored as the secret `RELEASE_DEPLOY_KEY`. It is
the only identity that may bypass the rules. Admins cannot.
