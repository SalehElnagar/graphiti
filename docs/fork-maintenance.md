# Fork Maintenance

## Ownership

- Upstream: `getzep/graphiti`
- Maintained fork: `SalehElnagar/graphiti`
- Fork `main`: comparison branch tracking upstream
- Runtime branch: `saleh/runtime`
- Source manifest: `.graphiti-fork.json`
- Runtime lifecycle, credentials, FalkorDB, LaunchAgent, and source pin:
  machine-setup

This repository owns source patches, regression tests, fork metadata, canary
checks, and the activation contract. It does not edit or deploy machine-setup.

## Check For Updates

The checker uses only existing local Git refs and never fetches:

```bash
git fetch upstream main
git fetch fork saleh/runtime
make fork-state
```

Statuses:

- `aligned`: refs identify the same commit.
- `locally_ahead`: runtime contains only local commits over the upstream ref.
- `update_available`: upstream is ahead and the runtime ref has no local patch.
- `diverged`: upstream advanced while runtime also has local commits; prepare a
  candidate by rebasing or replaying patches in an isolated worktree.

`make fork-canary` is the minimum secret-free candidate gate. A conflict or test
failure stops the update.

## Weekly Candidate Workflow

The local Codex automation runs Wednesday at 10:00 America/Toronto. It may:

1. fetch public upstream and fork refs;
2. create an isolated candidate worktree;
3. replay the bounded runtime patch series on the new upstream base;
4. run `make fork-canary` and the authoritative no-database unit gate;
5. push a candidate branch and open or refresh a draft pull request;
6. report the exact upstream base, candidate commit, checks, and conflicts.

It MUST NOT merge, update runtime pins, restart Graphiti, access provider
credentials, call an LLM or embedder, start containers, or mutate graph data.
GitHub Actions is read-only and only verifies committed source.

## Upstream Contribution

Graphiti's `CONTRIBUTING.md` requires an RFC issue for architecture and feature
changes. The fixed Falkor record-routing patch therefore follows this sequence:

1. open an RFC issue describing default compatibility and opt-in record routing;
2. link a focused pull request to that RFC;
3. keep fork-only maintenance files out of the upstream pull request;
4. remove or reduce the local patch only after an upstream release contains
   equivalent tested behavior.

## Runtime Promotion

Promotion is a separate machine-setup change reviewed by a human. Record:

- fork source URL;
- exact `saleh/runtime` commit;
- runtime source-tree digest;
- immutable checkout or worktree path;
- previous source commit and digest;
- `graphiti-memory doctor`, MCP health, and group-scoped smoke commands;
- rollback command and expected health result.

The runtime MUST NOT execute from an actively edited development checkout.
Weekly candidate success alone is not promotion authority.

## Current Migration Prerequisite

The running service is healthy and remains pinned to the existing local source
state. Moving it to an immutable fork checkout requires a recoverable,
version-controlled machine-setup baseline so the pin and rollback change can be
reviewed. Until that prerequisite is met, do not change the LaunchAgent or
restart the service from a new source path.
