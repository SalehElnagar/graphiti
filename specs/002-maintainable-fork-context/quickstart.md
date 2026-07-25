# Quickstart: Fork And Project Context

## Verify Fork State

```bash
uv run python scripts/check_fork_state.py --repository . --json
```

## Run Hermetic Gates

```bash
uv run pytest tests/test_check_fork_state.py
uv run pytest tests/test_fixed_falkor_tenant_scope.py tests/test_handle_multiple_group_ids.py
cd mcp_server
uv run pytest tests/test_configuration.py tests/test_falkordb_config.py tests/test_core_parity.py
```

## Retrieve Project Recall

Call `get_status`, then call `get_episodes`, `search_nodes`, and
`search_memory_facts` with the same explicit project `group_ids` value. An empty
result means no matching remembered context; it does not mean the MCP service is
unhealthy.

## Promote Later

After a candidate is reviewed, machine-setup must record:

1. fork source URL;
2. exact runtime commit;
3. runtime source-tree digest;
4. immutable checkout path;
5. health and scoped smoke commands;
6. previous commit and rollback command.

This repository does not perform that runtime activation.
