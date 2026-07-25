# Tasks: Maintainable Fork And Project Context

## Phase 1: Specification And Governance

- [X] T001 Amend the constitution for upstream derivation and controlled promotion
- [X] T002 Create feature specification, research, data model, contracts, quickstart, and checklist
- [X] T003 Run cross-artifact analysis and resolve critical gaps

## Phase 2: Regression Tests

- [X] T004 Add failing hermetic Git relationship tests in `tests/test_check_fork_state.py`
- [X] T005 Add invalid manifest and missing-ref tests in `tests/test_check_fork_state.py`
- [X] T006 Add failing fake-session scope tests in `tests/test_graphiti_project_context.py`

## Phase 3: Fork State Checker

- [X] T007 Add versioned fork metadata in `.graphiti-fork.json`
- [X] T008 Implement `scripts/check_fork_state.py`
- [X] T009 Implement read-only project context command in `scripts/graphiti_project_context.py`
- [X] T010 Add Makefile targets for fork state, project context, and canary checks

## Phase 4: Context And Maintenance Contracts

- [X] T011 Document project-scoped MCP use in `docs/project-memory-contract.md`
- [X] T012 Document fork update, upstream RFC, promotion, and rollback in `docs/fork-maintenance.md`
- [X] T013 Add secret-free read-only canary workflow in `.github/workflows/fork-canary.yml`

## Phase 5: Fork And Automation

- [ ] T014 Create `SalehElnagar/graphiti` and publish upstream-compatible and runtime branches
- [ ] T015 Open the required upstream RFC and focused draft pull request
- [ ] T016 Create the Wednesday 10:00 America/Toronto local Codex automation

## Phase 6: Verification

- [ ] T017 Run checker and focused hermetic regression tests
- [ ] T018 Run authoritative no-database core and MCP unit gates
- [ ] T019 Run clean-code, test, documentation, and secret-scan reviews
- [ ] T020 Verify the existing Graphiti MCP health and scoped retrieval capability without changing its runtime pin
- [ ] T021 Run convergence and record any remaining activation prerequisite

## Dependencies

- T003 precedes implementation.
- T004 through T006 precede T007 through T010.
- T007 through T013 precede fork publication and automation.
- Runtime activation is intentionally outside this source-only task.
