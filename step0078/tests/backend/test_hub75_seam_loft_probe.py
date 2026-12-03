"""Exact source-rounded seam loft versus independently authored retained arcs."""

import json
import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

FIXTURE = Path(__file__).parent / "fixtures" / "hub75_seam_sections.json"


def test_hub75_exact_seam_loft_and_saved_edits():
    output, command = _runtime("native_hub75_seam_loft")
    fixture = json.loads(FIXTURE.read_text())
    assert fixture["source_blob"] == "a33efc1531e6e14116bd667f584ff9bb5659c0a7"
    reference = output / "retained-source.step"
    # Independent reference, direct replay of retained numeric lines/arcs at
    # Medium. The candidate below uses native rounded rectangles and symbols.
    ref = Forge()
    ref_backend = SolidCraftBackend(command, workspace=output)
    ref.configure_backend(ref_backend)
    with ref:
        try:
            _support(ref)
            sections = [_source_section(ref_backend, s) for s in fixture["sections"]]
            _loft(ref_backend, sections)
            (observed,) = ref.measure()
            assert observed.closed
            _query(
                ref_backend,
                "file.export_step",
                {"path": str(reference.resolve()), "bodies": ["Base"]},
            )
            assert reference.is_file()
        finally:
            _write(output, "source-session", ref_backend.trace)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            _support(forge)
            for name, value in (
                ("mid_size_mm", 80),
                ("mid_fit_mm", 0.25),
                ("mid_seam_mm", 2.8),
                ("mid_inset_mm", 1.25),
                ("mid_taper_mm", 12.5),
                ("mid_key_h_mm", 4),
                ("mid_key_end_r_mm", 1),
                ("mid_key_w_mm", "mid_seam_mm-2*mid_fit_mm"),
                (
                    "mid_key_tip_mm",
                    "mid_key_w_mm-2*mid_inset_mm*min(mid_key_h_mm,mid_taper_mm)/mid_taper_mm",
                ),
                ("mid_key_r0_mm", "min(mid_key_end_r_mm,mid_key_w_mm/2-0.01 mm)"),
                ("mid_key_r1_mm", "min(mid_key_end_r_mm,mid_key_tip_mm/2-0.01 mm)"),
            ):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": "mm"},
                )
            sections = [
                _rounded_section(
                    backend, "Foot", -0.05, "mid_key_w_mm", "mid_key_r0_mm"
                ),
                _rounded_section(
                    backend,
                    "Tip",
                    "mid_key_h_mm+0.05 mm",
                    "mid_key_tip_mm",
                    "mid_key_r1_mm",
                ),
            ]
            _loft(backend, sections)
            identities = _verify(forge, backend, sections, 80, 0.25, 4)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
            imported = _query(
                backend,
                "file.insert_step",
                {"path": str(reference.resolve()), "name": "Reference", "link": False},
            )
            _write(output, "source-import", imported)
            (ref_body,) = [b for b in forge.measure() if b.name != "Base"]
            comparison = _query(
                backend,
                "inspect.compare",
                {
                    "a": "Base",
                    "b": ref_body.name,
                    "tolerance": 0.05,
                    "spacing": 0.25,
                    "measure_regions": False,
                },
            )
            _write(output, "source-comparison", comparison)
            assert comparison["identical"]
            assert comparison["deviation"]["max_mm"] <= 0.05
            assert abs(comparison["difference"]["volume_mm3"]) <= 0.05
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            values = [80, 0.25, 4]
            assert _verify(fresh, reopened, sections, *values) == identities
            for index, name, value in (
                (0, "mid_size_mm", 60),
                (0, "mid_size_mm", 100),
                (1, "mid_fit_mm", 0.3),
                (2, "mid_key_h_mm", 5),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                values[index] = value
                assert _verify(fresh, reopened, sections, *values) == identities
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _support(forge):
    support = Box(120, 4, 120, name="Base").move(y=-2)
    forge.execute(ModelIR((support.to_ir(),)))


def _plane(backend, name, y):
    return _query(
        backend,
        "sketch.create",
        {
            "name": name,
            "plane": {
                "origin": [0, y, 0],
                "x_dir": [1, 0, 0],
                "y_dir": [0, 0, 1],
            },
            "frame": "component",
        },
    )["sketch"]


def _source_section(backend, section):
    sketch = _plane(backend, f"Source {section['source_feature']}", section["y"])
    for edge in section["edges"]:
        if "through" in edge:
            _query(backend, "sketch.arc.three_point", {**edge, "connect": True})
        else:
            _query(backend, "sketch.line", {"points": [edge["start"], edge["end"]]})
    assert _query(backend, "sketch.finish", {})["profiles"] == 1
    return sketch


def _rounded_section(backend, name, y, width, radius):
    sketch = _plane(backend, name, y)
    _query(
        backend,
        "sketch.rectangle.rounded",
        {
            "p0": [f"-{width}/2", "-mid_size_mm/2"],
            "p1": [f"{width}/2", "mid_size_mm/2"],
            "radius": radius,
        },
    )
    assert _query(backend, "sketch.finish", {})["profiles"] == 1
    return sketch


def _loft(backend, sections):
    response = _query(
        backend,
        "solid.loft",
        {
            "sections": [{"sketch": section} for section in sections],
            "operation": "join",
            "targets": ["Base"],
            "name": "Source seam guide",
        },
    )
    assert response["changed_bodies"] == ["Base"]
    assert type(response["feature"]) is int


def _verify(forge, backend, sections, size, fit, height):
    (body,) = forge.measure()
    assert body.closed and body.name == "Base"
    assert body.minimum == pytest.approx((-60, -4, -60))
    assert body.maximum == pytest.approx((60, height + 0.05, 60))
    width = 2.8 - 2 * fit
    tip = width - 2 * 1.25 * min(height, 12.5) / 12.5
    radii = [min(1, width / 2 - 0.01), min(1, tip / 2 - 0.01)]
    identities = []
    for section, w, radius, y in zip(
        sections, (width, tip), radii, (-0.05, height + 0.05), strict=True
    ):
        observed = _query(backend, "sketch.inspect", {"sketch": section})
        assert observed["world_plane"]["origin"] == pytest.approx((0, y, 0))
        curves = [c for c in observed["curves"] if not c.get("construction")]
        assert len(curves) == 8
        arcs = [c for c in curves if c["type"] == "arc"]
        assert len(arcs) == 4
        assert all(c["radius"] == pytest.approx(radius) for c in arcs)
        (profile,) = observed["profiles"]
        assert profile["area_mm2"] == pytest.approx(
            size * w - (4 - math.pi) * radius**2, abs=1e-5, rel=0
        )
        identities.append({c["id"] for c in curves})
    return identities


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
