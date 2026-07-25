# Implementation Plan: Fixed Falkor Tenant Scope

**Branch**: `001-fixed-falkor-tenant-scope` | **Date**: 2026-07-25 |
**Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/001-fixed-falkor-tenant-scope/spec.md`

## Summary

Add an explicit opt-in mode for FalkorDB where `group_id` remains a record-level
scope inside the configured Falkor graph instead of selecting a graph named after
the group. Preserve existing graph-per-group behavior by default. Wire the mode
through the core Falkor driver and MCP YAML/CLI configuration, then cover episode
write routing, search/retrieval routing, and group-scoped cleanup with hermetic
tests.

## Technical Context

**Language/Version**: Python 3.10+ core library; Python 3.12 supported by MCP
runtime

**Primary Dependencies**: graphiti-core, pydantic-settings for MCP config,
pytest/pytest-asyncio for tests

**Storage**: FalkorDB graph provider semantics only; no live database required
for this implementation

**Testing**: `uv run pytest` focused unit tests with fake drivers; no live LLM,
embedding, container, cloud, or shared graph mutation

**Target Platform**: Python library and MCP server

**Project Type**: library plus MCP service adapter

**Performance Goals**: No additional query fan-out in fixed-graph mode; default
mode retains current routing behavior

**Constraints**: Preserve default behavior; keep mode opt-in; avoid live service
mutation; keep changes localized to Falkor routing and MCP config

**Scale/Scope**: One new scope mode covering episode writes, decorated searches,
Falkor get-by-group operations, and group-scoped clear

## Constitution Check

- Backward-compatible graph semantics: PASS. Defaults remain graph-per-group.
- Explicit storage scope: PASS. Mode is named and documented.
- Regression-first testing: PASS. Tests precede implementation.
- Hermetic validation: PASS. Test doubles only.
- Documented public contracts: PASS. MCP config and README are updated.

## Project Structure

### Documentation (this feature)

```text
specs/001-fixed-falkor-tenant-scope/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── mcp-config.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Source Code (repository root)

```text
graphiti_core/
├── decorators.py
├── graphiti.py
└── driver/
    ├── driver.py
    ├── falkordb_driver.py
    └── falkordb/operations/

mcp_server/src/
├── config/schema.py
├── graphiti_mcp_server.py
└── services/factories.py

tests/
├── test_fixed_falkor_tenant_scope.py
└── test_handle_multiple_group_ids.py

mcp_server/tests/
└── test_configuration.py
```

**Structure Decision**: Reuse existing core driver/decorator and MCP config
boundaries. Do not introduce a new service layer or forked Falkor driver.

## Complexity Tracking

No constitution violations.
