# Project Memory Contract

Graphiti is shared memory for local projects. Each project MUST use one stable,
explicit, non-secret `group_id` on every write and retrieval. With FalkorDB
`group_routing: record`, all groups remain in the configured physical graph
while `group_id` provides record-level isolation.

## Required Calls

| Purpose | MCP tool | Scope |
|---|---|---|
| Ingest memory | `add_memory` | `group_id=<project-group>` |
| Service/database health | `get_status` | Global health |
| Recent context | `get_episodes` | `group_ids=<project-group>` |
| Relevant entities | `search_nodes` | `group_ids=<project-group>` |
| Relevant facts | `search_memory_facts` | `group_ids=<project-group>` |
| Cleanup | `clear_graph` | `group_ids=<project-group>` |

Never omit the group on project operations and never derive it from user input
at runtime. Define it once in the consuming project's checked-in instructions or
non-secret configuration. Consumers should use MCP instead of constructing a
FalkorDB or `graphiti-core` driver directly.

## One-Command Recall

The read-only context command checks MCP/database health and retrieves recent
episodes, entities, and facts using the same explicit group on every scoped
call:

```bash
make project-context \
  GROUP_ID=harmony-cloud-shared-brain \
  QUERY='current architecture, decisions, blockers, and status'
```

It emits JSON with `authority: "derived_recall"`. An empty episodes, nodes, or
facts list means no matching memory was found. It does not mean the service is
unhealthy.

## Status Semantics

Graphiti can report:

- whether the MCP service can reach its graph database;
- remembered episodes for the project group;
- entities and facts relevant to a status query.

Graphiti is not authoritative for source-control state, CI results, deployments,
work items, or production health. Retrieve those from their owning systems and
optionally write a non-secret summary episode back to the project group.

## Project Onboarding

1. Choose a stable kebab-case group identifier.
2. Record the identifier in project-local AI instructions.
3. Use Graphiti MCP for all writes and reads.
4. Run the context command with that identifier.
5. Verify a different test identifier cannot retrieve the project's records.
6. Scope cleanup to the exact test identifier; never clear the shared graph.
