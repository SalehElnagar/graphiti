# Project Memory MCP Contract

Every consuming project owns one explicit, stable `group_id`.

| Purpose | MCP tool | Required scope |
|---|---|---|
| Service/database health | `get_status` | Global health only |
| Recent project context | `get_episodes` | `group_ids=<project-group>` |
| Relevant entities | `search_nodes` | `group_ids=<project-group>` |
| Relevant facts | `search_memory_facts` | `group_ids=<project-group>` |
| Episode ingestion | `add_memory` | `group_id=<project-group>` |
| Project cleanup | `clear_graph` | `group_ids=<project-group>` |

Graphiti responses are derived memory. They do not replace the project's Git
repository, CI system, deployment platform, or issue tracker as authoritative
status sources.
