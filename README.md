# DevSwarm HiVE Orchestrator (AIC 2026 Submission)

A production-grade Python (`uv`) toolkit designed to orchestrate parallel AI-agent developer workflows. This project implements the **High-Velocity Engineering (HiVE)** philosophy by enabling multiple AI agents to work concurrently across isolated Git worktrees.

## 🚀 Key Features

- **HiVE Parallelization**: Executes 3+ AI agents (Claude Code, Amazon Q, Codex) simultaneously using `asyncio`.
- **Git Worktree Isolation**: Uses `git worktree` and branch management to ensure zero file locks or merge conflicts during parallel development.
- **Automated Requirement Analysis**: Programmatic extraction of hackathon briefs from PDF/Docx source files.
- **Merge Orchestration**: Automated integration of parallel feature branches into the main codebase.
- **Rubric-Aligned Reporting**: Generates Markdown reports mapping execution results directly to the AIC 2026 judging criteria.

## 🛠️ Technology Stack

- **Language**: Python 3.11+ (Type-safe)
- **Dependency Management**: [uv](https://docs.astral.sh/uv/)
- **Core Libraries**: `typer` (CLI), `pypdf` (Parsing), `asyncio` (Parallelism), `rich` (UI/Logging).

## 📂 Project Structure

```text
D:\Devswarm\
├── src/devswarm_hackathon/  # Core Orchestrator & CLI Logic
├── tests/                   # Automated Pytest Suite
├── artifacts/               # Generated Submission Assets (Brief, Report, Logs)
├── swarm_plan.yaml          # Parallel Task Decomposition (HiVE Plan)
├── SUBMISSION.md            # HiVE Strategy & Rubric Alignment Guide
└── TEAM_DETAILS.json        # Official Team Information
```

## 🏃 Quick Start

### 1. Installation
```powershell
uv sync
```

### 2. Workflow Commands
- **Analyze Brief**: `uv run devswarm-hackathon extract-brief dd030eaa-7efa-4635-afaf-d8f03922cf1a.pdf`
- **Initialize Plan**: `uv run devswarm-hackathon init-plan`
- **Execute Swarm**: `uv run devswarm-hackathon run-swarm --simulate`
- **Merge Streams**: `uv run devswarm-hackathon merge-swarm`
- **Generate Demo Script**: `uv run devswarm-hackathon demo-script`
- **Clean Environment**: `uv run devswarm-hackathon clean-swarm`

## ⚖️ Rubric Alignment
- **Parallelization (30%)**: Verified concurrent execution of isolated workstreams.
- **Product Quality (25%)**: Clean, typed, and tested Python implementation.
- **Creative Use (25%)**: HiVE-based orchestration pushing the boundaries of AI multi-threading.
- **Documentation (20%)**: Automated reporting and script-driven demo workflow.
