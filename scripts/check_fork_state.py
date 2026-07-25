#!/usr/bin/env python3
"""Classify the relationship between local upstream and runtime Git refs."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


class ForkStateError(RuntimeError):
    """Raised when fork state cannot be classified safely."""


def run_git(repository: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ['git', *args],
            cwd=repository,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        detail = exc.stderr.strip() if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        raise ForkStateError(detail or f'git {" ".join(args)} failed') from exc
    return result.stdout.strip()


def resolve_ref(repository: Path, ref: str) -> str:
    try:
        return run_git(repository, 'rev-parse', '--verify', f'{ref}^{{commit}}')
    except ForkStateError as exc:
        raise ForkStateError(f"Git ref '{ref}' does not resolve to a commit") from exc


def classify_repository(repository: Path, upstream_ref: str, runtime_ref: str) -> dict[str, str]:
    repository = repository.resolve()
    upstream_commit = resolve_ref(repository, upstream_ref)
    runtime_commit = resolve_ref(repository, runtime_ref)
    merge_base = run_git(repository, 'merge-base', upstream_commit, runtime_commit)

    if upstream_commit == runtime_commit:
        status = 'aligned'
    elif merge_base == upstream_commit:
        status = 'locally_ahead'
    elif merge_base == runtime_commit:
        status = 'update_available'
    else:
        status = 'diverged'

    return {
        'status': status,
        'upstream_ref': upstream_ref,
        'runtime_ref': runtime_ref,
        'upstream_commit': upstream_commit,
        'runtime_commit': runtime_commit,
        'merge_base': merge_base,
    }


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        manifest = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as exc:
        raise ForkStateError(f'Unable to read fork manifest {path}: {exc}') from exc

    if manifest.get('schema_version') != '1':
        raise ForkStateError("Fork manifest schema_version must be '1'")

    required = (
        'upstream_repository',
        'fork_repository',
        'upstream_branch',
        'runtime_branch',
    )
    for field in required:
        if not isinstance(manifest.get(field), str) or not manifest[field].strip():
            raise ForkStateError(f"Fork manifest field '{field}' must be a non-empty string")
    return manifest


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, default=Path.cwd())
    parser.add_argument('--manifest', type=Path)
    parser.add_argument('--upstream-ref')
    parser.add_argument('--runtime-ref')
    parser.add_argument('--json', action='store_true', dest='json_output')
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    repository = args.repository.resolve()
    manifest_path = args.manifest or repository / '.graphiti-fork.json'

    try:
        manifest = load_manifest(manifest_path)
        upstream_ref = args.upstream_ref or f'refs/remotes/upstream/{manifest["upstream_branch"]}'
        runtime_ref = args.runtime_ref or f'refs/remotes/fork/{manifest["runtime_branch"]}'
        result = classify_repository(repository, upstream_ref, runtime_ref)
    except ForkStateError as exc:
        print(f'fork-state: {exc}', file=sys.stderr)
        return 2

    if args.json_output:
        print(json.dumps(result, sort_keys=True))
    else:
        print(f'fork-state: {result["status"]}')
        print(f'upstream: {result["upstream_commit"]} ({result["upstream_ref"]})')
        print(f'runtime:  {result["runtime_commit"]} ({result["runtime_ref"]})')
        print(f'base:     {result["merge_base"]}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
