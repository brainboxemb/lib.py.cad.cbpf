"""Native second-backend feasibility only; no Forge adapter claim."""

import json
import math
import os
import subprocess
from pathlib import Path
from queue import Queue
from threading import Thread

import pytest

_IMAGE = (
    "ghcr.io/brainboxemb/cad-mitcad@sha256:"
    "c649ad2770ef25608a1bc5bf8fea2cfd29fa472ea16a34617eee4a57318c4d70"
)


def test_native_mitcad_box_fillet_hole_reopen():
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/mitcad_feasibility"
    output.mkdir(parents=True, exist_ok=True)
    subprocess.run(["docker", "pull", _IMAGE], check=True, timeout=180)
    with _Probe(output, "initial") as session:
        document = session.tool("document_create", {})["document"]
        for name, value in (("height_mm", 10), ("bore_mm", 6)):
            _command(
                session,
                document,
                {"cmd": "add_parameter", "name": name, "value": value, "unit": "mm"},
            )
        _command(
            session,
            document,
            {
                "cmd": "add_feature",
                "name": "Plate",
                "def": {
                    "type": "box",
                    "plane": "xy",
                    "corner": [-30, -20],
                    "length": 60,
                    "width": 40,
                    "height": "height_mm",
                    "symmetric": False,
                    "operation": "new_body",
                    "participants": [],
                },
            },
        )
        initial = _body(session, document, 10, 24000)
        body = initial["uid"]
        edges = _query(
            session, document, {"query": "edges", "body": body, "geometry": True}
        )
        vertical = [
            edge["name"]
            for edge in edges
            if edge.get("curve") == "line"
            and edge["start"][:2] == pytest.approx(edge["end"][:2])
            and abs(edge["start"][2] - edge["end"][2]) == pytest.approx(10)
        ]
        assert len(set(vertical)) == 4
        _command(
            session,
            document,
            {
                "cmd": "add_feature",
                "name": "Round corners",
                "def": {
                    "type": "fillet",
                    "body": body,
                    "edges": vertical,
                    "radius": 2,
                },
            },
        )
        area = 2400 - 4 * (4 - math.pi)
        _body(session, document, 10, area * 10, body)
        top = _query(
            session,
            document,
            {
                "query": "faces",
                "body": body,
                "surface": "plane",
                "normal": [0, 0, 1],
                "limit": 100,
                "geometry": True,
            },
        )
        assert top["total"] == len(top["faces"]) == 1
        names = top["faces"][0]["names"]
        assert names and all(isinstance(name, str) and name for name in names)
        native_face = min(names, key=lambda name: (len(name), name))
        _command(
            session,
            document,
            {
                "cmd": "add_feature",
                "name": "Mounting hole",
                "def": {
                    "type": "hole",
                    "placement": {
                        "type": "face",
                        "body": body,
                        "face": native_face,
                        "points": [[0, 0, 10]],
                    },
                    "diameter": "bore_mm",
                    "kind": {"type": "simple"},
                    "extent": {"type": "through_all"},
                },
            },
        )
        _body(session, document, 10, (area - math.pi * 9) * 10, body)
        session.tool(
            "document_save",
            {"document": document, "path": "plate.mitcad", "overwrite": True},
        )
        session.tool("document_close", {"document": document, "discard": False})
    assert (output / "plate.mitcad").is_file()

    with _Probe(output, "reopen") as session:
        document = session.tool("document_open", {"path": "plate.mitcad"})["document"]
        _body(session, document, 10, (area - math.pi * 9) * 10)
        _command(
            session,
            document,
            {"cmd": "set_parameter", "name": "height_mm", "value": 14},
        )
        _body(session, document, 14, (area - math.pi * 9) * 14)
        _command(
            session,
            document,
            {"cmd": "set_parameter", "name": "bore_mm", "value": 8},
        )
        _body(session, document, 14, (area - math.pi * 16) * 14)
        session.tool(
            "document_save",
            {"document": document, "path": "edited.mitcad", "overwrite": True},
        )
        session.tool("document_close", {"document": document, "discard": False})


def _command(session, document, command):
    response = session.tool(
        "model_command",
        {"document": document, "command": [command], "timeline": "none"},
    )
    assert response["applied"] is True
    assert not response.get("failed_features")
    return response


def _query(session, document, query):
    return session.tool("model_query", {"document": document, "query": query})[
        "result"
    ]


def _body(session, document, height, volume, uid=None):
    (body,) = _query(
        session, document, {"query": "bodies", "properties": True}
    )
    assert body["kind"] == "solid"
    assert body["uid"] and (uid is None or body["uid"] == uid)
    assert body["bbox"]["min"] == pytest.approx([-30, -20, 0], abs=1e-6)
    assert body["bbox"]["max"] == pytest.approx([30, 20, height], abs=1e-6)
    assert body["volume"] == pytest.approx(volume, rel=1e-6)
    return body


class _Probe:
    """Temporary test-only line protocol client with bounded waits and trace."""

    def __init__(self, output, label):
        self.output = output
        self.label = label
        self.trace = []
        self.next_id = 0
        self.lines = Queue()

    def __enter__(self):
        self.stderr = (self.output / (self.label + "-stderr.log")).open("w+")
        self.process = subprocess.Popen(
            [
                "docker",
                "run",
                "--rm",
                "-i",
                "--network",
                "none",
                "--user",
                f"{os.getuid()}:{os.getgid()}",
                "-e",
                "HOME=/tmp",
                "-v",
                f"{self.output}:{self.output}",
                _IMAGE,
                "mitcad-cli",
                "mcp",
                "--workspace",
                str(self.output),
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=self.stderr,
            text=True,
            encoding="utf-8",
        )
        Thread(target=self._read, daemon=True).start()
        try:
            result = self._request(
                "initialize",
                {
                    "protocolVersion": "2025-11-25",
                    "capabilities": {},
                    "clientInfo": {"name": "forge-dev-probe", "version": "1"},
                },
            )
            assert result["protocolVersion"] == "2025-11-25"
            self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *_):
        try:
            self.process.stdin.close()
            try:
                self.process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=15)
        finally:
            self.process.stdout.close()
            self.stderr.close()
            (self.output / (self.label + "-session.json")).write_text(
                json.dumps(self.trace, indent=2)
            )

    def tool(self, name, arguments):
        result = self._request("tools/call", {"name": name, "arguments": arguments})
        assert not result.get("isError"), result
        data = result["structuredContent"]
        assert isinstance(data, dict)
        return data

    def _read(self):
        try:
            for line in self.process.stdout:
                self.lines.put(line)
        finally:
            self.lines.put(None)

    def _send(self, request):
        self.trace.append({"request": request})
        self.process.stdin.write(json.dumps(request) + "\n")
        self.process.stdin.flush()

    def _request(self, method, params):
        self.next_id += 1
        self._send(
            {
                "jsonrpc": "2.0",
                "id": self.next_id,
                "method": method,
                "params": params,
            }
        )
        for _ in range(1025):
            line = self.lines.get(timeout=60)
            assert line is not None, "Mitcad closed before response"
            response = json.loads(line)
            self.trace.append({"response": response})
            assert response["jsonrpc"] == "2.0"
            if "id" not in response and "method" in response:
                continue
            assert response["id"] == self.next_id
            assert "error" not in response, response
            return response["result"]
        raise AssertionError("Too many notifications before native response")
