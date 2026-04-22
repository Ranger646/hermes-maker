# Checks

This directory contains lightweight validation helpers for the template repository.

## Available Checks

### Skill Sync

Command:

```powershell
python checks/sync_skills.py .
```

What it does:

- treats `skills/` as the canonical source directory,
- creates `.codex/skills/`, `.agent/skills/`, and `.trae/skills/` if needed,
- copies every canonical skill into those directories,
- skips a skill if the same name already exists in the target directory.

### Bootstrap Repo Validator

Command:

```powershell
python checks/validate_bootstrap_repo.py validate .
```

What it verifies:

- root bootstrap files exist,
- required template files exist,
- required bootstrap skill folders exist,
- the repository still looks like a usable init repo.

### Task Contract Validator

Command:

```powershell
python checks/validate_task_contract.py validate projects/<project_slug>
```

What it verifies:

- `task.md` exists,
- `spec/task.yaml` exists and parses,
- required fields exist,
- input files declared in `task.yaml` exist,
- pipeline step names are unique,
- every declared output is produced by at least one pipeline step,
- `success_criteria` is a non-empty list.

The validator is intentionally minimal so the template repository stays portable.
