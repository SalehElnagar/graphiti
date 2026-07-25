# Quickstart: Validate Fixed Falkor Tenant Scope

## Preconditions

- Work in the local Graphiti checkout.
- Do not start or stop live containers.
- Do not write to any live Graphiti or Harmony graph.
- Use only unit tests and fake drivers for this feature validation.

## Focused Validation

Run the regression tests for the new routing mode:

```bash
GRAPHITI_TELEMETRY_ENABLED=false uv run pytest \
  tests/test_fixed_falkor_tenant_scope.py \
  tests/test_handle_multiple_group_ids.py

cd mcp_server
GRAPHITI_TELEMETRY_ENABLED=false uv run pytest \
  tests/test_falkordb_config.py \
  tests/test_configuration.py
```

Expected outcome:

- Default Falkor routing tests still prove graph-per-group clone behavior.
- Fixed record mode tests prove `harmony-cloud-shared-brain` is not used as a
  physical Falkor graph name.
- MCP config tests prove the default is `database` and explicit YAML/CLI values
  can select `record`.

## No-DB Unit Gate

Run the repository's no-live-database unit gate when time permits:

```bash
DISABLE_NEO4J=1 DISABLE_FALKORDB=1 DISABLE_KUZU=1 DISABLE_NEPTUNE=1 \
GRAPHITI_TELEMETRY_ENABLED=false \
uv run pytest tests/ -m "not integration" \
  --ignore=tests/test_graphiti_int.py \
  --ignore=tests/test_graphiti_mock.py \
  --ignore=tests/test_node_int.py \
  --ignore=tests/test_edge_int.py \
  --ignore=tests/test_entity_exclusion_int.py \
  --ignore=tests/driver/ \
  --ignore=tests/llm_client/test_anthropic_client_int.py \
  --ignore=tests/utils/maintenance/test_temporal_operations_int.py \
  --ignore=tests/cross_encoder/test_bge_reranker_client_int.py \
  --ignore=tests/evals/
```

## Later Shared Runtime Activation

Activation is not part of this change. A later operator must update the shared
runtime configuration to set:

```yaml
database:
  providers:
    falkordb:
      database: graphiti_personal
      group_routing: record
```

Then restart the runtime and perform an explicitly authorized isolated write,
search, and cleanup smoke for a non-secret test group before connecting Harmony.

The managed shared runtime is owned by machine-setup, not this checkout. Its
local documentation identifies the active source as
`~/.local/share/machine-setup/graphiti/source`, pinned to Graphiti `v0.29.2` at
`ff7e29ccd127d8d9721b5cbb2163a6407ef915fe`, with runtime config rendered from
machine-setup's `configs/graphiti/config.yaml.template`. After this local
Graphiti change is reviewed, activation should be a separate machine-setup
maintenance change that updates the pin or carries the patch intentionally,
runs the hermetic AI helper tests, runs `make ai-setup`, and finishes with
`make graphiti-doctor`/`make ai-doctor`. Do not edit the live rendered config,
running container, or persistent FalkorDB volume by hand.
