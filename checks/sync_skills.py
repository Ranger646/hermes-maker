from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


AGENT_TARGETS = (".agent/skills", ".codex/skills", ".trae/skills")


def _discover_canonical_skills(skills_root: Path) -> list[Path]:
    if not skills_root.exists():
        return []

    skill_dirs: list[Path] = []
    for child in sorted(skills_root.iterdir(), key=lambda path: path.name):
        if child.is_dir() and (child / "SKILL.md").exists():
            skill_dirs.append(child)
    return skill_dirs


def sync_skills(repo_root: str | Path) -> dict[str, object]:
    repo_root = Path(repo_root)
    skills_root = repo_root / "skills"
    canonical_skills = _discover_canonical_skills(skills_root)

    summary: dict[str, object] = {
        "created_targets": [],
        "copied_skills": {},
        "skipped_skills": {},
    }

    for target in AGENT_TARGETS:
        target_root = repo_root / target
        copied: list[str] = []
        skipped: list[str] = []

        if not target_root.exists():
            target_root.mkdir(parents=True, exist_ok=True)
            summary["created_targets"].append(target)

        for skill_dir in canonical_skills:
            destination = target_root / skill_dir.name
            if destination.exists():
                skipped.append(skill_dir.name)
                continue

            shutil.copytree(skill_dir, destination)
            copied.append(skill_dir.name)

        summary["copied_skills"][target] = copied
        summary["skipped_skills"][target] = skipped

    return summary


def _build_parser():
    parser = argparse.ArgumentParser(
        description="Sync canonical project skills into agent-local hidden directories."
    )
    parser.add_argument(
        "repo_root",
        nargs="?",
        default=".",
        help="Path to the bootstrap repository root. Defaults to the current directory.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    repo_root = Path(args.repo_root).resolve()
    summary = sync_skills(repo_root)

    print(f"Canonical skills synced from: {repo_root / 'skills'}")
    if summary["created_targets"]:
        print("Created target directories:")
        for target in summary["created_targets"]:
            print(f"- {target}")

    print("Per-target results:")
    for target in AGENT_TARGETS:
        copied = summary["copied_skills"][target]
        skipped = summary["skipped_skills"][target]
        print(f"- {target}: copied={len(copied)}, skipped={len(skipped)}")
        if copied:
            print(f"  copied: {', '.join(copied)}")
        if skipped:
            print(f"  skipped: {', '.join(skipped)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
