#!/usr/bin/env python3
"""Retrieve read-only Graphiti context for one explicit project group."""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from typing import Any, Protocol


class ProjectContextError(RuntimeError):
    """Raised when scoped project context cannot be retrieved safely."""


class ToolSession(Protocol):
    async def call_tool(self, name: str, arguments: dict[str, object]) -> Any: ...


def parse_tool_result(tool_name: str, result: Any) -> dict[str, Any]:
    if not getattr(result, 'content', None):
        raise ProjectContextError(f'{tool_name} returned no content')

    text = getattr(result.content[0], 'text', None)
    if not isinstance(text, str):
        raise ProjectContextError(f'{tool_name} returned non-text content')

    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ProjectContextError(f'{tool_name} returned invalid JSON') from exc

    if getattr(result, 'isError', False) or 'error' in payload:
        detail = payload.get('error', 'unknown MCP error')
        raise ProjectContextError(f'{tool_name} failed: {detail}')
    return payload


async def collect_project_context(
    session: ToolSession,
    *,
    group_id: str,
    query: str,
    max_episodes: int = 10,
    max_nodes: int = 10,
    max_facts: int = 10,
) -> dict[str, Any]:
    group_id = group_id.strip()
    if not group_id:
        raise ProjectContextError('group_id must be a non-empty explicit project identifier')
    if not query.strip():
        raise ProjectContextError('query must be non-empty')
    if min(max_episodes, max_nodes, max_facts) <= 0:
        raise ProjectContextError('result limits must be positive integers')

    status = parse_tool_result('get_status', await session.call_tool('get_status', {}))
    episodes = parse_tool_result(
        'get_episodes',
        await session.call_tool(
            'get_episodes',
            {'group_ids': group_id, 'max_episodes': max_episodes},
        ),
    )
    nodes = parse_tool_result(
        'search_nodes',
        await session.call_tool(
            'search_nodes',
            {'query': query, 'group_ids': group_id, 'max_nodes': max_nodes},
        ),
    )
    facts = parse_tool_result(
        'search_memory_facts',
        await session.call_tool(
            'search_memory_facts',
            {'query': query, 'group_ids': group_id, 'max_facts': max_facts},
        ),
    )

    return {
        'authority': 'derived_recall',
        'group_id': group_id,
        'query': query,
        'service': status,
        'episodes': episodes.get('episodes', []),
        'nodes': nodes.get('nodes', []),
        'facts': facts.get('facts', []),
    }


async def collect_from_http(args: argparse.Namespace) -> dict[str, Any]:
    try:
        from mcp.client.session import ClientSession
        from mcp.client.streamable_http import streamable_http_client
    except ImportError as exc:
        raise ProjectContextError(
            'MCP client dependency is unavailable; run this command from mcp_server with uv'
        ) from exc

    async with (
        streamable_http_client(args.url) as (read_stream, write_stream, _),
        ClientSession(read_stream, write_stream) as session,
    ):
        await session.initialize()
        return await collect_project_context(
            session,
            group_id=args.group_id,
            query=args.query,
            max_episodes=args.max_episodes,
            max_nodes=args.max_nodes,
            max_facts=args.max_facts,
        )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', default='http://127.0.0.1:18000/mcp')
    parser.add_argument('--group-id', required=True)
    parser.add_argument('--query', required=True)
    parser.add_argument('--max-episodes', type=int, default=10)
    parser.add_argument('--max-nodes', type=int, default=10)
    parser.add_argument('--max-facts', type=int, default=10)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        result = asyncio.run(collect_from_http(args))
    except ProjectContextError as exc:
        print(f'project-context: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
