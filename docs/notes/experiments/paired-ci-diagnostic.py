"""Temporary paired native command timing diagnostic; never a merge gate."""

import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

import yaml


REVISIONS = {
    "S123": "f87b889c14fe8f98e5a66ba80aebcc3498168190",
    "S124": "be7e40e2573c721c8b01c52f374de479cc5ca1d0",
}


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None


def cpu_sample():
    paths = (
        "/proc/stat",
        "/proc/loadavg",
        "/proc/pressure/cpu",
        "/proc/pressure/io",
        "/proc/pressure/memory",
        "/sys/fs/cgroup/cpu.max",
        "/sys/fs/cgroup/cpu.stat",
        "/sys/fs/cgroup/cpuset.cpus.effective",
    )
    cgroup = read("/proc/self/cgroup") or ""
    scope = next(
        (line[3:] for line in cgroup.splitlines() if line.startswith("0::")),
        "",
    )
    service = Path("/sys/fs/cgroup") / scope.lstrip("/")
    return {
        "monotonic": time.monotonic(),
        "service_cgroup": {
            name: read(service / name)
            for name in ("cpu.max", "cpu.stat", "cpuset.cpus.effective")
        },
        "affinity": sorted(os.sched_getaffinity(0)),
        "files": {path: read(path) for path in paths},
    }


def monitor(stop, output):
    with output.open("w") as stream:
        while not stop.is_set():
            stream.write(json.dumps(cpu_sample()) + "\n")
            stream.flush()
            stop.wait(1)


def main():
    root = Path.cwd()
    output = root / "build" / "paired-diagnostic"
    output.mkdir(parents=True, exist_ok=False)
    work = Path(os.environ["RUNNER_TEMP"]) / "forge-paired"
    work.mkdir(exist_ok=False)
    env = dict(os.environ)
    env.pop("FORGE_REUSE_CANDIDATE", None)
    env.pop("GITHUB_STEP_SUMMARY", None)
    env["GITHUB_EVENT_NAME"] = "workflow_dispatch"
    env["FORGE_NATIVE_WORKERS"] = "4"
    env["FORGE_NATIVE_BATCH_MODE"] = "batch"
    # Inject only diagnostic instrumentation; never publish this evidence.
    env["PYTHONPATH"] = str(Path(__file__).resolve().parent)
    env["PYTEST_PLUGINS"] = "ci_native_timing"
    # Same host installation and pre-pulled immutable runtime for all samples.
    image = yaml.safe_load((root / "runtime.yml").read_text())["image"]
    run("docker", "pull", image)
    (output / "host.json").write_text(json.dumps({
        "revisions": REVISIONS,
        "order": ["S123", "S124"],
        "cpuinfo": read("/proc/cpuinfo"),
        "cgroup": read("/proc/self/cgroup"),
        "cpu": cpu_sample(),
        "image": image,
        "image_inspect": subprocess.check_output(
            ["docker", "image", "inspect", image], text=True
        ),
        "host_packages": subprocess.check_output(
            ["python", "-m", "pip", "freeze"], text=True
        ),
    }, indent=2))
    run("git", "fetch", "--no-tags", "--depth=1", "origin", *REVISIONS.values())
    samples = []
    for index, label in enumerate(("S123", "S124"), 1):
        sha = REVISIONS[label]
        name = f"{index}-{label}"
        checkout = work / name
        destination = output / name
        destination.mkdir()
        run("git", "worktree", "add", "--detach", str(checkout), sha)
        timing = destination / "timing"
        timing.mkdir()
        sample_env = {
            **env, "GITHUB_SHA": sha, "FORGE_TIMING_DIR": str(timing)
        }
        if subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=checkout, text=True
        ).strip():
            raise RuntimeError("Dirty diagnostic source")
        pin = yaml.safe_load((checkout / "runtime.yml").read_text())["image"]
        if pin != image:
            raise RuntimeError("Different runtime pins")
        stop = threading.Event()
        sampler = threading.Thread(
            target=monitor, args=(stop, destination / "cpu.jsonl")
        )
        sampler.start()
        started = time.monotonic()
        result = None
        try:
            print(f"Paired diagnostic {name}: {sha}", flush=True)
            result = subprocess.run(
                ["python", "-m", "forge_dev_tools", "--branch", "dev",
                 "--focus", "--step", f"step0{label[1:]}",
                 "--layer", "backend", "--run-strategy", "continue-on-error"],
                cwd=checkout, env=sample_env, check=False,
            )
        finally:
            elapsed = time.monotonic() - started
            stop.set()
            sampler.join()
            samples.append({
                "sample": name, "source": sha, "seconds": elapsed,
                "returncode": result.returncode if result is not None else None,
            })
            (output / "samples.json").write_text(json.dumps(samples, indent=2))
            if (checkout / "build").is_dir():
                # Keep exact raw evidence, not the incidental setuptools build/lib.
                for path in (checkout / "build").glob("step*"):
                    shutil.move(str(path), destination / path.name)
                summary = checkout / "build" / "summary.json"
                if summary.is_file():
                    shutil.copyfile(summary, destination / "summary.json")
            run("git", "worktree", "remove", "--force", str(checkout))
        if result.returncode:
            raise RuntimeError(f"Failed paired sample {name}; comparison invalid")
    print(json.dumps(samples, indent=2), flush=True)


if __name__ == "__main__":
    main()
