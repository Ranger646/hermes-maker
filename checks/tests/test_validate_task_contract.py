import sys
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from checks.validate_task_contract import validate_task_dir  # noqa: E402


class ValidateTaskContractTests(unittest.TestCase):
    def make_task_dir(self, spec_overrides=None):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)

        task_dir = Path(temp_dir.name) / "task"
        (task_dir / "input").mkdir(parents=True)
        (task_dir / "spec").mkdir(parents=True)
        (task_dir / "output").mkdir(parents=True)

        (task_dir / "task.md").write_text("# Task\n", encoding="utf-8")
        (task_dir / "input" / "demo.csv").write_text("id,value\n1,42\n", encoding="utf-8")

        spec = {
            "task_id": "demo-task",
            "task_type": "data-check",
            "inputs": [
                {
                    "path": "input/demo.csv",
                    "type": "file",
                    "required": True,
                }
            ],
            "outputs": [
                {
                    "path": "output/report.md",
                    "type": "report",
                },
                {
                    "path": "output/preview/test_results.md",
                    "type": "preview",
                },
            ],
            "pipeline": [
                {
                    "step": "summarize",
                    "skill": "write-report",
                    "produces": ["output/report.md"],
                },
                {
                    "step": "preview",
                    "skill": "preview-with-sample-data",
                    "produces": ["output/preview/test_results.md"],
                }
            ],
            "constraints": ["do_not_modify_inputs"],
            "success_criteria": ["required_outputs_exist"],
            "clarifications_required": [],
            "requirement_confirmation": {
                "data_source": "demo_data",
                "preview_outputs": ["output/preview/test_results.md"],
            },
        }

        if spec_overrides:
            for key, value in spec_overrides.items():
                if value is None:
                    spec.pop(key, None)
                else:
                    spec[key] = value

        with (task_dir / "spec" / "task.yaml").open("w", encoding="utf-8") as handle:
            yaml.safe_dump(spec, handle, sort_keys=False)

        return task_dir

    def test_validate_accepts_empty_clarifications_required(self):
        task_dir = self.make_task_dir()

        errors = validate_task_dir(task_dir)

        self.assertEqual(errors, [])

    def test_validate_requires_requirement_confirmation_field(self):
        task_dir = self.make_task_dir({"requirement_confirmation": None})

        errors = validate_task_dir(task_dir)

        self.assertIn("Missing required field: requirement_confirmation", errors)

    def test_validate_requires_known_requirement_confirmation_data_source(self):
        task_dir = self.make_task_dir(
            {
                "requirement_confirmation": {
                    "data_source": "live_data",
                    "preview_outputs": ["output/preview/test_results.md"],
                }
            }
        )

        errors = validate_task_dir(task_dir)

        self.assertIn(
            "Field 'requirement_confirmation.data_source' must be one of: demo_data, synthetic_data.",
            errors,
        )

    def test_validate_requires_preview_outputs_to_be_non_empty_list(self):
        task_dir = self.make_task_dir(
            {
                "requirement_confirmation": {
                    "data_source": "synthetic_data",
                    "preview_outputs": [],
                }
            }
        )

        errors = validate_task_dir(task_dir)

        self.assertIn(
            "Field 'requirement_confirmation.preview_outputs' must be a non-empty list.",
            errors,
        )

    def test_validate_requires_preview_outputs_to_be_declared_outputs(self):
        task_dir = self.make_task_dir(
            {
                "requirement_confirmation": {
                    "data_source": "demo_data",
                    "preview_outputs": ["output/preview/missing.md"],
                }
            }
        )

        errors = validate_task_dir(task_dir)

        self.assertIn(
            "Requirement confirmation preview output 'output/preview/missing.md' must also appear in 'outputs'.",
            errors,
        )

    def test_validate_requires_clarifications_required_field(self):
        task_dir = self.make_task_dir({"clarifications_required": None})

        errors = validate_task_dir(task_dir)

        self.assertIn("Missing required field: clarifications_required", errors)

    def test_validate_requires_clarifications_required_to_be_a_list(self):
        task_dir = self.make_task_dir({"clarifications_required": "needs review"})

        errors = validate_task_dir(task_dir)

        self.assertIn("Field 'clarifications_required' must be a list.", errors)

    def test_validate_rejects_open_clarifications(self):
        task_dir = self.make_task_dir(
            {
                "clarifications_required": [
                    {
                        "question": "What does the status column mean?",
                        "source": "input/demo.csv.status",
                    }
                ]
            }
        )

        errors = validate_task_dir(task_dir)

        self.assertIn(
            "Field 'clarifications_required' must be empty before validation passes.",
            errors,
        )


if __name__ == "__main__":
    unittest.main()
