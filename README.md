# DevSwarm AIC 2026 Submission Kit

Python (`uv`) toolkit to execute and document a multi-agent parallel development workflow for the DevSwarm challenge.

## What This Solves

The prompt requires:

1. At least 3 agents running in parallel on separate branches/worktrees.
2. A functional project workflow.
3. Clear documentation of decomposition + merge strategy.
4. A short demo flow.

This repo provides a reproducible CLI that does exactly that.

## Setup

```powershell
uv sync
```

## Commands

1. Extract hackathon brief from files:

```powershell
uv run devswarm-hackathon extract-brief dd030eaa-7efa-4635-afaf-d8f03922cf1a.pdf -o artifacts/brief.md
```

2. Generate a 3-stream plan template:

```powershell
uv run devswarm-hackathon init-plan -o swarm_plan.yaml
```

3. Run parallel swarm (simulation mode for demo safety):

```powershell
uv run devswarm-hackathon run-swarm --plan swarm_plan.yaml --simulate
```

4. Generate demo script:

```powershell
uv run devswarm-hackathon demo-script
```

## How It Demonstrates Judging Criteria

- Parallelization (30%): Concurrent execution for 3+ workstreams with isolated git worktrees.
- Product Quality (25%): Typed Python modules, test coverage for plan validation/reporting, deterministic outputs.
- Creative Use (25%): Compatible task command layer for Claude Code, OpenCode, and Codex-like CLIs.
- Documentation & Demo (20%): Auto-generated report + scripted 5-minute walkthrough.

## Notes

- Only one input file was available locally (`.pdf`). No `.docx` file was found in the workspace.
- See `docs/market_analysis.md` for company/pattern research and strategy rationale.
