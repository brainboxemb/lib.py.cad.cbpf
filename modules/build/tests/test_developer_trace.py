"""Observed wire navigation retains identity and bounds inline payload size."""

import hashlib
import json

from forge_dev_tools.developer_trace import trace_index, write_trace_index


def test_index_observed_exchanges_without_copying_image(tmp_path):
    rows = [
        _request(1, "execute", {"command": "solid.box", "params": {"length": 40}}),
        {"response": {"id": 1, "result": {"content": [{"type": "text"}]}}},
        _request(2, "screenshot", {}),
        {
            "response": {
                "id": 2,
                "result": {"content": [{"type": "image", "data": "x" * 10000}]},
            }
        },
        _request(3, "execute", {"command": "broken"}),
        {"response": {"id": 3, "error": {"message": "invalid command"}}},
        _request(4, "execute", {"command": "large", "params": "y" * 3000}),
        _request(5, "execute", {"command": "one"}),
        _request(5, "execute", {"command": "two"}),
        {"response": {"id": 5, "result": {}}},
    ]
    source = tmp_path / "session.json"
    source.write_text(json.dumps(rows))
    target = tmp_path / "index.json"
    result = write_trace_index(tmp_path, source, target)
    box, image, failed, missing, first, second = result["exchanges"]
    assert box["command"] == "solid.box"
    assert box["response_index"] == 1
    assert box["arguments"]["params"] == {"length": 40}
    assert image["content_types"] == ["image"]
    assert "x" * 100 not in target.read_text()
    assert failed["reply"] == "rpc_error"
    assert "invalid command" in failed["error_preview"]
    assert missing["reply"] == "missing"
    assert "arguments" not in missing
    assert first["reply"] == second["reply"] == "ambiguous"
    assert result["trace_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()


def test_tool_error_and_out_of_order_reply():
    rows = [
        {"response": {"id": 1, "result": {}}},
        _request(1, "execute", {}),
        _request(2, "execute", {}),
        {
            "response": {
                "id": 2,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": "failed"}],
                },
            }
        },
    ]
    first, second = trace_index(rows)["exchanges"]
    assert first["reply"] == "missing"
    assert second["reply"] == "tool_error"
    assert second["error_preview"] == "failed"


def _request(identifier, tool, arguments):
    return {
        "request": {
            "id": identifier,
            "method": "tools/call",
            "params": {"name": tool, "arguments": arguments},
        }
    }
