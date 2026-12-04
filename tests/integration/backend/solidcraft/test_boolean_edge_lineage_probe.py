"""Read-only native Boolean ancestry probe for #294; never merge this branch."""

import json
import math

import pytest

from forge.backend.solidcraft.edges import adjacent_faces


def test_native_join_transition_ancestry(native_case, native_session, native_query):
    """Observe two join-generated root edges and the survival of one after a lug.

    Given: A base, overlapping retaining lip and a later overlapping lug.
    When: Join both tools, inspect actual native adjacency, then fillet the
      inner vertical root using its observed edge index and save/reopen.
    Then: The exact root remains present, the analytic volumes agree, and
      retained evidence identifies whether the original faces survive.
    """
    output, command = native_case("boolean_edge_lineage_probe")
    query = native_query
    report = {}
    with native_session(output, command) as backend:
        _box(backend, query, "Base", (10, 20, 20), (-10, -10, 0))
        _box(backend, query, "Lip", (6, 3, 16), (-1, -5, 2))
        report["base"] = _topology(backend, query, "Base")
        report["lip"] = _topology(backend, query, "Lip")
        report["join"] = _join(backend, query, "Lip")
        report["after_lip"] = _topology(backend, query, "Base")
        _verify_body(backend, 4240)
        first = _root(report["after_lip"], -2)
        other = _root(report["after_lip"], -5)
        assert first["index"] != other["index"]

        _box(backend, query, "Lug", (2, 2.5, 10), (2, -3.5, 5))
        report["lug"] = _topology(backend, query, "Lug")
        report["second_join"] = _join(backend, query, "Lug")
        report["after_lug"] = _topology(backend, query, "Base")
        _verify_body(backend, 4260)
        final = _root(report["after_lug"], -2)
        report["root_before_lug"] = first
        report["other_root"] = other
        report["root_after_lug"] = final
        report["root_adjacency_before"] = _pair(report["after_lip"], first)
        report["root_adjacency_after"] = _pair(report["after_lug"], final)
        (output / "topology.json").write_text(json.dumps(report, indent=2))
        query(
            backend,
            "solid.fillet",
            {
                "body": "Base",
                "edges": [{"body": "Base", "index": final["index"]}],
                "radius": 0.8,
                "fit": "exact",
                "tangent_chain": False,
            },
        )
        volume = 4260 + (1 - math.pi / 4) * 0.8**2 * 16
        _verify_body(backend, volume)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_body(backend, volume)


def _box(backend, query, name, size, corner):
    query(
        backend,
        "solid.box",
        {
            "length": size[0],
            "width": size[1],
            "height": size[2],
            "corner": list(corner),
            "operation": "new",
            "body_name": name,
        },
    )


def _join(backend, query, tool):
    return query(
        backend,
        "solid.combine",
        {"target": "Base", "tools": [tool], "operation": "join", "keep_tools": False},
    )


def _topology(backend, query, name):
    return {
        "faces": query(backend, "model.faces", {"body": name})["faces"],
        "edges": query(backend, "model.edges", {"body": name})["edges"],
    }


def _root(topology, y):
    # Coordinate checks are the independent diagnostic oracle, not a proposed
    # public selector or an implementation of persistent lineage.
    start, end = (0, y, 2), (0, y, 18)
    (edge,) = [
        item
        for item in topology["edges"]
        if item["start"] is not None
        and item["end"] is not None
        and (
            (
                math.dist(item["start"], start) < 1e-6
                and math.dist(item["end"], end) < 1e-6
            )
            or (
                math.dist(item["start"], end) < 1e-6
                and math.dist(item["end"], start) < 1e-6
            )
        )
    ]
    assert edge["length"] == pytest.approx(16)
    return edge


def _pair(topology, edge):
    exact = {face["name"] for face in topology["faces"] if face["exact"]}
    pair = adjacent_faces(edge["name"], exact)
    assert pair is not None and len(pair) == 2
    return sorted(pair)


def _verify_body(backend, volume):
    (body,) = backend.measure()
    assert body.closed and body.name == "Base"
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
    assert body.minimum == pytest.approx((-10, -10, 0))
    assert body.maximum == pytest.approx((5, 10, 20))
