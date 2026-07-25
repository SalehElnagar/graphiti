# Research: Maintainable Fork And Project Context

## Decision 1: Stable Plus Canary

Keep fork `main` comparable to upstream and carry local production patches on
`saleh/runtime`. A weekly canary evaluates a new upstream base. This avoids
silently drifting a long-lived default branch while preserving a stable,
reviewable runtime commit.

## Decision 2: Reuse Existing MCP Tools

Do not add a project-specific aggregate MCP endpoint. `get_status`,
`get_episodes`, `search_nodes`, and `search_memory_facts` already expose the
needed health and context surfaces, and each retrieval accepts group filters.
The missing piece is a strict integration contract requiring the same explicit
group identifier on every project call.

## Decision 3: Local Candidate Automation, Read-Only CI

GitHub Actions validates source and tests with read-only permissions. A local
Codex automation may use the maintainer's existing GitHub authorization to
prepare a branch and draft pull request. Neither path promotes or deploys.

## Decision 4: Source And Runtime Ownership Stay Separate

This repository owns fork provenance, patch tests, and activation requirements.
Machine-setup owns the actual source pin, LaunchAgent, credentials, FalkorDB,
and health doctor. The source repository must not mutate those assets.

## Rejected Alternatives

- **Direct graphiti-core use by consumers**: couples projects to database
  routing and bypasses MCP guardrails.
- **One physical Falkor graph per project**: conflicts with the shared
  `graphiti_personal` convention.
- **Automatic weekly merge/deploy**: creates unacceptable runtime and shared
  data risk.
- **Graphiti as canonical project status**: graph memory is derived recall, not
  a source of truth for Git, CI, deployments, or issue state.
