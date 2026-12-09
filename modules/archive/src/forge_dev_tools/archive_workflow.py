"""GitHub archive entry point with explicit current-policy recovery."""

import argparse
import os
import re
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path


def main() -> None:
    """Resolve immutable inputs, fetch ancestry or append the accepted snapshot."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("identity")
    for name in ("fetch", "archive"):
        command = commands.add_parser(name)
        command.add_argument("repo", type=Path)
    args = parser.parse_args()
    if args.command == "identity":
        source, evidence = resolve_identity(os.environ)
        _output(source=source, evidence=evidence)
    elif args.command == "fetch":
        fetch_ancestry(args.repo)
    else:
        archive_checkout(
            args.repo,
            os.environ["SOURCE"],
            os.environ["EVIDENCE"],
            recovery=os.environ.get("MODE") == "archive",
        )


def resolve_identity(env: Mapping[str, str]) -> tuple[str, str]:
    """Select and validate exact recovery or automatic publication inputs."""
    prefix = "MANUAL" if env["MODE"] == "archive" else "AUTO"
    source, evidence = env[f"{prefix}_SOURCE"], env[f"{prefix}_EVIDENCE"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", value) for value in (source, evidence)):
        raise ValueError("Archive requires exact source and evidence SHAs")
    return source, evidence


def fetch_ancestry(repo: Path) -> None:
    """Fetch only the three required archive ancestry refs without tags/blobs."""
    subprocess.run(
        [
            "git",
            "fetch",
            "--unshallow",
            "--no-tags",
            "--filter=blob:none",
            "origin",
            "+refs/heads/dev:refs/remotes/origin/dev",
            "+refs/heads/build/dev:refs/remotes/origin/build/dev",
            "+refs/heads/archive/steps:refs/remotes/origin/archive/steps",
        ],
        cwd=repo,
        check=True,
    )


def archive_checkout(
    repo: Path, source: str, evidence: str, *, recovery: bool = False
) -> None:
    """Archive the exact source; explicit modern recovery uses current policy."""
    if not all(re.fullmatch(r"[0-9a-f]{40}", value) for value in (source, evidence)):
        raise ValueError("Archive requires exact source and evidence SHAs")
    repo = repo.resolve()
    if _git(repo, "rev-parse", "HEAD") != source:
        raise ValueError("Archive checkout differs from accepted source")
    modern = (repo / "modules/archive").is_dir()
    trusted_recovery = modern and recovery
    modules = (
        Path(__file__).resolve().parents[3] if trusted_recovery else repo / "modules"
    )
    roots = (
        (modules / "common/src", modules / "archive/src")
        if modern
        else (repo / "tools/src",)
    )
    python_options = ["-P"] if trusted_recovery else []
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(map(str, roots))}
    _git(repo, "config", "user.name", "github-actions[bot]")
    _git(
        repo,
        "config",
        "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com",
    )
    if trusted_recovery:
        subprocess.run(
            [
                sys.executable,
                "-I",
                str(modules / "common/src/forge_dev_tools/source_setup.py"),
                str(modules / "common"),
                str(modules / "archive"),
            ],
            cwd=modules.parent,
            env=env,
            stdout=sys.stderr,
            check=True,
        )
    elif (repo / "modules/common").is_dir():
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "./modules/common"],
            cwd=repo,
            env=env,
            stdout=sys.stderr,
            check=True,
        )
    marker = repo / "step.txt"
    if marker.is_file():
        step = marker.read_text(encoding="utf-8").strip()
    else:
        step = subprocess.check_output(
            [
                sys.executable,
                *python_options,
                "-c",
                "from pathlib import Path; from forge_dev_tools.layout import "
                "step_name; print(step_name(Path.cwd()))",
            ],
            cwd=repo,
            env=env,
            text=True,
        ).strip()
    if not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid archive step")
    prior = _git(repo, "ls-remote", "--refs", "origin", f"refs/tags/snapshot/{step}")
    subprocess.run(
        [
            sys.executable,
            *python_options,
            "-m",
            "forge_dev_tools.archive",
            "archive",
            "--source",
            source,
            "--evidence",
            evidence,
        ],
        cwd=repo,
        env=env,
        check=True,
    )
    if not prior:
        # S136 recovery inserts the two actual historical closures before S136.
        first = "step0134" if recovery and step == "step0136" else step
        _output(new_step=first)


def _output(**values: str) -> None:
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        for name, value in values.items():
            output.write(f"{name}={value}\n")


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


if __name__ == "__main__":
    main()
