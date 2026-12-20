"""Trusted workflow operations around the existing merge policy."""

import argparse
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from forge_dev_merge_policy.merge import exact_sha, repository_text, request, require_ref


@dataclass(frozen=True)
class Dispatch:
    """One explicitly allowed workflow request."""

    workflow: str
    ref: str
    inputs: dict[str, str]
    summary: str = ""


def main() -> None:
    """Execute a trusted workflow operation without importing accepted source."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "operation", choices=("merged", "qualification", "parse-dispatch")
    )
    operation = parser.parse_args().operation
    repository = os.environ["GITHUB_REPOSITORY"]
    if operation == "merged":
        revision = merged_revision(repository, int(os.environ["PR"]))
        if revision is not None:
            ref, sha, synchronized_dev = revision
            _write_outputs(
                ref=ref, sha=sha, synchronized_dev=str(synchronized_dev).lower()
            )
    elif operation == "qualification":
        dispatch_qualification(
            repository,
            Path(os.environ["ACCEPTED_SOURCE"]),
            os.environ["TARGET"],
            os.environ["EXPECTED"],
            os.environ.get("ADOPTION_ARTIFACT_ID", ""),
            synchronized_dev=os.environ["SYNCHRONIZED_DEV"] == "true",
        )
    else:
        try:
            event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
            command = parse_dispatch_event(
                repository,
                os.environ["GITHUB_ACTOR"],
                os.environ["GITHUB_EVENT_NAME"],
                event,
            )
        except (KeyError, ValueError) as error:
            print(f"::error::{error}")
            raise SystemExit(2) from error
        _write_outputs(
            workflow=command.workflow,
            ref=command.ref,
            inputs=json.dumps(command.inputs, separators=(",", ":")),
            summary=command.summary,
        )


def merged_revision(repository: str, number: int) -> tuple[str, str, bool] | None:
    """Return the exact accepted revision and whether DEV was synchronized."""
    pr = request(repository, f"pulls/{number}")
    if pr["merged"] is not True:
        raise ValueError("PR has not been merged")
    ref = pr["base"]["ref"]
    sha = pr["merge_commit_sha"]
    if not isinstance(sha, str) or not sha:
        raise ValueError("Missing merged revision")
    if ref not in {"main", "dev"}:
        print(f"No permanent qualification for {ref}")
        return None
    exact_sha(sha)
    require_ref(repository, ref, sha)
    return ref, sha, ref == "main" and pr["head"]["ref"] == "dev"


def dispatch_qualification(
    repository: str,
    source: Path,
    target: str,
    expected: str,
    adoption_id: str,
    *,
    synchronized_dev: bool = False,
) -> None:
    """Dispatch software qualification for the accepted and synchronized lanes."""
    exact_sha(expected)
    if target not in {"main", "dev"} or (synchronized_dev and target != "main"):
        raise ValueError("Invalid permanent qualification lane")
    actual = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=source, text=True
    ).strip()
    if actual != expected:
        raise ValueError("Accepted source checkout differs from merged revision")
    paths = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-only", "-z", "HEAD^1", "HEAD"],
        cwd=source,
    ).split(b"\0")
    ci = source / ".github/workflows/ci.yml"
    supports_integration = ci.is_file() and bool(
        re.search(rb"(?m)^      integration_source:", ci.read_bytes())
        and b"Resolved follow-up enabled" in ci.read_bytes()
    )
    software = any(path and not path.endswith(b".md") for path in paths)
    if not software and not supports_integration:
        print("Markdown-only or empty merge; no software qualification.")
        return
    require_ref(repository, target, expected)
    base_command = ["gh", "workflow", "run", "ci.yml", "--repo", repository]
    options = ["-f", "mode=qualification"]
    if supports_integration:
        options.extend(("-f", f"integration_source={expected}"))
    command = [*base_command, "--ref", target, *options]
    if (
        software
        and target == "dev"
        and re.fullmatch(r"[1-9][0-9]*", adoption_id)
        and ci.is_file()
        and re.search(rb"(?m)^      adoption_artifact_id:", ci.read_bytes())
    ):
        result = subprocess.run(
            [*command, "-f", f"adoption_artifact_id={adoption_id}"], check=False
        )
        if result.returncode == 0:
            return
        print(
            "::warning::Optional adoption dispatch unavailable; running fresh qualification."
        )
    subprocess.run(command, check=True)
    if synchronized_dev:
        # The owner merge uses GITHUB_TOKEN to fast-forward DEV. That update
        # does not trigger a push workflow, so request qualification explicitly.
        require_ref(repository, "dev", expected)
        subprocess.run(
            [*base_command, "--ref", "dev", *options],
            check=True,
        )


def parse_dispatch_event(
    repository: str, actor: str, event_name: str, event: dict[str, Any]
) -> Dispatch:
    """Authorize only the repository owner's new non-PR issue command."""
    if (
        event_name != "issue_comment"
        or event["action"] != "created"
        or actor != repository.split("/", 1)[0]
        or event["comment"]["user"]["login"] != actor
        or event["issue"].get("pull_request")
    ):
        raise ValueError("Only the repository owner may issue a non-PR command")
    command = parse_owner_request(event["comment"]["body"])
    if command.inputs.get("mode") == "archive":
        return archive_receiver(repository, command)
    return command


def archive_receiver(repository: str, command: Dispatch) -> Dispatch:
    """Choose the recovery receiver from the accepted DEV workflow contract."""
    sha = exact_sha(request(repository, "git/ref/heads/dev")["object"]["sha"])
    ci = repository_text(repository, ".github/workflows/ci.yml", sha)
    if re.search(r"(?m)^  archive-accepted:", ci):
        require_ref(repository, "dev", sha)
        return command
    archive = repository_text(repository, ".github/workflows/archive.yml", sha)
    if not re.search(r"(?m)^  archive-accepted:", archive):
        raise ValueError("No accepted archive receiver")
    require_ref(repository, "dev", sha)
    return Dispatch("archive.yml", "dev", command.inputs, command.summary)


def parse_owner_request(body: str) -> Dispatch:
    """Parse exact maintenance, history and build commands."""
    if match := re.fullmatch(r"/history bootstrap (main|dev)", body):
        return Dispatch(
            "history.yml",
            "main",
            {"mode": "bootstrap", "lane": match[1]},
            "History index bootstrap requested.",
        )
    if match := re.fullmatch(r"/history append (main|dev) (step[0-9]{4})", body):
        return Dispatch(
            "history.yml",
            "main",
            {"mode": "append", "lane": match[1], "step": match[2]},
            "Single accepted history step requested.",
        )
    if match := re.fullmatch(r"/history current (main|dev)", body):
        return Dispatch(
            "pages.yml",
            "main",
            {"lane": match[1]},
            "Current Pages publication requested.",
        )
    if body.startswith("/history"):
        raise ValueError(
            "Use /history bootstrap main|dev, /history append main|dev stepXXXX, "
            "or /history current main|dev."
        )
    if body == "/maintenance contracts all":
        return Dispatch(
            "maintenance.yml",
            "main",
            {"operation": "contracts"},
            "Explicit legacy API corpus validation requested.",
        )
    if match := re.fullmatch(
        r"/maintenance (verify|qualify|publish) (all|step[0-9]{4})", body
    ):
        return Dispatch(
            "maintenance.yml",
            "main",
            {"operation": match[1], "step": match[2]},
            "Explicit historical maintenance requested.",
        )
    if match := re.fullmatch(r"/build dev archive ([0-9a-f]{40}) ([0-9a-f]{40})", body):
        return Dispatch(
            "ci.yml",
            "dev",
            {"mode": "archive", "source_sha": match[1], "evidence_sha": match[2]},
            "Explicit archive recovery requested for immutable source and evidence.",
        )
    if match := re.fullmatch(r"/build (main|dev) qualification", body):
        return Dispatch(
            "ci.yml",
            match[1],
            {"mode": "qualification"},
            f"Explicit {match[1]} qualification requested.",
        )
    if body in {"/build dev all-steps", "/build main all-steps"}:
        return Dispatch(
            "maintenance.yml", "main", {"operation": "qualify", "step": "all"}
        )
    raise ValueError(
        "Unsupported request. Use /build main|dev qualification, "
        "/build main|dev all-steps, /build dev archive <source-sha> <evidence-sha>, "
        "/maintenance verify|qualify|publish all|stepXXXX or /maintenance contracts all."
    )


def _write_outputs(**values: str) -> None:
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        for name, value in values.items():
            output.write(f"{name}={value}\n")


if __name__ == "__main__":
    main()
