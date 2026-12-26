# The same scripts the pipelines run. "make" alone lists the targets.
.PHONY: help setup check docs status
CI := infrastructure/ci

help:  ## List the targets
	@grep -hE '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/' | expand -t 10

setup: ## Create .venv with all tools (needs python3-venv and graphviz)
	python3 -m venv .venv
	.venv/bin/pip install --quiet -r infrastructure/requirements.txt
	@command -v dot >/dev/null || echo "Install Graphviz too: sudo apt install graphviz"

check: ## Run all stages of the pull request pipeline
	$(CI)/build.sh
	$(CI)/static.sh
	$(CI)/run_tests.sh unit
	$(CI)/run_tests.sh integration
	$(CI)/run_tests.sh qa

docs:  ## Build the documentation into build/docs/html
	$(CI)/docs.sh

status: docs ## Build the documentation and print the traceability summary
	$(CI)/traceability.sh local
