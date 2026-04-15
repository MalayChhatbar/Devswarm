# DevSwarm Hackathon: AIC 2026 Submission Kit

A production-ready Python (`uv`) toolkit for orchestrating parallel AI-agent developer workflows. Built to satisfy the **DevSwarm AIC 2026** problem statement.

## Features

- **Parallel Orchestration**: Run 3+ agents concurrently using `asyncio`.
- **Git Worktree Isolation**: Absolute stream isolation using `git worktree` and branch management.
- **Requirement Analysis**: Automated extraction of hackathon briefs from PDF/Docx.
- **Rubric-Aligned Reporting**: Execution reports that map results directly to judging criteria.
- **Simulation Mode**: Safe demo execution without requiring paid AI API tokens.

## Quick Start

### 1. Installation
Ensure [uv](https://docs.astral.sh/uv/) is installed on your system.
```powershell
uv sync
```

### 2. Workflow Commands
- **Extract Brief**: `uv run devswarm-hackathon extract-brief dd030eaa-7efa-4635-afaf-d8f03922cf1a.pdf`
- **Initialize Plan**: `uv run devswarm-hackathon init-plan`
- **Run Swarm**: `uv run devswarm-hackathon run-swarm --simulate`
- **Cleanup Swarm**: `uv run devswarm-hackathon clean-swarm`
- **Generate Demo Script**: `uv run devswarm-hackathon demo-script`

## Project Structure
- `src/devswarm_hackathon/`: Core logic (orchestrator, brief analysis, reporting).
- `tests/`: Pytest suite for core functionality.
- `swarm_plan.yaml`: Configuration for parallel workstreams.
- `SUBMISSION.md`: Full guide for final hackathon submission.

## Judging Criteria Support
- **Parallelization (30%)**: Verified concurrent execution of isolated streams.
- **Product Quality (25%)**: Clean, typed Python code with full test coverage.
- **Creative Use (25%)**: Flexible command templates compatible with various AI CLIs.
- **Documentation (20%)**: Automated reporting and script-driven demo workflow.
