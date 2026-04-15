from pathlib import Path

from devswarm_hackathon.models import SwarmPlan, SwarmTask
from devswarm_hackathon.orchestrator import TaskResult
from devswarm_hackathon.reporting import render_execution_report


def test_render_execution_report_contains_rubric() -> None:
    plan = SwarmPlan(
        project_name="demo",
        tasks=[
            SwarmTask("a", "g1", "b1", Path(".worktrees/a"), "echo a"),
            SwarmTask("b", "g2", "b2", Path(".worktrees/b"), "echo b"),
            SwarmTask("c", "g3", "b3", Path(".worktrees/c"), "echo c"),
        ],
    )
    results = [
        TaskResult("a", "b1", Path("x"), True, 0, 1.0, Path("a.out"), Path("a.err")),
        TaskResult("b", "b2", Path("y"), True, 0, 1.0, Path("b.out"), Path("b.err")),
        TaskResult("c", "b3", Path("z"), True, 0, 1.0, Path("c.out"), Path("c.err")),
    ]

    report = render_execution_report(plan, results)

    assert "Rubric Alignment" in report
    assert "Parallelization (30%)" in report
    assert "Successful streams: 3/3" in report

