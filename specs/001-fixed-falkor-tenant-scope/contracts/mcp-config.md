# Contract: MCP FalkorDB Group Routing Configuration

## YAML Field

```yaml
database:
  provider: falkordb
  providers:
    falkordb:
      uri: redis://localhost:6379
      database: graphiti_personal
      group_routing: record
```

## Values

- `database`: Default. Preserve existing behavior where Graphiti may route a
  FalkorDB group to a physical Falkor graph/database named after that group.
- `record`: Opt-in. Keep all Graphiti operations in the configured Falkor graph
  and treat `group_id` as a record-level property/filter.

## CLI Override

```text
--falkordb-group-routing database
--falkordb-group-routing record
```

## Compatibility

- Omitting the field is equivalent to `database`.
- The field is ignored by non-FalkorDB providers.
- Existing `database.providers.falkordb.database` remains the physical Falkor
  graph name.
- Activating `record` on a running shared service is an operational deployment
  step outside this repository change.
