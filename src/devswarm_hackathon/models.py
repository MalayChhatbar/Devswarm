from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class SwarmTask:
    id: str
    goal: str
    branch: str
    worktree: Path
    command: str
    env: dict[str, str] = field(default_factory=dict)

    @staticmethod
    def from_dict(data: dict[str, Any]) -> "SwarmTask":
        return SwarmTask(
            id=str(data["id"]),
            goal=str(data["goal"]),
            branch=str(data["branch"]),
            worktree=Path(str(data["worktree"])),
            command=str(data["command"]),
            env={str(k): str(v) for k, v in (data.get("env") or {}).items()},
        )


@dataclass
class SwarmPlan:
    project_name: str
    tasks: list[SwarmTask]

    @staticmethod
    def from_dict(data: dict[str, Any]) -> "SwarmPlan":
        tasks = [SwarmTask.from_dict(item) for item in data.get("tasks", [])]
        return SwarmPlan(project_name=str(data.get("project_name", "DevSwarm Submission")), tasks=tasks)

