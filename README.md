# Task Execution Bootstrap Init Repo

Bootstrap new business-project repositories from incoming requirements with a repeatable agent-first pattern.

This repository exists because new projects with very different requirements keep arriving, but the setup work is usually repeated from scratch.  
Its job is to turn a new requirement into a usable project starter under `projects/<project_slug>/`, with agent rules, task protocol, skill decisions, and validation already in place.

## What This Repo Is

- A bootstrap repository, not a business-delivery repository
- A standard pattern for turning a new requirement into a project workspace
- A root-level harness that guides the developer and the agent through project setup

## What You Get

- Root bootstrap rules in `AGENTS.md`
- First-session guidance in `START_HERE.md`
- Canonical local skills under `skills/`
- Skill sync into `.codex/skills/`, `.agent/skills/`, and `.trae/skills/`
- Reusable templates for project-local files
- Lightweight validators for bootstrap and task contracts

## Source of Truth

- Agent behavior is driven by `AGENTS.md` and `START_HERE.md`
- `AGENTS_CN.md` and `START_HERE_CN.md` are Chinese mirrors for developer reading
- Project execution should eventually hand off to `projects/<project_slug>/AGENTS.md`

## Repository Layout

```text
.
+-- AGENTS.md
+-- START_HERE.md
+-- AGENTS_CN.md
+-- START_HERE_CN.md
+-- README.md
+-- README_CN.md
+-- checks/
+-- projects/
+-- skills/
+-- templates/
+-- .codex/skills/   # generated mirror
+-- .agent/skills/   # generated mirror
`-- .trae/skills/    # generated mirror
```

Key directories:

- `skills/`: canonical source directory for local skills
- `templates/`: starter files for project-local `AGENTS.md`, `task.md`, and `spec/task.yaml`
- `projects/`: generated project workspaces
- `checks/`: validation and sync scripts

## Quick Start

From the repository root, start a session with:

```text
Read AGENTS.md and START_HERE.md, then help me bootstrap a new project in projects/<project_slug>/.
```

## Bootstrap Workflow

The expected flow is:

1. Sync canonical skills into the hidden agent-specific skill directories
2. Collect the requirement statement or problem statement first
3. Derive goal, inputs, outputs, constraints, and success criteria step by step
4. Ask for clarification when the requirement is still ambiguous
5. Inspect demo data if it exists
6. Use `find-skills` before inventing new skills
7. Use `skill-creator` only when reusable capability is still missing
8. Generate:
   - `projects/<project_slug>/AGENTS.md`
   - `projects/<project_slug>/task.md`
   - `projects/<project_slug>/spec/task.yaml`
9. Track unresolved issues with `clarifications_required`
10. Generate a preview result with demo data or synthetic test data
11. Confirm the interpreted requirement with the developer
12. Treat the project as ready only after clarifications are cleared

## Validation

```powershell
python checks/sync_skills.py .
python checks/validate_bootstrap_repo.py validate .
python checks/validate_task_contract.py validate projects/<project_slug>
```

## After Bootstrap

Once the project folder has been created, switch to project mode.

Recommended workflow:

1. Change directory into `projects/<project_slug>/`
2. Start a new session from inside that directory
3. Use:

```text
Read AGENTS.md, task.md, and spec/task.yaml, then work only inside this project directory.
```

This is the preferred path because the project-local `AGENTS.md` should take over after bootstrap.

If you stay at the repository root, explicitly tell the agent to work only inside `projects/<project_slug>/` and read that project's `AGENTS.md`, `task.md`, and `spec/task.yaml` first.

## Current Scope

- Focused on task-execution-system projects
- Uses a mandatory `task.md + task.yaml` dual-file protocol
- Requires unresolved questions to be tracked in `clarifications_required`
- Requires a preview result plus developer confirmation before the task is considered ready
- Supports a path from bootstrap repo toward a fuller harness-maker workflow

## Notes

- `skills/` is the only canonical skill source
- `.codex/skills/`, `.agent/skills/`, and `.trae/skills/` are generated mirrors
- Root rules are for bootstrap only; project-local rules should take over later
