# Feature Specification: Maintainable Fork And Project Context

**Feature Branch**: `002-maintainable-fork-context`

**Created**: 2026-07-25

**Status**: Ready

**Input**: Maintain Graphiti as an updateable fork while ensuring every
integrated project can retrieve group-scoped context and recall status.

## User Scenarios & Testing

### User Story 1 - Retrieve One Project's Memory Context (Priority: P1)

As a project agent, I can use the Graphiti MCP tools with my stable project
group identifier to retrieve recent episodes, relevant entities, relevant
facts, and service health without seeing another project's records.

**Independent Test**: Verify the documented MCP call contract requires an
explicit group identifier on every project-scoped retrieval and maps to
`get_status`, `get_episodes`, `search_nodes`, and `search_memory_facts`.

**Acceptance Scenarios**:

1. **Given** a project has written episodes using a stable group identifier,
   **When** it requests context with that same identifier, **Then** every
   retrieval is filtered to that identifier.
2. **Given** a project has no matching records, **When** it requests context,
   **Then** the service reports healthy or unhealthy independently from an
   empty recall result.
3. **Given** a caller wants canonical build or deployment status, **When** it
   uses Graphiti, **Then** documentation states that Graphiti only provides
   remembered context and is not the authoritative project-status system.

---

### User Story 2 - Maintain A Reviewable Fork (Priority: P2)

As the Graphiti maintainer, I can identify the exact upstream base, local patch
series, and update channel so that upstream changes can be evaluated without
losing the fixed Falkor record-routing behavior.

**Independent Test**: Run a hermetic maintenance checker against temporary Git
repositories and verify it reports aligned, update-available, and diverged
states without network, provider, database, or credential access.

**Acceptance Scenarios**:

1. **Given** the fork runtime branch contains a bounded local patch series,
   **When** upstream advances, **Then** the checker reports an update candidate
   without modifying either branch.
2. **Given** the local patch series conflicts with upstream, **When** a weekly
   update runs, **Then** it fails closed and records the conflict for review.
3. **Given** a candidate passes hermetic tests, **When** automation completes,
   **Then** it may create a branch and draft pull request but cannot merge,
   deploy, restart Graphiti, or touch shared data.

---

### User Story 3 - Promote A Verified Runtime Pin (Priority: P3)

As the local runtime operator, I can promote an exact reviewed fork commit into
an immutable runtime checkout through machine-setup, with rollback information
and health verification.

**Independent Test**: Validate the source-owned activation runbook and manifest
without changing machine-setup, LaunchAgents, containers, credentials, or live
graph data.

**Acceptance Scenarios**:

1. **Given** a reviewed fork candidate, **When** promotion is planned, **Then**
   the runbook identifies the exact commit, source URL, runtime tree digest,
   verification commands, and rollback commit.
2. **Given** no explicit promotion has occurred, **When** weekly automation
   succeeds, **Then** the running Graphiti service remains unchanged.

### Edge Cases

- Upstream adds equivalent record-routing behavior.
- The fork is ahead of and behind upstream at the same time.
- A group identifier is omitted or changes between writes and reads.
- Service health is good while a project group has no memory.
- The local runtime checkout is dirty or does not match its recorded pin.
- GitHub, provider, or database services are unavailable during a weekly check.

## Requirements

### Functional Requirements

- **FR-001**: The project MUST record the upstream repository, fork repository,
  upstream branch, runtime branch, and local patch purpose in version control.
- **FR-002**: A hermetic checker MUST classify aligned, update-available,
  locally-ahead, and diverged Git states without network access.
- **FR-003**: Weekly maintenance MUST prepare at most a candidate branch and
  draft pull request; it MUST NOT merge, deploy, restart services, access
  credentials, call providers, or mutate graph data.
- **FR-004**: The fixed Falkor record-routing regression suite MUST remain a
  mandatory promotion gate.
- **FR-005**: Project integration documentation MUST require one explicit,
  stable `group_id` for all writes, searches, episode retrieval, and cleanup.
- **FR-006**: The documented project context workflow MUST cover service health,
  recent episodes, semantic entity search, and semantic fact search.
- **FR-007**: Graphiti project status MUST be described as memory availability
  and recalled context, not authoritative source-control, CI, deployment, or
  issue-tracker status.
- **FR-008**: The runtime promotion contract MUST use an immutable fork commit
  and record source URL, commit, runtime tree digest, verification, and rollback.
- **FR-009**: Upstream contribution of architecture-affecting changes MUST begin
  with the project's required RFC issue and continue through a focused pull
  request.
- **FR-010**: Tests and CI MUST be secret-free and MUST NOT require a live LLM,
  embedder, FalkorDB, MCP service, container, or shared graph.
- **FR-011**: The project MUST provide a read-only command that retrieves MCP
  health, recent episodes, relevant nodes, and relevant facts for one explicit
  project group and emits a machine-readable result.

### Key Entities

- **Upstream Base**: Exact upstream commit used to derive the runtime branch.
- **Runtime Branch**: Fork branch containing the reviewed local patch series.
- **Update Candidate**: Temporary branch that rebases or reapplies the patch
  series onto a newer upstream base and passes hermetic checks.
- **Project Group**: Stable record-level `group_id` owned by one consuming
  project.
- **Recall Status**: Service health plus whether scoped memory results exist;
  never canonical project state.

## Success Criteria

- **SC-001**: Unit tests exercise all four Git relationship classifications.
- **SC-002**: The weekly workflow has read-only repository permissions by
  default and contains no deploy, restart, provider, or graph mutation step.
- **SC-003**: A project can follow one documented sequence to retrieve health,
  recent episodes, nodes, and facts for its explicit group identifier.
- **SC-004**: The source-owned activation runbook identifies all required pin
  and rollback fields without editing machine-setup.
- **SC-005**: Existing fixed-routing and MCP configuration tests remain green.
- **SC-006**: A fake MCP session test proves the project context command sends
  the same explicit group identifier to every scoped retrieval.

## Assumptions

- `SalehElnagar/graphiti` is the maintained public fork.
- Fork `main` tracks upstream `getzep/graphiti` and
  `saleh/runtime` carries local production patches.
- A local Codex automation performs the branch and draft pull request step;
  GitHub Actions performs only read-only, secret-free verification.
- Weekly checks run Wednesday at 10:00 America/Toronto.
- Runtime activation remains owned by machine-setup and is not performed by
  this source-only feature.
