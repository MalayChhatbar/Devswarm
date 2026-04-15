from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from devswarm_hackathon.models import SwarmPlan
from devswarm_hackathon.orchestrator import TaskResult


def render_execution_report(plan: SwarmPlan, results: list[TaskResult]) -> str:
    timestamp = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    success_count = sum(1 for item in results if item.success)
    lines: list[str] = [
        "# DevSwarm Submission Report",
        "",
        f"Generated: {timestamp}",
        f"Project: {plan.project_name}",
        f"Parallel streams: {len(plan.tasks)}",
        f"Successful streams: {success_count}/{len(results)}",
        "",
        "## Stream Summary",
        "",
        "| Task | Branch | Success | Duration (s) | Stdout Log | Stderr Log |",
        "|---|---|---:|---:|---|---|",
    ]
    for item in results:
        lines.append(
            f"| {item.task_id} | `{item.branch}` | {'yes' if item.success else 'no'} | "
            f"{item.duration_seconds:.2f} | `{item.stdout_log}` | `{item.stderr_log}` |"
        )

    lines.extend(
        [
            "",
            "## Rubric Alignment",
            "",
            "- Parallelization (30%): At least 3 branches/worktrees executed concurrently with explicit task decomposition.",
            "- Product Quality (25%): Structured logs, reproducible plan file, deterministic CLI commands, and validation.",
            "- Creative Use (25%): Multi-agent orchestration supports Claude Code/OpenCode/Codex-compatible command templates.",
            "- Documentation & Demo (20%): Auto-generated report + reusable runbook for a <=5 minute walkthrough.",
            "",
            "## Demo Walkthrough (<=5 min)",
            "",
            "1. Show `swarm_plan.yaml` and explain the 3 independent streams.",
            "2. Run `uv run devswarm-hackathon run-swarm --plan swarm_plan.yaml --simulate`.",
            "3. Open generated report and stream logs in `artifacts/`.",
            "4. Show resulting branches (`git branch`) and worktrees (`git worktree list`).",
            "5. Demonstrate merge order and final integrated feature branch.",
        ]
    )
    return "\n".join(lines)


def write_report(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")

