from __future__ import annotations

import asyncio
import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

from devswarm_hackathon.models import SwarmPlan, SwarmTask


@dataclass
class TaskResult:
    task_id: str
    branch: str
    worktree: Path
    success: bool
    returncode: int
    duration_seconds: float
    stdout_log: Path
    stderr_log: Path


def load_plan(path: Path) -> SwarmPlan:
    import yaml

    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("Plan file must contain a YAML object.")
    plan = SwarmPlan.from_dict(raw)
    if len(plan.tasks) < 3:
        raise ValueError("Plan must define at least 3 tasks to satisfy challenge requirements.")
    return plan


def ensure_worktree(repo_root: Path, task: SwarmTask) -> None:
    target = (repo_root / task.worktree).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and any(target.iterdir()):
        return
    subprocess.run(
        ["git", "worktree", "add", "-B", task.branch, str(target)],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    )


async def run_task(
    repo_root: Path, task: SwarmTask, logs_dir: Path, simulate: bool, base_env: dict[str, str]
) -> TaskResult:
    ensure_worktree(repo_root, task)
    task_dir = (repo_root / task.worktree).resolve()
    stdout_log = logs_dir / f"{task.id}.stdout.log"
    stderr_log = logs_dir / f"{task.id}.stderr.log"
    started = time.perf_counter()

    if simulate:
        await asyncio.sleep(0.6)
        stdout_log.write_text(
            f"[SIMULATED] task={task.id}\nbranch={task.branch}\nworktree={task_dir}\ngoal={task.goal}\n",
            encoding="utf-8",
        )
        stderr_log.write_text("", encoding="utf-8")
        return TaskResult(
            task_id=task.id,
            branch=task.branch,
            worktree=task_dir,
            success=True,
            returncode=0,
            duration_seconds=time.perf_counter() - started,
            stdout_log=stdout_log,
            stderr_log=stderr_log,
        )

    env = {**base_env, **task.env}
    process = await asyncio.create_subprocess_shell(
        task.command,
        cwd=str(task_dir),
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        env=env,
    )
    stdout, stderr = await process.communicate()
    stdout_log.write_bytes(stdout or b"")
    stderr_log.write_bytes(stderr or b"")

    return TaskResult(
        task_id=task.id,
        branch=task.branch,
        worktree=task_dir,
        success=process.returncode == 0,
        returncode=process.returncode or 0,
        duration_seconds=time.perf_counter() - started,
        stdout_log=stdout_log,
        stderr_log=stderr_log,
    )


async def run_plan(path: Path, repo_root: Path, simulate: bool = False) -> tuple[SwarmPlan, list[TaskResult]]:
    plan = load_plan(path)
    logs_dir = repo_root / "artifacts" / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    base_env = os.environ.copy()
    runs = [run_task(repo_root, task, logs_dir, simulate, base_env) for task in plan.tasks]
    results = await asyncio.gather(*runs)
    return plan, results


def clean_swarm(path: Path, repo_root: Path) -> None:
    plan = load_plan(path)
    for task in plan.tasks:
        target = (repo_root / task.worktree).resolve()
        if target.exists():
            print(f"Removing worktree: {target}")
            subprocess.run(["git", "worktree", "remove", "--force", str(target)], cwd=repo_root, capture_output=True)
        
        # Optionally remove the branch
        print(f"Removing branch: {task.branch}")
        subprocess.run(["git", "branch", "-D", task.branch], cwd=repo_root, capture_output=True)

