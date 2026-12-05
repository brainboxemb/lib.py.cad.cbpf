"""Compact observed JSON-RPC exchange navigation for developer actions."""

import hashlib
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

_INLINE_BYTES = 2048


def write_trace_index(output: Path, trace: Path, target: Path) -> dict[str, Any]:
    """Index actual request/reply positions without copying large reply payloads."""
    data = trace.read_bytes()
    index = trace_index(json.loads(data))
    index["trace"] = trace.relative_to(output).as_posix()
    index["trace_sha256"] = hashlib.sha256(data).hexdigest()
    target.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return index


def trace_index(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Keep actual tool arguments and exact response locations, not success claims."""
    requests: dict[str, list[int]] = defaultdict(list)
    replies: dict[str, list[int]] = defaultdict(list)
    for position, row in enumerate(rows):
        for kind, positions in (("request", requests), ("response", replies)):
            message = row.get(kind)
            if isinstance(message, dict) and message.get("id") is not None:
                positions[json.dumps(message["id"])].append(position)

    exchanges = []
    for position, row in enumerate(rows):
        request = row.get("request")
        if not isinstance(request, dict) or request.get("method") != "tools/call":
            continue
        params = request.get("params", {})
        arguments = params.get("arguments", {})
        entry = {
            "request_index": position,
            "id": request.get("id"),
            "tool": params.get("name"),
            "command": arguments.get("command"),
        }
        encoded = json.dumps(arguments, ensure_ascii=False, separators=(",", ":"))
        entry["arguments_bytes"] = len(encoded.encode("utf-8"))
        if entry["arguments_bytes"] <= _INLINE_BYTES:
            entry["arguments"] = arguments
        key = json.dumps(request.get("id"))
        response = replies.get(key, [])
        if request.get("id") is None or len(requests[key]) != 1 or len(response) > 1:
            entry["reply"] = "ambiguous"
        elif not response or response[0] <= position:
            entry["reply"] = "missing"
        else:
            entry.update(_reply(rows[response[0]]["response"], response[0]))
        exchanges.append(entry)
    return {
        "schema": 1,
        "kind": "observed-wire-index",
        "index_base": 0,
        "note": "Reply presence is not geometric or qualification success.",
        "exchanges": exchanges,
    }


def _reply(message: dict[str, Any], position: int) -> dict[str, Any]:
    result = message.get("result")
    result = result if isinstance(result, dict) else {}
    content = result.get("content", [])
    content = content if isinstance(content, list) else []
    error = message.get("error")
    status = (
        "rpc_error"
        if error is not None
        else "tool_error"
        if result.get("isError") is True
        else "received"
    )
    entry = {
        "response_index": position,
        "reply": status,
        "content_types": [
            item.get("type") for item in content if isinstance(item, dict)
        ],
    }
    if status != "received":
        diagnostic = (
            json.dumps(error, ensure_ascii=False)
            if error is not None
            else "\n".join(
                str(item.get("text", ""))
                for item in content
                if isinstance(item, dict) and item.get("type") == "text"
            )
        )
        entry["error_preview"] = diagnostic.encode("utf-8")[:_INLINE_BYTES].decode(
            "utf-8", errors="ignore"
        )
    return entry
