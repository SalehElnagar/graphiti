# Data Model: Fixed Falkor Tenant Scope

## Falkor Group Routing Mode

- `database`: Existing behavior. A supplied `group_id` can select a Falkor
  graph/database with the same name.
- `record`: New opt-in behavior. A supplied `group_id` is stored and filtered as
  a record property inside the configured Falkor graph/database.

Validation:

- Defaults to `database`.
- Accepted values are `database` and `record`.
- Applies only to the FalkorDB provider.

## Physical Falkor Graph

- Name comes from the existing Falkor driver `database` setting.
- In record mode, all writes, searches, retrieval, and cleanup remain in this
  graph unless the caller explicitly clones the driver outside Graphiti.

## Tenant Group

- Value is the existing `group_id`.
- It is validated by existing group ID validation rules.
- In record mode, it remains a property on episodes, nodes, and edges and is
  used by search/retrieval/cleanup filters.

## Compatibility State

- Default state: `group_routing = database`.
- Opt-in state: `group_routing = record`.
- No migration is performed by the code change. Existing deployments decide
  separately whether to keep physical graph-per-group data or use a fixed graph
  for future writes.
