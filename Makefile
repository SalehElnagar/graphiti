.PHONY: install format lint test all check fork-state fork-canary project-context

# Define variables
PYTHON = python3
UV = uv
PYTEST = $(UV) run pytest
RUFF = $(UV) run ruff
PYRIGHT = $(UV) run pyright

# Default target
all: format lint test

# Install dependencies
install:
	$(UV) sync --extra dev

# Format code
format:
	$(RUFF) check --select I --fix
	$(RUFF) format

# Lint code
lint:
	$(RUFF) check
	$(PYRIGHT) ./graphiti_core 

# Run tests
test:
	DISABLE_FALKORDB=1 DISABLE_KUZU=1 DISABLE_NEPTUNE=1 $(PYTEST) -m "not integration"

# Run format, lint, and test
check: format lint test

# Compare already-fetched upstream and runtime refs. This target never fetches.
fork-state:
	$(UV) run python scripts/check_fork_state.py --repository .

# Secret-free candidate gate; no provider, database, or container is required.
fork-canary:
	DISABLE_NEO4J=1 DISABLE_FALKORDB=1 DISABLE_KUZU=1 DISABLE_NEPTUNE=1 \
		$(PYTEST) tests/test_check_fork_state.py tests/test_graphiti_project_context.py \
		tests/test_fixed_falkor_tenant_scope.py tests/test_handle_multiple_group_ids.py
	cd mcp_server && $(UV) run pytest tests/test_configuration.py \
		tests/test_falkordb_config.py tests/test_core_parity.py

# Usage: make project-context GROUP_ID=my-project QUERY='current status'
project-context:
	@test -n "$(GROUP_ID)" || (echo "GROUP_ID is required" >&2; exit 2)
	@test -n "$(QUERY)" || (echo "QUERY is required" >&2; exit 2)
	cd mcp_server && $(UV) run python ../scripts/graphiti_project_context.py \
		--group-id "$(GROUP_ID)" --query "$(QUERY)"
