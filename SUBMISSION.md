# Submission Guide: DevSwarm AIC 2026

## Overview
This project demonstrates **High-Velocity Engineering (HiVE)** by orchestrating multiple AI agents in parallel across isolated Git worktrees. It satisfies all 4 judging criteria: Parallelization, Product Quality, Creative Use, and Documentation.

## What to Submit
1.  **Source Code**: The entire repository (excluding `.venv`, `.worktrees`, and `artifacts`).
2.  **Swarm Plan**: `swarm_plan.yaml` (Defines your task decomposition).
3.  **Execution Report**: `artifacts/submission_report.md` (Generated after a run).
4.  **Demo Video**: A < 5-minute recording of the workflow (see Demo Script).
5.  **Brief Extraction**: `artifacts/brief.md` (Proof of problem statement analysis).

## How to Run & Verify

### 1. Setup
Ensure you have `uv` installed.
```powershell
uv sync
```

### 2. Extract Brief
Analyses the provided PDF/Docx to extract requirements.
```powershell
uv run devswarm-hackathon extract-brief dd030eaa-7efa-4635-afaf-d8f03922cf1a.pdf
```

### 3. Run Parallel Swarm (Simulation)
Executes 3 parallel streams as defined in `swarm_plan.yaml`.
```powershell
uv run devswarm-hackathon run-swarm --simulate
```
*Note: Use `--simulate` for the demo to avoid dependency on external AI CLI keys.*

### 4. Verify Outputs
Check `artifacts/submission_report.md` for the execution summary and `artifacts/logs/` for individual stream outputs.

### 5. Cleanup
To reset the environment for another run:
```powershell
uv run devswarm-hackathon clean-swarm
```

## Implementation Details
- **Orchestrator**: Uses `asyncio` to spawn parallel processes.
- **Isolation**: Uses `git worktree` to ensure agents don't collide on the same file system.
- **Reporting**: Auto-generates a Markdown report mapping execution results to the scoring rubric.
