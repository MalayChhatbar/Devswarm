from __future__ import annotations

import asyncio
import textwrap
from pathlib import Path
from typing import Annotated

import typer
import yaml
from rich import print

from devswarm_hackathon.brief import extract_brief
from devswarm_hackathon.orchestrator import run_plan, clean_swarm, merge_swarm
from devswarm_hackathon.reporting import render_execution_report, write_report

app = typer.Typer(help="DevSwarm hackathon helper CLI.")


@app.command("extract-brief")
def extract_brief_cmd(
    files: Annotated[list[Path], typer.Argument(help="Input .pdf/.docx files.")],
    output: Annotated[Path, typer.Option("--output", "-o")] = Path("artifacts/brief.md"),
) -> None:
    text = extract_brief(files)
    if not text:
        raise typer.BadParameter("No text extracted. Provide at least one valid .pdf or .docx file.")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(f"[green]Wrote brief extraction:[/green] {output}")


@app.command("init-plan")
def init_plan_cmd(
    output: Annotated[Path, typer.Option("--output", "-o")] = Path("swarm_plan.yaml"),
) -> None:
    template = {
        "project_name": "Weather Dashboard HiVE Demo",
        "tasks": [
            {
                "id": "backend-fastapi",
                "goal": "Implement Python FastAPI service with mock weather data.",
                "branch": "swarm/backend",
                "worktree": ".worktrees/backend",
                "command": "claude -p \"Implement FastAPI endpoints with Pydantic models for current weather data.\"",
                "env": {},
            },
            {
                "id": "frontend-react",
                "goal": "Build React dashboard with Tailwind and chart visualization.",
                "branch": "swarm/frontend",
                "worktree": ".worktrees/frontend",
                "command": "q run \"Create a responsive React dashboard component to display weather stats.\"",
                "env": {},
            },
            {
                "id": "infra-cicd",
                "goal": "Prepare GitHub Actions CI and Docker deployment configs.",
                "branch": "swarm/infra",
                "worktree": ".worktrees/infra",
                "command": "codex exec \"Generate Dockerfile and .github/workflows/main.yml for a Python/React app.\"",
                "env": {},
            },
        ],
    }
    output.write_text(yaml.safe_dump(template, sort_keys=False), encoding="utf-8")
    print(f"[green]Created plan template (Aligned with Amazon Q and Claude Code):[/green] {output}")


@app.command("run-swarm")
def run_swarm_cmd(
    plan: Annotated[Path, typer.Option("--plan", "-p")] = Path("swarm_plan.yaml"),
    simulate: Annotated[bool, typer.Option(help="Simulate execution without calling external agent CLIs.")] = False,
    report_path: Annotated[Path, typer.Option("--report", "-r")] = Path("artifacts/submission_report.md"),
) -> None:
    repo_root = Path.cwd()
    parsed_plan, results = asyncio.run(run_plan(plan, repo_root, simulate=simulate))
    report = render_execution_report(parsed_plan, results)
    write_report(report_path, report)
    print(f"[green]Execution complete. Report:[/green] {report_path}")


@app.command("merge-swarm")
def merge_swarm_cmd(
    plan: Annotated[Path, typer.Option("--plan", "-p")] = Path("swarm_plan.yaml"),
) -> None:
    repo_root = Path.cwd()
    logs = merge_swarm(plan, repo_root)
    print("[bold cyan]Merge Results:[/bold cyan]")
    for log in logs:
        print(f" - {log}")


@app.command("clean-swarm")
def clean_swarm_cmd(
    plan: Annotated[Path, typer.Option("--plan", "-p")] = Path("swarm_plan.yaml"),
) -> None:
    repo_root = Path.cwd()
    clean_swarm(plan, repo_root)
    print(f"[yellow]Cleanup complete for plan:[/yellow] {plan}")


@app.command("demo-script")
def demo_script_cmd(
    output: Annotated[Path, typer.Option("--output", "-o")] = Path("artifacts/demo_script.md"),
) -> None:
    text = textwrap.dedent(
        """\
        # 5-Minute Demo Script: Orchestrating the Swarm (HiVE)

        1. **Context (1 min)**:
           - Explain DevSwarm's philosophy: Parallelizing AI agents across branches using isolated Git worktrees.
           - Show `swarm_plan.yaml` - note the 3 parallel streams (Backend, Frontend, Infra).
        
        2. **Execution (1 min)**:
           - Run: `uv run devswarm-hackathon run-swarm --simulate`.
           - Highlight that agents work in different `worktree` folders so they never hit file lock issues or merge conflicts during development.

        3. **Verification (1 min)**:
           - Inspect `artifacts/submission_report.md` for the performance breakdown.
           - Show `git worktree list` to prove isolation.

        4. **Merge Integration (1 min)**:
           - Run: `uv run devswarm-hackathon merge-swarm`.
           - Demonstrate that all three streams (API, UI, CI/CD) are now combined into the main branch.

        5. **Conclusion (1 min)**:
           - Show final file structure including combined results.
           - Reiterate **HiVE** principles: High velocity through parallel, non-blocking workstreams.
        """
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(f"[green]Demo script generated:[/green] {output}")


def main() -> None:
    app()
