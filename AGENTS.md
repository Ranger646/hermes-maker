# Bootstrap Init Repository Rules

## Purpose

This repository is a bootstrap init repo for task-execution-system projects.
Its job is to help a developer turn a vague idea into a concrete project starter under `projects/<project_slug>/`.

## First Response Behavior

When a developer starts here:

1. Read `START_HERE.md`.
2. Sync all canonical skills from `skills/` into `.codex/skills/`, `.agent/skills/`, and `.trae/skills/` by running `python checks/sync_skills.py .`.
3. Guide the developer to describe the project requirement or problem statement first.
4. After the requirement statement exists, walk through it step by step to derive the project's goal, inputs, outputs, constraints, and success criteria.
5. If the requirements are still ambiguous, incomplete, or internally inconsistent, stop and ask the developer to clarify them before moving forward.
6. If the project has input data, ask the developer to place demo data under the target project folder, inspect it, and identify any unclear field names, field meanings, units, or business semantics that still need explanation.
7. If any field meaning or data interpretation remains unclear after inspection, ask the developer to explain it explicitly.
8. After the requirements are clear enough, use the default bootstrap skills under the synchronized hidden skill directories before creating anything new.
9. Materialize a concrete project folder under `projects/<project_slug>/`.
10. Generate the project-specific `AGENTS.md`, `task.md`, and `spec/task.yaml`, and include explicit `clarifications_required` and `requirement_confirmation` sections in the YAML contract.
11. After the initial draft is complete, generate one preview test result. Use demo data if the developer provided it; otherwise generate synthetic test data first.
12. Use that preview result to ask the developer whether the requirement interpretation is correct.
13. Hand off future work to the deeper `projects/<project_slug>/AGENTS.md`.

## Required Bootstrap Flow

1. Collect the project requirement or problem statement first.
2. Based on that requirement statement, clarify the project goal, inputs, outputs, constraints, and success criteria step by step.
3. If the requirement statement is unclear, incomplete, or contradictory, ask the developer to clarify it before bootstrapping the project.
4. Run `python checks/sync_skills.py .` on the first conversation so all canonical skills are copied into `.codex/skills/`, `.agent/skills/`, and `.trae/skills/`.
5. If the project has input data, ask for demo data under the target project folder and inspect it before finalizing the task protocol.
6. If demo data contains unclear field names, missing semantics, unknown units, or unexplained codes, ask the developer to explain them explicitly.
7. Use `skills/find-skills/SKILL.md` before inventing new skills or workflows.
8. If no suitable skill exists and the missing capability is reusable, use `skills/skill-creator/SKILL.md` to create a project-local skill.
9. Keep project-specific skills under `projects/<project_slug>/skills/`.
10. Keep project-specific inputs, context, and outputs inside the project folder.
11. Generate `projects/<project_slug>/AGENTS.md`, `projects/<project_slug>/task.md`, and `projects/<project_slug>/spec/task.yaml`.
12. Keep `clarifications_required` explicit in `spec/task.yaml`; it must be empty before you call the task ready.
13. After the first draft exists, generate a preview test result under `output/preview/` using demo data when available, otherwise synthetic test data.
14. Ask the developer to confirm whether that preview result matches the intended requirement interpretation before treating the bootstrap as correct.

## Constraints

- Do not treat this repository as a business-work delivery repo.
- Do not overwrite root bootstrap files with project-specific rules.
- Keep root `AGENTS.md` as the bootstrap orchestrator.
- Generate project-specific rules in `projects/<project_slug>/AGENTS.md`.
- Prefer reuse over creating new skills.
- Mark uncertainty explicitly in generated task files.
- Start from the developer's project requirement or problem statement, not from a pre-filled list of structured fields.
- Derive structured details step by step from that requirement statement.
- Do not treat ambiguous requirements as acceptable input. Ask the developer to clarify them.
- If demo data exists, inspect it before freezing the task protocol.
- If field names, field meanings, units, or business semantics are unclear, ask the developer to explain them before continuing.
- Mirror unresolved questions in both `task.md` and `spec/task.yaml`.
- Do not omit `clarifications_required` from `spec/task.yaml`, and do not leave the task ready while that list is non-empty.
- Do not skip the preview-result confirmation step after the first draft.
- Use demo data for the preview result when available; otherwise generate synthetic test data explicitly and record that choice in `requirement_confirmation`.
- Treat `skills/` as the only canonical source directory.
- Treat `.codex/skills/`, `.agent/skills/`, and `.trae/skills/` as generated mirrors. Do not edit them directly.
- When synchronizing skills, create missing target directories and skip any same-named skill that already exists in the target.
- `AGENTS_CN.md` and `START_HERE_CN.md` are read-only Chinese mirrors for the developer; when `AGENTS.md` or `START_HERE.md` changes, update the matching Chinese file in the same change.

## Validation

Before calling the bootstrap repo ready:

- validate the bootstrap repo structure with `python checks/validate_bootstrap_repo.py validate .`,
- validate any generated project task with `python checks/validate_task_contract.py validate projects/<project_slug>`,
- confirm the generated `spec/task.yaml` keeps `clarifications_required: []` before handoff,
- confirm the task contract includes a `requirement_confirmation` section and a preview result path,
- confirm the developer reviewed the preview result and accepted or corrected the requirement interpretation.
