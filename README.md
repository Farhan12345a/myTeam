# myTeam — Studio Crew

A [crewAI](https://crewai.com) project that models a **boutique fitness studio** product team: an architect, a Python developer, a Gradio portal designer, and a QA specialist. They work sequentially to design, implement, demo, and test a membership module—same workflow as the course engineering crew, different domain and layout.

## Setup

Python **3.10–3.12** recommended. Install [uv](https://docs.astral.sh/uv/) (or use pip), then from this folder:

```bash
cd myTeam
uv sync
# or: crewai install
```

Add API keys to `.env` (e.g. `OPENAI_API_KEY`, provider keys for Anthropic models in `blueprint/agents.yaml`).

## Customize

| What | Where |
|------|--------|
| Agent personas | `src/my_team/blueprint/agents.yaml` |
| Task pipeline | `src/my_team/blueprint/tasks.yaml` |
| Crew wiring | `src/my_team/orchestrator.py` |
| Product brief & targets | `src/my_team/run_config.py` |
| Optional tools | `src/my_team/utilities/helper_tool.py` |

Edit `PRODUCT_BRIEF`, `TARGET_MODULE`, or `TARGET_CLASS` in `run_config.py` for a different mini-product.

## Run

From `myTeam/`:

```bash
crewai run
# or
uv run my_team
```

Artifacts land in `deliverables/`:

- `membership.py_design.md` — architect blueprint
- `membership.py` — backend module
- `app.py` — Gradio demo
- `test_membership.py` — unit tests

## Agents

1. **Studio Architect** — markdown design from the brief  
2. **Core Developer** — implements `membership.py` (`StudioMember`)  
3. **Portal Designer** — Gradio `app.py`  
4. **Validation Specialist** — pytest module  

Process is **sequential**: each task can use prior task output via `context`.

## vs `3_crew/engineering_team`

Same four-step pipeline (design → code → UI → tests), but:

- Wellness studio brief instead of trading accounts  
- Package `my_team`, configs under `blueprint/`, outputs in `deliverables/`  
- `orchestrator.py` + `run_config.py` instead of inline constants in `main.py`  
- Tasks declared before agents in `orchestrator.py`  
