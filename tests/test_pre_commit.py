from __future__ import annotations

import re
from pathlib import Path

import yaml


def test_pre_commit_checks_the_project_for_env_example_and_compose_changes() -> None:
    manifest = Path(__file__).resolve().parents[1] / ".pre-commit-hooks.yaml"
    hooks = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    hook = next(hook for hook in hooks if hook["id"] == "dockenv")
    assert hook["entry"] == "dockenv check"
    assert hook["language"] == "python"
    assert hook["pass_filenames"] is False

    files = re.compile(hook["files"])
    for path in (".env.example", "compose.yml", "docker-compose.yaml", "app/compose.override.yaml"):
        assert files.search(path), path
    for path in (".env", "mycompose.yml", "compose.yaml.bak", "README.md"):
        assert not files.search(path), path
