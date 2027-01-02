"""Read and present measured qualification evidence without running checks."""

import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from forge_dev_tools.selection import LAYERS


def write_job_summary(
    summary: dict[str, Any], *, reuse: dict[str, Any] | None = None
) -> None:
    """Print and append the qualification summary, including reuse provenance."""
    lines = [f"## Forge {summary['mode']}: {summary['result']}"]
    if reuse is not None:
        if "accepted_source_sha" in reuse:
            lines.extend(
                [
                    f"Adopted qualification from run {reuse['run_id']}.",
                    f"Original execution: {reuse['execution_source_sha']}",
                    f"Accepted source: {reuse['accepted_source_sha']}",
                ]
            )
        else:
            lines.append(f"Reused exact qualification from run {reuse['run_id']}.")
        lines.extend(
            [
                f"Validation duration: {reuse['validation_seconds']:.1f} seconds",
                "No tests re-executed. The results and check timings below "
                "describe the original execution.",
            ]
        )
    duration_label = "Original execution duration" if reuse is not None else "Duration"
    lines.extend(
        [
            f"Strategy: {summary['run_strategy']} ({summary['strategy_source']})",
            f"{duration_label}: {summary['duration_seconds']:.1f} seconds",
        ]
    )
    if summary["mode"] == "qualification" and summary.get("scope") == "active-step":
        seconds = summary["duration_seconds"]
        budget = 120.0
        if seconds > budget:
            assessment = f"runner alone exceeds budget by {seconds - budget:.1f} s"
        else:
            assessment = "runner duration alone cannot establish workflow compliance"
        lines.append(
            f"Full PR workflow budget: {budget:.0f} s (CR 0296); {assessment}."
        )
    lines.extend(
        [
            "",
            "| Step | Static | Unit | Integration | Docs | Backend | Result |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for step in summary["steps"]:
        values = [
            step["step"],
            *(step["layer_status"].get(layer, "not_applicable") for layer in LAYERS),
            step["result"],
        ]
        lines.append("| " + " | ".join(values) + " |")
    for step in summary["steps"]:
        if "docs_scope" in step:
            lines.extend(
                [
                    "",
                    f"{step['step']} docs: {step['docs_scope']}; "
                    f"historical contracts: {step['contract_scope']}",
                ]
            )
        if checks := step.get("checks"):
            lines.extend(
                [
                    "",
                    f"### {step['step']} checks",
                    "",
                    "| Check | Layer | Status | Seconds | Prerequisites | Execution |",
                    "| --- | --- | --- | ---: | --- | --- |",
                ]
            )
            for name, result in checks.items():
                spec = step.get("check_plan", {}).get(name, {})
                needs = ", ".join(spec.get("needs", [])) or "—"
                execution = "Overlap eligible" if spec.get("overlap") else "Foreground"
                lines.append(
                    f"| {name} | {spec.get('layer', '—')} | {result['status']} | "
                    f"{result['duration_seconds']:.1f} | {needs} | {execution} |"
                )
        if rows := step.get("slowest_tests"):
            lines.extend(
                [
                    "",
                    f"### {step['step']} slowest measured test cases",
                    "",
                    "JUnit case durations include fixture time; "
                    "do not sum them as runner wall time.",
                    "",
                    "| Report | Test case | Seconds |",
                    "| --- | --- | ---: |",
                ]
            )
            for row in rows:
                name = row["test"].replace("\\", "\\\\").replace("|", r"\|")
                name = name.replace("\r", " ").replace("\n", " ")
                lines.append(
                    f"| {row['layer']} | {name} | {row['duration_seconds']:.2f} |"
                )
            lines.append("")
        if plan := step.get("model_collections"):
            lines.append(
                f"Requested: {plan['requested']}; effective: {plan['effective']}; "
                f"risk: {plan['escalation'] or plan['reason']}"
            )
        if step.get("source_feedback"):
            lines.append("Source feedback uses the prepared tooling interpreter.")
        if step.get("separate_modules"):
            lines.append("Product result only; package checks are recorded separately.")
        elif step.get("aggregate_tooling") is False:
            lines.append(
                "Aggregate tooling deferred; affected modules run independently."
            )
        if execution := step.get("native_execution_plan"):
            lines.append(
                f"CAD test execution plan: {execution['workers']} workers; "
                f"{execution['reason']}"
            )
        if batch := step.get("native_batch"):
            lines.extend(
                [
                    "",
                    f"{step['step']} CAD runtime mode: {batch['mode']}; "
                    f"{batch['batch_container_starts']} batch containers, "
                    f"{batch['observed_cli_launches']} observed CLI launches, "
                    f"{batch['duration_seconds']:.1f}s batch elapsed time.",
                ]
            )
    text = "\n".join(lines) + "\n"
    print(text, end="", flush=True)
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(path).open("a", encoding="utf-8") as stream:
            stream.write(text)


def slowest_tests(output: Path) -> list[dict[str, Any]]:
    """Read measured testcase durations, retaining the slowest twenty."""
    rows: list[dict[str, Any]] = []
    for path in sorted((output / "tests").glob("*.xml")):
        if path.name == "coverage.xml":
            continue
        try:
            tests = ET.parse(path).iter("testcase")
        except ET.ParseError:
            continue
        for test in tests:
            rows.append(
                {
                    "layer": path.stem,
                    "test": f"{test.get('classname')}::{test.get('name')}",
                    "duration_seconds": float(test.get("time", "0")),
                }
            )
    return sorted(rows, key=lambda row: row["duration_seconds"], reverse=True)[:20]


def native_batch_summary(output: Path) -> dict[str, Any]:
    """Expose measured native process/container costs without copying raw records."""
    path = output / "runtime-batch.json"
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {
        key: data[key]
        for key in (
            "mode",
            "batch_container_starts",
            "container_start_seconds",
            "observed_cli_launches",
            "completed_cli_launches_by_role",
            "completed_cli_seconds",
            "isolated_session_container_starts",
            "duration_seconds",
        )
    }


def installed_dependencies(output: Path) -> list[str]:
    """Read the retained installed dependency list, excluding the command header."""
    path = output / "logs/versions.log"
    if not path.is_file():
        return []
    return path.read_text(encoding="utf-8", errors="replace").splitlines()[1:]
