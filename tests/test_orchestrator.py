from pathlib import Path

import pytest
import yaml

from devswarm_hackathon.orchestrator import load_plan


def test_load_plan_rejects_less_than_three_tasks(tmp_path: Path) -> None:
    payload = {
        "project_name": "x",
        "tasks": [
            {"id": "a", "goal": "g1", "branch": "b1", "worktree": ".worktrees/a", "command": "echo a"},
            {"id": "b", "goal": "g2", "branch": "b2", "worktree": ".worktrees/b", "command": "echo b"},
        ],
    }
    path = tmp_path / "plan.yaml"
    path.write_text(yaml.safe_dump(payload), encoding="utf-8")
    with pytest.raises(ValueError):
        load_plan(path)

