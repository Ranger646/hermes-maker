---
name: build-task-protocol
description: Convert a developer's project description into a concrete task protocol. Use when bootstrapping a new project to create or refine the project-specific AGENTS.md, task.md, spec/task.yaml, and execution order.
---

# Build Task Protocol

Use this skill to turn a rough project idea into a project folder that another agent can execute.

## Workflow

1. Capture the developer's project requirement or problem statement first.
2. Based on that requirement statement, derive the project goal, inputs, outputs, constraints, and success criteria step by step.
3. If the requirement statement is ambiguous, incomplete, contradictory, or underspecified, ask the developer to clarify it before freezing the protocol.
4. If the project has input data, ask the developer to place demo data under the target project folder and inspect it.
5. If demo data has unclear field names, unknown units, unexplained codes, or ambiguous business semantics, ask the developer to explain them before continuing.
6. Create or refine:
   - `projects/<project_slug>/AGENTS.md`
   - `projects/<project_slug>/task.md`
   - `projects/<project_slug>/spec/task.yaml`
   - a preview-result path under `output/preview/`
7. Ensure the YAML file contains:
   - `task_id`,
   - `task_type`,
   - `inputs`,
   - `outputs`,
   - `pipeline`,
   - `constraints`,
   - `success_criteria`,
   - `clarifications_required`,
   - `requirement_confirmation`.
8. Keep prose intent in `task.md` and machine-readable execution details in `task.yaml`.
9. Mirror unresolved questions in `task.md` and `clarifications_required`.
10. After the first draft is complete, generate a preview result using demo data if available; otherwise generate synthetic test data and use that.
11. Use the preview result to ask the developer whether the interpreted requirement is correct.
12. Do not leave `clarifications_required` non-empty when the task is ready for validation or execution.
13. Make the project-specific `AGENTS.md` the handoff point for future sessions.

## Rules

- Do not leave required fields implicit.
- Keep paths local to the project folder.
- Prefer short, explicit pipeline steps.
- Mark uncertainty explicitly instead of guessing.
- Do not freeze a task protocol while requirement meaning is still unclear.
- If demo data exists, inspect it before finalizing the protocol.
- Record any unresolved field or semantic questions in both `task.md` and `clarifications_required`.
- Encode how requirement confirmation will happen in `requirement_confirmation`.
