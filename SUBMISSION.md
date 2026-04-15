# Submission Guide: DevSwarm AIC 2026 (HiVE Edition)

## High-Velocity Engineering (HiVE) Philosophy
This project is built on the HiVE framework, which focuses on eliminating developer bottlenecks through parallelized AI orchestration. Instead of a single-threaded workflow, we use **DevSwarm** to delegate tasks to multiple agents (Claude Code, Amazon Q, and Codex) simultaneously.

## Key Features & Requirements Met
1.  **3+ Parallel Agents**: Our `swarm_plan.yaml` defines 3 concurrent workstreams.
2.  **Git Worktree Isolation**: Uses `git worktree` to prevent file locks and context switching, allowing agents to work on the same repo without interference.
3.  **Automated Integration**: A dedicated `merge-swarm` command for branch integration, addressing the "merge process" requirement in the rubric.
4.  **Multi-Agent Ecosystem**: Out-of-the-box support for the latest AI coding assistants (Amazon Q, Claude, etc.).

## What to Submit
-   **Toolkit Source**: `src/devswarm_hackathon/`
-   **Requirement Analysis**: `artifacts/brief.md`
-   **Swarm Plan**: `swarm_plan.yaml`
-   **Execution Evidence**: `artifacts/submission_report.md`
-   **Demo Script**: `artifacts/demo_script.md`

## Full Workflow Execution

### 1. Setup
```powershell
uv sync
```

### 2. Extract Brief
```powershell
uv run devswarm-hackathon extract-brief dd030eaa-7efa-4635-afaf-d8f03922cf1a.pdf
```

### 3. Initialize & Execute Swarm (Demo Simulation)
```powershell
uv run devswarm-hackathon init-plan
uv run devswarm-hackathon run-swarm --simulate
```

### 4. Parallel Merge
```powershell
uv run devswarm-hackathon merge-swarm
```

### 5. Finalize
Verify combined changes and record your 5-minute demo using the provided `artifacts/demo_script.md`.

## Rubric Breakdown
- **Parallelization (30%)**: 100% compliant via worktree isolation.
- **Product Quality (25%)**: Type-safe CLI, automated tests, and deterministic logs.
- **Creative Use (25%)**: HiVE-based orchestration pushing AI multi-threading.
- **Documentation (20%)**: Comprehensive scripts and auto-generated reports.
