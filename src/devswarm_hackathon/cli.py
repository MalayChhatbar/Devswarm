from __future__ import annotations

import asyncio
import textwrap
from pathlib import Path
from typing import Annotated

import typer
import yaml
from rich import print

from devswarm_hackathon.brief import extract_brief
from devswarm_hackathon.orchestrator import run_plan, clean_swarm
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
        "project_name": "Orchestrate the Swarm Submission",
        "tasks": [
            {
                "id": "backend-api",
                "goal": "Implement API endpoints and tests.",
                "branch": "swarm/backend-api",
                "worktree": ".worktrees/backend-api",
                "command": "claude -p \"Implement API endpoints and tests.\"",
                "env": {},
            },
            {
                "id": "frontend-ui",
                "goal": "Build UI and integration hooks.",
                "branch": "swarm/frontend-ui",
                "worktree": ".worktrees/frontend-ui",
                "command": "opencode run \"Build UI and integration hooks.\"",
                "env": {},
            },
            {
                "id": "docs-demo",
                "goal": "Prepare docs, architecture notes, and demo script.",
                "branch": "swarm/docs-demo",
                "worktree": ".worktrees/docs-demo",
                "command": "codex exec \"Prepare docs and demo script.\"",
                "env": {},
            },
        ],
    }
    output.write_text(yaml.safe_dump(template, sort_keys=False), encoding="utf-8")
    print(f"[green]Created plan template:[/green] {output}")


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
        # 5-Minute Demo Script

        1. Show challenge brief (`artifacts/brief.md`) and identify the 4 scoring criteria.
        2. Open `swarm_plan.yaml` and explain task decomposition into 3+ independent streams.
        3. Run: `uv run devswarm-hackathon run-swarm --plan swarm_plan.yaml --simulate`.
        4. Show parallel stream logs from `artifacts/logs/` and report table in `artifacts/submission_report.md`.
        5. Show git isolation:
           - `git worktree list`
           - `git branch --list 'swarm/*'`
        6. Explain merge strategy:
           - Merge low-risk stream first (docs/infra), then backend, then frontend integration.
        """
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    print(f"[green]Demo script generated:[/green] {output}")


def main() -> None:
    app()
