from __future__ import annotations

import argparse
import sys
from pathlib import Path


REQUIRED_FILES = (
    "AGENTS.md",
    "AGENTS_CN.md",
    "START_HERE.md",
    "START_HERE_CN.md",
    "README.md",
    "checks/sync_skills.py",
    "templates/project_AGENTS.md.template",
    "templates/task.md.template",
    "templates/task.yaml.template",
    "skills/find-skills/SKILL.md",
    "skills/skill-creator/SKILL.md",
)


def validate_bootstrap_repo(repo_dir: str | Path) -> list[str]:
    repo_dir = Path(repo_dir)
    errors: list[str] = []

    if not repo_dir.exists():
        return [f"Repository directory does not exist: {repo_dir}"]

    for relative_path in REQUIRED_FILES:
        if not (repo_dir / relative_path).exists():
            errors.append(f"Missing required file: {relative_path}")

    return errors


def _build_parser():
    parser = argparse.ArgumentParser(description="Validate bootstrap init repository structure.")
    subparsers = parser.add_subparsers(dest="command")

    validate_parser = subparsers.add_parser("validate", help="Validate a bootstrap repository.")
    validate_parser.add_argument("repo_dir", help="Path to the bootstrap repository.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "validate":
        errors = validate_bootstrap_repo(args.repo_dir)
        if errors:
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print(f"Bootstrap repository is valid: {args.repo_dir}")
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
