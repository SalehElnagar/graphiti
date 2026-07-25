import json
import subprocess
from pathlib import Path

import pytest

from scripts.check_fork_state import ForkStateError, classify_repository, load_manifest


def git(repository: Path, *args: str) -> str:
    result = subprocess.run(
        ['git', *args],
        cwd=repository,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def commit(repository: Path, message: str, content: str) -> str:
    marker = repository / 'marker.txt'
    marker.write_text(content, encoding='utf-8')
    git(repository, 'add', 'marker.txt')
    git(
        repository,
        '-c',
        'user.name=Graphiti Test',
        '-c',
        'user.email=graphiti-test@example.invalid',
        'commit',
        '-m',
        message,
    )
    return git(repository, 'rev-parse', 'HEAD')


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    git(tmp_path, 'init', '--initial-branch=main')
    commit(tmp_path, 'base', 'base')
    return tmp_path


def test_classifies_aligned_refs(repository: Path):
    result = classify_repository(repository, 'main', 'main')

    assert result['status'] == 'aligned'
    assert result['upstream_commit'] == result['runtime_commit']
    assert result['merge_base'] == result['runtime_commit']


def test_classifies_locally_ahead_runtime(repository: Path):
    git(repository, 'branch', 'upstream-main')
    git(repository, 'switch', '-c', 'saleh/runtime')
    runtime_commit = commit(repository, 'runtime patch', 'runtime')

    result = classify_repository(repository, 'upstream-main', 'saleh/runtime')

    assert result['status'] == 'locally_ahead'
    assert result['runtime_commit'] == runtime_commit


def test_classifies_update_available(repository: Path):
    git(repository, 'branch', 'saleh/runtime')
    upstream_commit = commit(repository, 'upstream update', 'upstream')

    result = classify_repository(repository, 'main', 'saleh/runtime')

    assert result['status'] == 'update_available'
    assert result['upstream_commit'] == upstream_commit


def test_classifies_diverged_refs(repository: Path):
    git(repository, 'branch', 'saleh/runtime')
    commit(repository, 'upstream update', 'upstream')
    git(repository, 'switch', 'saleh/runtime')
    commit(repository, 'runtime patch', 'runtime')

    result = classify_repository(repository, 'main', 'saleh/runtime')

    assert result['status'] == 'diverged'
    assert result['upstream_commit'] != result['runtime_commit']


def test_missing_ref_fails_closed(repository: Path):
    with pytest.raises(ForkStateError, match='does not resolve'):
        classify_repository(repository, 'missing-upstream', 'main')


def test_manifest_requires_supported_schema_version(tmp_path: Path):
    manifest = tmp_path / '.graphiti-fork.json'
    manifest.write_text(json.dumps({'schema_version': '99'}), encoding='utf-8')

    with pytest.raises(ForkStateError, match='schema_version'):
        load_manifest(manifest)


def test_manifest_requires_branch_fields(tmp_path: Path):
    manifest = tmp_path / '.graphiti-fork.json'
    manifest.write_text(
        json.dumps(
            {
                'schema_version': '1',
                'upstream_repository': 'https://example.invalid/upstream.git',
                'fork_repository': 'https://example.invalid/fork.git',
            }
        ),
        encoding='utf-8',
    )

    with pytest.raises(ForkStateError, match='upstream_branch'):
        load_manifest(manifest)
