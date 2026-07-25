# Convergence: Fixed Falkor Tenant Scope

## Result

Implemented the opt-in FalkorDB `group_routing: record` mode while preserving
the default `group_routing: database` behavior.

## Verification

- Focused core regression tests: `9 passed`.
- Focused MCP configuration tests: `8 passed`.
- Repository no-live-database unit gate: `353 passed, 11 skipped`.
- `make lint`: Ruff and Pyright passed for `graphiti_core`.

## Guard Findings

- Clean code guard: no blocking issue. The new routing predicate has current
  callers in write, search, and operation paths and avoids a speculative MCP-only
  adapter.
- Test guard: no blocking issue. Tests assert observable routing behavior
  through clone calls and query parameters using hermetic fake drivers; no live
  database or provider calls are required.
- Docs guard: no blocking issue. Documented config keys and CLI flags match the
  MCP schema and argument parser.

## Remaining Work

Activation of `graphiti_personal` fixed-graph routing is intentionally outside
this Graphiti checkout. A later machine-setup maintenance task must update the
managed Graphiti runtime pin or carry this patch intentionally, render
`group_routing: record` for the shared Falkor graph, restart through managed
lifecycle commands, and run an explicitly authorized isolated MCP smoke test
before Harmony writes are enabled.
