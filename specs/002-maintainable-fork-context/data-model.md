# Data Model: Maintainable Fork And Project Context

## Fork Manifest

| Field | Type | Meaning |
|---|---|---|
| `schema_version` | string | Manifest contract version |
| `upstream_repository` | URL | Canonical open-source repository |
| `fork_repository` | URL | Maintained fork |
| `upstream_branch` | string | Branch compared for updates |
| `runtime_branch` | string | Branch carrying local patches |
| `patches` | array | Stable IDs and purposes of fork-only changes |
| `promotion.required_checks` | array | Hermetic gates before review |

## Fork State

| State | Condition |
|---|---|
| `aligned` | Runtime and upstream refs resolve to the same commit |
| `locally_ahead` | Upstream is an ancestor of runtime |
| `update_available` | Runtime is an ancestor of upstream |
| `diverged` | Neither ref is an ancestor of the other |

## Project Memory Scope

| Field | Type | Rule |
|---|---|---|
| `group_id` | string | Explicit, stable, non-secret project identifier |
| `service_status` | enum | MCP/database health from `get_status` |
| `episodes` | list | Recent records filtered by `group_id` |
| `nodes` | list | Semantic entity results filtered by `group_id` |
| `facts` | list | Semantic fact results filtered by `group_id` |
| `authority` | constant | `derived_recall`; never canonical project state |
