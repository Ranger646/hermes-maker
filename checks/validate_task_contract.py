from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml


REQUIRED_FIELDS = (
    "task_id",
    "task_type",
    "inputs",
    "outputs",
    "pipeline",
    "constraints",
    "success_criteria",
    "clarifications_required",
    "requirement_confirmation",
)


def _is_non_empty_list(value):
    return isinstance(value, list) and len(value) > 0


def _load_spec(spec_path: Path):
    try:
        with spec_path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle)
    except yaml.YAMLError as exc:
        return None, [f"Unable to parse spec/task.yaml: {exc}"]

    if not isinstance(data, dict):
        return None, ["spec/task.yaml must contain a top-level mapping."]

    return data, []


def validate_task_dir(task_dir: str | Path) -> list[str]:
    task_dir = Path(task_dir)
    errors: list[str] = []

    if not task_dir.exists():
        return [f"Task directory does not exist: {task_dir}"]

    task_md = task_dir / "task.md"
    if not task_md.exists():
        errors.append("Missing required file: task.md")

    spec_path = task_dir / "spec" / "task.yaml"
    if not spec_path.exists():
        errors.append("Missing required file: spec/task.yaml")
        return errors

    spec, spec_errors = _load_spec(spec_path)
    errors.extend(spec_errors)
    if spec is None:
        return errors

    for field in REQUIRED_FIELDS:
        if field not in spec:
            errors.append(f"Missing required field: {field}")

    inputs = spec.get("inputs", [])
    outputs = spec.get("outputs", [])
    pipeline = spec.get("pipeline", [])
    success_criteria = spec.get("success_criteria", [])
    clarifications_required = spec.get("clarifications_required", [])
    requirement_confirmation = spec.get("requirement_confirmation")

    if "inputs" in spec and not _is_non_empty_list(inputs):
        errors.append("Field 'inputs' must be a non-empty list.")
    if "outputs" in spec and not _is_non_empty_list(outputs):
        errors.append("Field 'outputs' must be a non-empty list.")
    if "pipeline" in spec and not _is_non_empty_list(pipeline):
        errors.append("Field 'pipeline' must be a non-empty list.")
    if "constraints" in spec and not isinstance(spec["constraints"], list):
        errors.append("Field 'constraints' must be a list.")
    if "success_criteria" in spec and not _is_non_empty_list(success_criteria):
        errors.append("Field 'success_criteria' must be a non-empty list.")
    if "clarifications_required" in spec and not isinstance(clarifications_required, list):
        errors.append("Field 'clarifications_required' must be a list.")
    if "requirement_confirmation" in spec and not isinstance(requirement_confirmation, dict):
        errors.append("Field 'requirement_confirmation' must be a mapping.")

    for index, item in enumerate(inputs):
        if not isinstance(item, dict):
            errors.append(f"Input entry {index} must be a mapping.")
            continue
        input_path = item.get("path")
        if not input_path:
            errors.append(f"Input entry {index} is missing 'path'.")
            continue
        if not (task_dir / input_path).exists():
            errors.append(f"Input path '{input_path}' does not exist.")

    output_paths: list[str] = []
    for index, item in enumerate(outputs):
        if not isinstance(item, dict):
            errors.append(f"Output entry {index} must be a mapping.")
            continue
        output_path = item.get("path")
        if not output_path:
            errors.append(f"Output entry {index} is missing 'path'.")
            continue
        output_paths.append(output_path)

    produced_paths: set[str] = set()
    seen_steps: set[str] = set()
    for index, step in enumerate(pipeline):
        if not isinstance(step, dict):
            errors.append(f"Pipeline entry {index} must be a mapping.")
            continue

        step_name = step.get("step")
        skill_name = step.get("skill")
        produces = step.get("produces", [])

        if not step_name:
            errors.append(f"Pipeline entry {index} is missing 'step'.")
        elif step_name in seen_steps:
            errors.append(f"Pipeline step '{step_name}' is declared more than once.")
        else:
            seen_steps.add(step_name)

        if not skill_name:
            errors.append(f"Pipeline step '{step_name or index}' is missing 'skill'.")

        if not isinstance(produces, list):
            errors.append(f"Pipeline step '{step_name or index}' field 'produces' must be a list.")
            continue

        for produced in produces:
            produced_paths.add(produced)

    for output_path in output_paths:
        if output_path not in produced_paths:
            errors.append(
                f"Output path '{output_path}' is not produced by any pipeline step."
            )

    if isinstance(requirement_confirmation, dict):
        data_source = requirement_confirmation.get("data_source")
        preview_outputs = requirement_confirmation.get("preview_outputs")

        if data_source not in {"demo_data", "synthetic_data"}:
            errors.append(
                "Field 'requirement_confirmation.data_source' must be one of: demo_data, synthetic_data."
            )

        if not _is_non_empty_list(preview_outputs):
            errors.append(
                "Field 'requirement_confirmation.preview_outputs' must be a non-empty list."
            )
        else:
            for index, preview_output in enumerate(preview_outputs):
                if not isinstance(preview_output, str) or not preview_output:
                    errors.append(
                        f"Requirement confirmation preview output entry {index} must be a non-empty string."
                    )
                    continue
                if preview_output not in output_paths:
                    errors.append(
                        f"Requirement confirmation preview output '{preview_output}' must also appear in 'outputs'."
                    )

    if isinstance(clarifications_required, list):
        for index, item in enumerate(clarifications_required):
            if not isinstance(item, dict):
                errors.append(
                    f"Clarification entry {index} in 'clarifications_required' must be a mapping."
                )
                continue

            question = item.get("question")
            if not isinstance(question, str) or not question.strip():
                errors.append(
                    f"Clarification entry {index} in 'clarifications_required' is missing 'question'."
                )

            source = item.get("source")
            if source is not None and not isinstance(source, str):
                errors.append(
                    f"Clarification entry {index} field 'source' must be a string when present."
                )

            blocking = item.get("blocking")
            if blocking is not None and not isinstance(blocking, bool):
                errors.append(
                    f"Clarification entry {index} field 'blocking' must be a boolean when present."
                )

        if clarifications_required:
            errors.append(
                "Field 'clarifications_required' must be empty before validation passes."
            )

    return errors


def _build_parser():
    parser = argparse.ArgumentParser(description="Validate task package contracts.")
    subparsers = parser.add_subparsers(dest="command")

    validate_parser = subparsers.add_parser("validate", help="Validate a task directory.")
    validate_parser.add_argument("task_dir", help="Path to the task directory.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "validate":
        errors = validate_task_dir(args.task_dir)
        if errors:
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print(f"Task contract is valid: {args.task_dir}")
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
