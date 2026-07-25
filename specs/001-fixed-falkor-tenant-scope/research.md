# Research: Fixed Falkor Tenant Scope

## Decision 1: Add A Driver-Level Scope Mode

**Decision**: Add a FalkorDB driver option that controls whether `group_id`
selects a Falkor graph or remains a record-level filter.

**Rationale**: Existing routing decisions happen in core `Graphiti.add_episode`,
the `handle_multiple_group_ids` decorator, and Falkor operation classes. A
driver-level option lets all those paths make the same decision without adding
MCP-only behavior or changing non-Falkor providers.

**Alternatives considered**:

- MCP-only adapter: rejected because direct core use would still diverge.
- New Graphiti constructor flag only: rejected because low-level Falkor
  operation classes also need to know whether to clone.
- Global environment variable only: rejected because it is implicit and hard to
  reason about in tests.

## Decision 2: Preserve Default Graph-Per-Group Behavior

**Decision**: Keep FalkorDB's current default mode as graph-per-group and require
explicit opt-in for fixed-graph tenant scoping.

**Rationale**: Existing users may rely on group IDs selecting physical Falkor
graphs. Compatibility must be safer than local deployment convenience.

**Alternatives considered**:

- Change FalkorDB default to record-level scoping: rejected as a breaking
  behavior change.
- Auto-detect mode from database name: rejected because it is ambiguous and
  would surprise deployments.

## Decision 3: Cover Routing With Hermetic Test Doubles

**Decision**: Use fake drivers and fake Graphiti components to assert clone calls
and selected database names.

**Rationale**: The feature is about routing decisions, not FalkorDB wire behavior.
Hermetic tests can prove no separate graph is selected without containers,
credentials, provider calls, or shared data.

**Alternatives considered**:

- Live FalkorDB integration test: useful later but out of scope because this
  task forbids touching containers or live shared data.
- Mocking every Graphiti maintenance operation: rejected except where needed to
  isolate the group-routing branch; state-based clone assertions are simpler.

## Decision 4: Expose MCP YAML And CLI Configuration

**Decision**: Add `database.providers.falkordb.group_routing` in MCP YAML plus a
CLI override, defaulting to `database`.

**Rationale**: The mode belongs with the Falkor provider's physical database
setting. The name makes the two choices explicit: physical database routing or
record-level scoping.

**Alternatives considered**:

- Put the field under `graphiti`: rejected because it is provider-specific.
- Boolean-only field name: rejected because string mode is clearer in config and
  leaves room for future modes.
