# Implementation Plan: Maintainable Fork And Project Context

## Summary

Add a standard-library Git relationship checker, a versioned fork manifest,
secret-free CI verification, and source-owned operating documentation. Reuse
the existing MCP tools for project context rather than adding a redundant
aggregation API: explicit `group_ids` on `get_episodes`, `search_nodes`, and
`search_memory_facts`, combined with `get_status`, already form the required
contract.

## Technical Context

- **Language**: Python 3.10+
- **Dependencies**: Python standard library and Git CLI
- **Tests**: pytest with temporary local Git repositories
- **CI**: GitHub Actions with read-only permissions
- **Runtime**: Existing Graphiti MCP and fixed Falkor record routing
- **Constraints**: No live provider, database, container, credential, or runtime
  mutation during implementation or CI

## Constitution Check

- Default Graphiti semantics remain unchanged.
- Every project operation is explicitly group-scoped.
- Maintenance behavior begins with regression tests.
- All checks are hermetic.
- Fork, MCP, and activation contracts are documented.
- Runtime checkout remains immutable and promotion stays separate.
- Automation is candidate-only and cannot deploy.

## Architecture

1. `.graphiti-fork.json` is the versioned source of fork/upstream/channel
   metadata.
2. `scripts/check_fork_state.py` reads a manifest and local Git refs, computes
   merge-base relationships, and emits human-readable or JSON status.
3. `tests/test_check_fork_state.py` creates isolated temporary repositories and
   proves each status plus invalid-manifest behavior.
4. `.github/workflows/fork-canary.yml` runs only hermetic tests with read-only
   permissions.
5. `docs/fork-maintenance.md` owns update, upstream RFC, promotion, rollback,
   and weekly automation boundaries.
6. `docs/project-memory-contract.md` owns the stable group identifier and
   project context/recall-status workflow.
7. `scripts/graphiti_project_context.py` provides one read-only command over the
   existing MCP tools; tests inject a fake session and require identical scope.

## Project Structure

```text
.graphiti-fork.json
.github/workflows/fork-canary.yml
scripts/check_fork_state.py
scripts/graphiti_project_context.py
tests/test_check_fork_state.py
tests/test_graphiti_project_context.py
docs/fork-maintenance.md
docs/project-memory-contract.md
specs/002-maintainable-fork-context/
```

## Phases

1. Write manifest/checker and project-context contract tests and observe failure.
2. Implement the checker, context command, and versioned manifest.
3. Add CI and operating documentation.
4. Create the fork and publish bounded branches.
5. Create the local weekly automation.
6. Run focused and authoritative hermetic verification.
7. Verify the current MCP runtime remains healthy without changing its pin.

## Compatibility And Risk

- The checker is additive and does not alter Graphiti runtime behavior.
- The project memory contract uses existing MCP APIs.
- Publishing a fork changes remote state but not the running service.
- Runtime migration cannot be completed safely until machine-setup has a
  recoverable Git baseline; this feature records the exact later activation
  contract and leaves the healthy current pin unchanged.
