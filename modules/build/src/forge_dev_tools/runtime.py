"""Prepare the pinned SolidCraft runtime only for backend tests."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from time import monotonic

from forge_dev_tools.layout import runtime_config, runtime_digest_matches


def main() -> None:
    """Pull and verify the configured immutable runtime image."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    prepare(args.step, args.output, cache=args.cache)


def prepare(step: Path, output: Path, *, cache: Path | None = None) -> None:
    """Verify the runtime and retain per-step evidence, reusing a job-local pull."""
    config = runtime_config(step)["solidcraft"]
    image = config["image"]
    expected = config["version"]
    candidate = (
        "ghcr.io/brainboxemb/cad-solidcraft:sha-a273b85@"
        "sha256:61820bca8379eaa5ad18879507a1e0df821bc94a4e1a55d83982ea6c3099e9e1"
    )
    if not image.startswith("ghcr.io/brainboxemb/cad-solidcraft:v") and image != candidate:
        raise ValueError("An immutable released SolidCraft image is required")
    entry = (
        cache / (hashlib.sha256(image.encode("utf-8")).hexdigest() + ".json")
        if cache is not None
        else None
    )
    if entry is not None and entry.is_file():
        evidence = json.loads(entry.read_text(encoding="utf-8"))
        if evidence["image"] != image:
            raise RuntimeError("Runtime cache image mismatch")
        print(f"Reusing prepared runtime {image}")
    else:
        evidence = _inspect(image)
    version = evidence["cli_version"]
    if version != f"solidcraft-cli {expected}":
        raise RuntimeError(f"Expected SolidCraft {expected}, observed {version}")
    if not runtime_digest_matches(config, evidence):
        raise RuntimeError(
            "Observed SolidCraft runtime digest differs from configuration"
        )
    content = json.dumps(evidence, indent=2) + "\n"
    if entry is not None and not entry.exists():
        entry.write_text(content, encoding="utf-8")
    (output / "runtime.json").write_text(content, encoding="utf-8")
    print(version)


def _inspect(image: str) -> dict[str, object]:
    started = monotonic()
    subprocess.run(["docker", "pull", image], check=True)
    print(f"Docker image pull: {monotonic() - started:.3f} s", flush=True)
    started = monotonic()
    metadata = json.loads(
        subprocess.check_output(["docker", "image", "inspect", image], text=True)
    )[0]
    image_id = metadata["Id"]
    print(f"Docker image inspection: {monotonic() - started:.3f} s", flush=True)
    started = monotonic()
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
    print(f"SolidCraft CLI version probe: {monotonic() - started:.3f} s", flush=True)
    return {
        "image": image,
        "image_id": image_id,
        "repo_digests": metadata["RepoDigests"],
        "cli_version": version,
    }


if __name__ == "__main__":
    main()
