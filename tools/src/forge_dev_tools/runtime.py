"""Prepare the pinned native backend runtime only for backend tests."""

import argparse
import json
import subprocess
from pathlib import Path

import yaml


def main() -> None:
    """Pull and verify the configured immutable runtime image."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    prepare(args.step, args.output)


def prepare(step: Path, output: Path) -> None:
    """Record the actual image identity and verify the CLI version."""
    config = yaml.safe_load((step / "runtime.yml").read_text(encoding="utf-8"))
    image = config["image"]
    expected = config["solidcraft_version"]
    if not image.startswith("ghcr.io/brainboxemb/cad-solidcraft:v"):
        raise ValueError("An immutable released SolidCraft image is required")
    subprocess.run(["docker", "pull", image], check=True)
    metadata = json.loads(
        subprocess.check_output(["docker", "image", "inspect", image], text=True)
    )[0]
    image_id = metadata["Id"]
    version = subprocess.check_output(
        [
            "docker",
            "run",
            "--rm",
            "--network",
            "none",
            image_id,
            "solidcraft-cli",
            "--version",
        ],
        text=True,
    ).strip()
    if version != f"solidcraft-cli {expected}":
        raise RuntimeError(f"Expected SolidCraft {expected}, observed {version}")
    (output / "runtime.json").write_text(
        json.dumps(
            {
                "image": image,
                "image_id": image_id,
                "repo_digests": metadata["RepoDigests"],
                "cli_version": version,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(version)


if __name__ == "__main__":
    main()
