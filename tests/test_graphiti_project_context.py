import json
from types import SimpleNamespace

import pytest

from scripts.graphiti_project_context import (
    ProjectContextError,
    ProjectContextRequest,
    collect_project_context,
)


class FakeSession:
    def __init__(self):
        self.calls: list[tuple[str, dict[str, object]]] = []

    async def call_tool(self, name: str, arguments: dict[str, object]):
        self.calls.append((name, arguments))
        payloads = {
            'get_status': {'status': 'ok', 'message': 'connected'},
            'get_episodes': {'message': 'ok', 'episodes': [{'name': 'latest'}]},
            'search_nodes': {'message': 'ok', 'nodes': [{'name': 'Graphiti'}]},
            'search_memory_facts': {'message': 'ok', 'facts': [{'fact': 'healthy'}]},
        }
        return SimpleNamespace(
            content=[SimpleNamespace(text=json.dumps(payloads[name]))],
            isError=False,
        )


@pytest.mark.asyncio
async def test_collects_health_and_context_with_one_explicit_group():
    session = FakeSession()

    result = await collect_project_context(
        session,
        ProjectContextRequest(
            group_id='harmony-cloud-shared-brain',
            query='current architecture and status',
            max_episodes=5,
            max_nodes=6,
            max_facts=7,
        ),
    )

    assert result == {
        'authority': 'derived_recall',
        'group_id': 'harmony-cloud-shared-brain',
        'query': 'current architecture and status',
        'service': {'status': 'ok', 'message': 'connected'},
        'episodes': [{'name': 'latest'}],
        'nodes': [{'name': 'Graphiti'}],
        'facts': [{'fact': 'healthy'}],
    }
    assert session.calls == [
        ('get_status', {}),
        (
            'get_episodes',
            {'group_ids': 'harmony-cloud-shared-brain', 'max_episodes': 5},
        ),
        (
            'search_nodes',
            {
                'query': 'current architecture and status',
                'group_ids': 'harmony-cloud-shared-brain',
                'max_nodes': 6,
            },
        ),
        (
            'search_memory_facts',
            {
                'query': 'current architecture and status',
                'group_ids': 'harmony-cloud-shared-brain',
                'max_facts': 7,
            },
        ),
    ]


@pytest.mark.asyncio
@pytest.mark.parametrize('group_id', ['', '   '])
async def test_rejects_missing_project_group(group_id: str):
    with pytest.raises(ProjectContextError, match='group_id'):
        await collect_project_context(
            FakeSession(),
            ProjectContextRequest(group_id=group_id, query='status'),
        )


@pytest.mark.asyncio
async def test_rejects_mcp_error_response():
    class ErrorSession(FakeSession):
        async def call_tool(self, name: str, arguments: dict[str, object]):
            if name == 'get_episodes':
                return SimpleNamespace(
                    content=[SimpleNamespace(text=json.dumps({'error': 'database unavailable'}))],
                    isError=True,
                )
            return await super().call_tool(name, arguments)

    with pytest.raises(ProjectContextError, match='get_episodes'):
        await collect_project_context(
            ErrorSession(),
            ProjectContextRequest(group_id='project-a', query='status'),
        )
