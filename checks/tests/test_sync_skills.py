import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from checks.sync_skills import AGENT_TARGETS, sync_skills  # noqa: E402


class SyncSkillsTests(unittest.TestCase):
    def make_repo(self):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)

        repo_dir = Path(temp_dir.name) / "repo"
        skills_dir = repo_dir / "skills"
        skills_dir.mkdir(parents=True)

        for name in ("find-skills", "skill-creator", "build-task-protocol"):
            skill_dir = skills_dir / name
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(f"# {name}\n", encoding="utf-8")
            (skill_dir / "meta.txt").write_text(f"meta-{name}\n", encoding="utf-8")

        # This directory should not be copied because it is not a skill.
        (skills_dir / "notes").mkdir()
        (skills_dir / "notes" / "README.md").write_text("not a skill\n", encoding="utf-8")

        return repo_dir

    def test_sync_creates_all_agent_skill_directories_and_copies_skills(self):
        repo_dir = self.make_repo()

        summary = sync_skills(repo_dir)

        self.assertEqual(summary["created_targets"], sorted(AGENT_TARGETS))
        self.assertEqual(summary["copied_skills"][".codex/skills"], ["build-task-protocol", "find-skills", "skill-creator"])

        for target in AGENT_TARGETS:
            target_root = repo_dir / target
            self.assertTrue(target_root.is_dir())
            for skill_name in ("find-skills", "skill-creator", "build-task-protocol"):
                self.assertTrue((target_root / skill_name / "SKILL.md").exists())
            self.assertFalse((target_root / "notes").exists())

    def test_sync_skips_existing_same_named_skill(self):
        repo_dir = self.make_repo()
        existing_target = repo_dir / ".codex" / "skills" / "find-skills"
        existing_target.mkdir(parents=True)
        (existing_target / "SKILL.md").write_text("existing\n", encoding="utf-8")

        summary = sync_skills(repo_dir)

        self.assertIn("find-skills", summary["skipped_skills"][".codex/skills"])
        self.assertEqual((existing_target / "SKILL.md").read_text(encoding="utf-8"), "existing\n")


if __name__ == "__main__":
    unittest.main()
