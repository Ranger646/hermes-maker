# Start Here

Use this repository when you want an agent to help bootstrap a new task-execution-system project.

The source-of-truth files for agent behavior are `AGENTS.md` and `START_HERE.md`.
The Chinese mirrors `AGENTS_CN.md` and `START_HERE_CN.md` are for developer reading only.

## What To Say In The First Session

Use a short prompt like:

```text
Read AGENTS.md and START_HERE.md, then help me bootstrap a new project in projects/<project_slug>/.
```

## What The Agent Should Do

1. Run `python checks/sync_skills.py .` first.
2. Create `.codex/skills/`, `.agent/skills/`, and `.trae/skills/` if they do not exist.
3. Copy every canonical skill from `skills/` into those directories.
4. Skip any same-named skill that already exists in a target directory.
5. Ask the developer for the project requirement or problem statement first.
6. Based on that requirement statement, clarify the goal, inputs, outputs, constraints, and success criteria step by step.
7. If the requirement is unclear, incomplete, or contradictory, stop and ask the developer to clarify it.
8. If the project has input data, ask the developer to place demo data inside the target project folder.
9. Read the demo data and check for unclear field names, field meanings, units, codes, or business semantics.
10. If any data meaning is unclear, ask the developer to explain it before continuing.
11. Use `skills/find-skills/SKILL.md` first to look for reusable skills or installable skills.
12. If no suitable skill exists and the capability is worth reusing, use `skills/skill-creator/SKILL.md`.
13. Generate:
   - `projects/<project_slug>/AGENTS.md`
   - `projects/<project_slug>/task.md`
   - `projects/<project_slug>/spec/task.yaml`
14. Generate one preview test result after the first draft. Use demo data if available; otherwise generate synthetic test data.
15. Use that preview result to ask the developer whether the requirement interpretation is correct.
16. Keep unresolved questions mirrored in `task.md` and `spec/task.yaml`, and clear `clarifications_required` before treating the task as ready.
17. Keep all project-local assets inside `projects/<project_slug>/`.

## Minimum Output Of A Bootstrap Session

- one concrete project folder under `projects/`,
- one project-specific `AGENTS.md`,
- one task brief,
- one clear requirement statement that the structured task details were derived from,
- one machine-readable task contract with an explicit `clarifications_required` list,
- one preview test result generated from demo data or synthetic test data,
- one explicit requirement-confirmation step based on that preview result,
- one explicit list of skill reuse vs skill creation decisions.
