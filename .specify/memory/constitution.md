<!--
Sync Impact Report
Version change: 1.0.0 -> 1.1.0
Modified principles: none
Added principles: Maintainable Upstream Derivation; Controlled Upgrade Promotion
Added constraints: immutable runtime source, automated update boundaries
Added workflow steps: upstream comparison, fork canary, explicit promotion
Templates requiring updates: none; existing Spec Kit templates are generic and compatible
Follow-up TODOs: none
-->

# Graphiti Constitution

## Core Principles

### I. Backward-Compatible Graph Semantics
Graphiti MUST preserve existing default behavior unless a change is explicitly
opted in through configuration or constructor arguments. Storage-routing changes
MUST be isolated to the affected provider and MUST NOT alter Neo4j, Neptune,
Kuzu, or default FalkorDB behavior by accident.

### II. Explicit Storage Scope
Any feature that changes how graph databases, tenants, groups, namespaces, or
cleanup scope are interpreted MUST name that semantic boundary in code,
configuration, tests, and documentation. Implicit coupling between tenant IDs
and physical graph/database names is allowed only where it is the documented
default behavior.

### III. Regression-First Testing
Behavior changes MUST start with executable regression tests that fail against
the previous implementation. Tests MUST prove both compatibility behavior and
the new opt-in behavior before production code is considered complete.

### IV. Hermetic Validation
Feature work MUST NOT require live LLM calls, live embeddings, live cloud
credentials, live containers, or mutation of shared graph data. Tests may use
in-process fakes, mocks, or isolated local resources; live integration checks are
separate and require explicit authorization.

### V. Documented Public Contracts
Public constructors, YAML configuration fields, CLI flags, MCP server behavior,
and migration implications MUST be documented when changed. Documentation MUST
state compatibility risks, default behavior, and activation steps for existing
deployments.

### VI. Maintainable Upstream Derivation
The maintained fork MUST record its upstream repository and exact upstream base.
Fork-only changes MUST remain reviewable as a bounded commit series on a named
runtime branch; the fork's default branch MUST remain suitable for comparing
with upstream. Runtime promotion MUST use an immutable checkout or worktree at
an explicitly pinned commit and MUST NOT point a promoted service at an actively
edited development checkout.

### VII. Controlled Upgrade Promotion
Automated upstream maintenance MUST be read-only with respect to credentials,
providers, live databases, and deployments. Automation MAY prepare a candidate
branch and draft pull request after hermetic checks pass, but MUST NOT merge,
change runtime pins, restart services, or mutate shared graph data. Stable
promotion requires explicit human review and a separately recorded runtime
activation step.

## Runtime Safety Constraints

- Destructive operations MUST remain explicitly scoped and test-covered.
- Shared-graph modes MUST treat tenant/group identifiers as record-level
  properties unless the caller explicitly chooses physical graph-per-group mode.
- Configuration defaults MUST prefer existing upstream behavior over local
  deployment convenience.
- Provider credentials, API keys, production data, and shared local graph data
  MUST NOT be captured in specifications, tests, fixtures, or documentation.
- Project context retrieval MUST require an explicit group identifier and MUST
  describe Graphiti status as recall status, not authoritative project state.
- Weekly update checks MUST use secret-free, hermetic tests before preparing a
  candidate and MUST fail closed when local patches no longer apply cleanly.

## Development Workflow

1. Read project-local `AGENTS.md` before implementation.
2. Create or update Spec Kit artifacts for architecture-affecting behavior.
3. Write focused failing regression tests before changing code.
4. Implement the smallest maintainable change consistent with existing patterns.
5. Run focused tests, formatting or linting where practical, and the relevant
   no-live-service test gate.
6. Document public configuration and operational implications.
7. Compare the maintained runtime branch with its recorded upstream base.
8. Promote tested update candidates through review; never deploy from the
   update-check job.

## Governance

This constitution governs feature work in this checkout. Amendments require a
documented reason, a semantic version bump, and a Sync Impact Report explaining
affected templates or workflow rules. Pull requests and local reviews MUST
check compliance for storage behavior, public contracts, testing, and live-data
safety.

**Version**: 1.1.0 | **Ratified**: 2026-07-25 | **Last Amended**: 2026-07-25
