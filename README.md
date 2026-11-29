# DevLab AI — Episode 1

An extensible Python application core for the **From Code to Cloud & AI** series.

## Setup

Requires Python 3.11+.

Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python main.py
python -m pytest -v
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python main.py
python -m pytest -v
```

## Architectural rule

Business logic belongs in `devlab/service.py`, not in a CLI, API route, database driver, or AI prompt. Each future episode adds an adapter or feature to this existing code.

## Course integration

- L1E1: domain entities, service, in-memory repository, CLI, unit tests.
- L1E2: Git/GitHub workflow, branches, PR, README, review.
- L1E3: FastAPI routes using the **same** service.
- L1E4: persistent SQLite repository, later PostgreSQL when Docker Compose is introduced.
- L1E5: authentication, validation, and authorization around API operations.
- L2: Linux, containers, Compose, test automation, CI/CD.
- L3: local Kubernetes, services/ingress, Helm, Terraform local lab.
- L4: Ollama, AI insights, RAG documentation, MCP tools around the existing service.

## Current limitation

The in-memory repository deliberately resets when the process exits. Persistence comes in Level 1 Episode 4.
