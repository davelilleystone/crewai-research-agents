# CrewAI - Two-Agent Research Assistant

## Project Goals
The aim of this project is to build a minimal yet extensible multi-agent research workflow using [CrewAI].  
The system will feature two specialised agents — a **Researcher** and a **Reviewer** — that collaborate to generate, fact-check, and refine research outputs.  
This serves both as a learning exercise in multi-agent orchestration and as a foundation for more advanced agent-based research assistants.

---

## Setup
- Install/verify **uv**.
- Create a new project folder; init git; set Python version.
- Decide on a permissive license and add a basic README skeleton.

## Project Structure

```text
src/                # App code
  agents/           # Agent definitions (roles, tools, prompts)
  tasks/            # Task templates / orchestration steps
  flows/            # How agents hand off work
  config/           # Settings, model names, toggles (YAML/TOML)
  utils/            # Logging, tracing, helpers
tests/              # Smoke tests for agents & flows
.env.example        # Required keys (no secrets)
pyproject.toml      # Managed by uv
README.md           # How to run
```
## Secrets & Config
- Load from `.env` (user-local), fall back to env vars in CI.
- Single config entry point (e.g., `config/runtime`) for model, temperature, timeouts, tracing toggle.

## Dependencies
- **Core**: CrewAI, LangChain (if needed), OpenAI (or chosen LLM provider).
- **Optional**: logging/tracing (e.g., structlog/opentelemetry), python-dotenv, pytest.

## Agent Design
- **Researcher** — plans queries, gathers sources, drafts findings.  
- **Reviewer** — checks claims, enforces structure, requests clarifications/retries.  

Each agent should have:
- Objective  
- Inputs/outputs  
- Allowed tools  
- Stop conditions  
- Quality checklist  

## Flow (MVP)
1. User task → Researcher plan → research notes.  
2. Reviewer validates sources/structure → returns edits or approval.  
3. Output formatter (simple) → final artifact.  

## Minimal Working Path (Day 1)
- Implement one tiny task (“summarise X with 3 citations”).  
- Researcher produces bullet notes.  
- Reviewer enforces: sources present, <N> bullets, no fluff.  
- Save output to console/file.  

## Testing & Quality
- **Smoke test**: run a single task end-to-end.  
- **Determinism**: fixed temperature in tests.  
- **Contract tests**: assert schema of agent outputs (keys present, lengths, etc.).  

## Repo Hygiene
- `.gitignore` for venv, cache, local files.  
- Pre-commit hooks (format/lint later if needed).  
- README includes run instructions, env setup, gotchas.  

## Nice-to-Haves (Post-MVP)
- Toggle providers/models via config.  
- Simple trace logs per run (timestamps, agent, tokens).  
- “Dry-run” mode to print planned steps without calling the model. 