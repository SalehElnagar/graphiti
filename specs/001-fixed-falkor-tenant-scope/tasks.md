# Tasks: Fixed Falkor Tenant Scope

**Input**: Design documents from `specs/001-fixed-falkor-tenant-scope/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Required by the user request and constitution. Write and run focused
failing tests before implementation.

## Phase 1: Setup

- [X] T001 Review current Falkor group routing code in `graphiti_core/graphiti.py`, `graphiti_core/decorators.py`, and `graphiti_core/driver/falkordb/operations/`
- [X] T002 Review MCP FalkorDB config paths in `mcp_server/src/config/schema.py`, `mcp_server/src/services/factories.py`, and `mcp_server/src/graphiti_mcp_server.py`

## Phase 2: Foundational Tests

- [X] T003 [P] Add fixed-graph decorator regression tests in `tests/test_handle_multiple_group_ids.py`
- [X] T004 [P] Add fixed-graph episode and cleanup routing tests in `tests/test_fixed_falkor_tenant_scope.py`
- [X] T005 [P] Add MCP config regression tests in `mcp_server/tests/test_configuration.py`

## Phase 3: User Story 1 - Ingest Tenant Episodes In One Shared Falkor Graph (Priority: P1)

**Goal**: Episode writes can opt in to record-level tenant scoping.

**Independent Test**: Focused fake-driver test proves no clone to `harmony-cloud-shared-brain`.

- [X] T006 [US1] Add Falkor group routing mode to `graphiti_core/driver/driver.py` and `graphiti_core/driver/falkordb_driver.py`
- [X] T007 [US1] Update episode write routing in `graphiti_core/graphiti.py` to respect fixed record mode

## Phase 4: User Story 2 - Search And Retrieve By Tenant Scope (Priority: P2)

**Goal**: Searches and group retrievals stay in the configured Falkor graph when opted in.

**Independent Test**: Decorator and operation tests prove single and multiple groups do not clone.

- [X] T008 [US2] Update `handle_multiple_group_ids` in `graphiti_core/decorators.py`
- [X] T009 [US2] Update Falkor get-by-group operation helpers in `graphiti_core/driver/falkordb/operations/`

## Phase 5: User Story 3 - Cleanup Only The Tenant Scope (Priority: P3)

**Goal**: Group-scoped cleanup remains record-filtered inside the configured graph.

**Independent Test**: Fake-driver cleanup test proves group-filtered clear uses the default driver.

- [X] T010 [US3] Ensure group-scoped clear behavior in `graphiti_core/utils/maintenance/graph_data_operations.py` and Falkor graph operations needs no graph clone in record mode

## Phase 6: MCP Configuration And Documentation

- [X] T011 Add `group_routing` config schema and CLI override in `mcp_server/src/config/schema.py` and `mcp_server/src/graphiti_mcp_server.py`
- [X] T012 Pass the MCP config value to the Falkor driver in `mcp_server/src/services/factories.py` and `mcp_server/src/graphiti_mcp_server.py`
- [X] T013 Document fixed Falkor tenant scoping in `mcp_server/README.md`

## Phase 7: Verification

- [X] T014 Run focused tests from `specs/001-fixed-falkor-tenant-scope/quickstart.md`
- [X] T015 Run formatting or linting for touched Python files
- [X] T016 Record convergence findings and complete any remaining required tasks

## Dependencies & Execution Order

- Phase 1 before all other phases.
- Phase 2 tests before implementation phases.
- US1 before US2 and US3 because write semantics define the mode.
- MCP configuration can proceed after the driver option exists.
- Documentation after behavior and config names settle.

## Implementation Strategy

1. Prove the current clone behavior fails the fixed-graph requirement.
2. Add the smallest driver option and route checks through existing code paths.
3. Preserve default behavior with existing tests.
4. Validate with hermetic tests only.
