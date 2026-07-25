# Feature Specification: Fixed Falkor Tenant Scope

**Feature Branch**: `001-fixed-falkor-tenant-scope`

**Created**: 2026-07-25

**Status**: Draft

**Input**: User description: "Support an opt-in mode where Graphiti uses one fixed
Falkor graph/database, such as `graphiti_personal`, while treating project or
tenant identifiers as record-level group scopes for episode writes, searches,
and cleanup. Preserve current upstream default behavior."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ingest Tenant Episodes In One Shared Falkor Graph (Priority: P1)

As an operator of a local shared Graphiti runtime, I can opt in to fixed-graph
tenant scoping so that an episode written for a project group remains in the
configured Falkor graph instead of creating or selecting a graph named after the
project group.

**Why this priority**: This is the blocking behavior for safely connecting
projects that share a Graphiti database but need logical data isolation.

**Independent Test**: Use a fake Falkor driver that records clone attempts and
prove an episode write with group `harmony-cloud-shared-brain` keeps the driver
on `graphiti_personal` while storing that group on records.

**Acceptance Scenarios**:

1. **Given** fixed-graph tenant scoping is enabled for a Falkor driver whose
   database is `graphiti_personal`, **When** an episode is added with group
   `harmony-cloud-shared-brain`, **Then** no Falkor graph named
   `harmony-cloud-shared-brain` is selected and records keep that group value.
2. **Given** fixed-graph tenant scoping is disabled, **When** an episode is added
   with a group different from the current Falkor database, **Then** existing
   graph-per-group behavior is preserved.

---

### User Story 2 - Search And Retrieve By Tenant Scope (Priority: P2)

As a shared Graphiti runtime user, I can search nodes, facts, episodes, and
communities for one or more tenant groups in the fixed Falkor graph, so results
are logically scoped without selecting separate physical Falkor graphs.

**Why this priority**: Writes are not useful unless retrieval honors the same
scope semantics.

**Independent Test**: Use decorated search/retrieval paths with a fake Falkor
driver and prove group filters are passed through without cloning when fixed
tenant scope is enabled.

**Acceptance Scenarios**:

1. **Given** fixed-graph tenant scoping is enabled, **When** a search is executed
   for group `harmony-cloud-shared-brain`, **Then** the query uses the configured
   graph and applies the group filter as a record-level filter.
2. **Given** fixed-graph tenant scoping is enabled, **When** a search is executed
   for two tenant groups, **Then** both groups are filtered in the same graph
   rather than executing one query per Falkor graph.

---

### User Story 3 - Cleanup Only The Tenant Scope (Priority: P3)

As an operator, I can clear data for a project group in fixed-graph mode without
clearing the entire shared Falkor graph or selecting a graph named after the
project group.

**Why this priority**: Shared runtime adoption requires bounded cleanup and test
isolation.

**Independent Test**: Use the cleanup path with a fake Falkor driver and prove a
group-scoped clear issues group-filtered cleanup against the configured graph
without clone calls.

**Acceptance Scenarios**:

1. **Given** fixed-graph tenant scoping is enabled, **When** clear is requested
   for `harmony-cloud-shared-brain`, **Then** only records with that group are
   targeted in the configured graph.
2. **Given** no group scope is supplied for clear, **When** destructive cleanup is
   requested, **Then** existing explicit all-graph cleanup behavior is unchanged.

### Edge Cases

- The requested tenant group is equal to the configured Falkor graph name.
- Multiple tenant groups are supplied to a decorated search or retrieval method.
- A non-FalkorDB driver is used.
- Existing code relies on Falkor graph-per-group semantics.
- MCP configuration omits the new opt-in field.
- Cleanup receives an empty or invalid group list.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Graphiti MUST preserve existing default FalkorDB group-to-graph
  behavior unless fixed-graph tenant scoping is explicitly enabled.
- **FR-002**: Graphiti MUST provide an explicit opt-in setting for FalkorDB fixed
  tenant scoping at the core driver or Graphiti construction boundary.
- **FR-003**: In fixed-graph tenant scope mode, episode writes MUST NOT clone or
  reassign the Falkor driver to a database named after the episode group.
- **FR-004**: In fixed-graph tenant scope mode, search and retrieval methods MUST
  apply group filters within the configured Falkor graph instead of cloning per
  group.
- **FR-005**: In fixed-graph tenant scope mode, group-scoped cleanup MUST target
  only records matching the provided group identifiers inside the configured
  Falkor graph.
- **FR-006**: Non-FalkorDB providers MUST keep their current behavior.
- **FR-007**: The MCP server configuration MUST expose the opt-in field without
  enabling it by default.
- **FR-008**: Tests MUST prove default compatibility and opt-in fixed-graph
  behavior without live FalkorDB, LLM, embedding, cloud, or shared graph data.
- **FR-009**: Documentation MUST describe the opt-in configuration, default
  behavior, and later activation steps for a shared local runtime.

### Key Entities

- **Physical Falkor Graph**: The selected Falkor database/graph, for example
  `graphiti_personal`.
- **Tenant Group**: A record-level `group_id` used to filter episodes, entities,
  edges, communities, and cleanup inside the physical graph.
- **Scope Mode**: The routing policy that decides whether FalkorDB treats group
  IDs as physical graph names or as record-level filters.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A focused regression test proves `harmony-cloud-shared-brain` does
  not appear in any driver clone call when fixed-graph mode is enabled.
- **SC-002**: Existing default FalkorDB routing tests continue to pass unchanged
  or with updated names that preserve the same assertions.
- **SC-003**: Focused tests cover episode write routing, single-group search,
  multi-group search, and group-scoped cleanup.
- **SC-004**: The MCP config schema accepts an explicit false/default value and
  an explicit true value for the new mode.
- **SC-005**: Documentation includes the exact configuration field and states
  that activation on any shared runtime is a separate operational step.

## Assumptions

- This change targets FalkorDB because the group-to-graph coupling is FalkorDB
  specific.
- The smallest maintainable design is a driver-level opt-in flag consumed by
  existing core/decorator and Falkor operation routing logic.
- Hermetic tests with fake drivers are sufficient for this task; live FalkorDB
  integration is a later separately authorized validation step.
- This repository change does not update machine-setup, Harmony, running
  containers, or live shared graph data.
