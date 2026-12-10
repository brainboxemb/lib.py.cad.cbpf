"""Extract a real native preview from the already fetched qualified Git input."""

import hashlib
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path


def main(public: Path, output: Path, repository: str, lane: str = "dev") -> None:
    """Bind the browser fixture to one rendered example and exact PNG blob."""
    allowed = re.compile(
        r"https://raw\.githubusercontent\.com/" + re.escape(repository)
        + r"/([a-f0-9]{40})/((?:current/)?step[0-9]{4}/examples/[a-zA-Z0-9_/-]+/preview\.png)"
    )
    if lane not in {"main", "dev"}:
        raise ValueError("Invalid workspace preview lane")
    workspace = public / ("workspace" if lane == "main" else "dev/workspace")
    candidates = []
    for path in sorted(workspace.glob("*/index.html")):
        reader = _Example()
        reader.feed(path.read_text(encoding="utf-8"))
        match = allowed.fullmatch(reader.preview)
        if match and reader.has_ver and reader.has_spec:
            candidates.append((reader.authored_intent, path.stat().st_size, path, match))
    assert candidates, "No rendered example with a pinned preview and linked SPEC and VER"
    _, _, example, match = max(candidates, key=lambda item: (item[0], item[1], item[2]))
    revision, source_path = match.groups()
    assert ".." not in source_path.split("/")
    preview = subprocess.check_output(["git", "show", f"{revision}:{source_path}"])
    assert preview.startswith(b"\x89PNG\r\n\x1a\n"), "Expected the original native PNG"
    output.mkdir(parents=True, exist_ok=True)
    (output / "preview.png").write_bytes(preview)
    manifest = {
        "example": example.parent.relative_to(public).as_posix() + "/",
        "preview_url": match.group(0),
        "preview_sha256": hashlib.sha256(preview).hexdigest(),
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Workspace browser fixture: {manifest['example']} / {revision}:{source_path}")


class _Example(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.preview = ""
        self.has_ver = False
        self.has_spec = False
        self.authored_intent = False

    def handle_starttag(self, tag, attrs) -> None:
        values = dict(attrs)
        if tag == "img" and (values.get("alt") or "").startswith("Native preview of "):
            self.preview = values.get("src") or ""
        self.has_ver |= bool(values.get("data-example-verification"))
        self.has_spec |= (values.get("data-workspace-record") or "").startswith("SPEC-")
        self.authored_intent |= values.get("data-example-intent") == "authored-usage"


if __name__ == "__main__":
    main(
        Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3],
        sys.argv[4] if len(sys.argv) > 4 else "dev",
    )
