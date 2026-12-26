#!/usr/bin/env bash
# Stage 2: static checks of code, scripts, pipelines and provided inputs.
source "$(dirname "$0")/common.sh"

section "Provided inputs are unchanged"
(cd docs/requirements/inputs && sha256sum --check --strict SHA256SUMS)

section "Python: ruff"
ruff check .
ruff format --check .

section "Shell: shellcheck"
find infrastructure -name '*.sh' -exec shellcheck --external-sources --source-path=SCRIPTDIR {} +

section "Pipelines: actionlint"
actionlint
