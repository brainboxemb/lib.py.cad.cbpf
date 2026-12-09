"""Exact source-rounded seam loft versus independently authored retained arcs."""

import json
import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from cbpf import Box, Loft, Parameter, Plane, RoundedRectangle2D, Sketch, cadmath
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

FIXTURE = Path(__file__).parent / "fixtures" / "hub75_seam_sections.json"


@pytest.mark.verifies("VER-SC-LOFT-HUB75-SEAM", id="TEST-SC-LOFT-HUB75-SEAM")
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
            size = Parameter("mid_size_mm", 80)
            fit = Parameter("mid_fit_mm", 0.25)
            seam = Parameter("mid_seam_mm", 2.8)
            inset = Parameter("mid_inset_mm", 1.25)
            taper = Parameter("mid_taper_mm", 12.5)
            height = Parameter("mid_key_h_mm", 4)
            end_r = Parameter("mid_key_end_r_mm", 1)
            width = seam - 2 * fit
            tip_width = width - 2 * inset * (cadmath.min(height, taper) / taper)
            r0 = cadmath.min(end_r, width / 2 - 0.01)
            r1 = cadmath.min(end_r, tip_width / 2 - 0.01)
            with Sketch("Foot", plane=Plane.XZ, offset=0.05) as foot:
                RoundedRectangle2D(width, size, radius=r0)
            with Sketch("Tip", plane=Plane.XZ, offset=-height - 0.05) as tip:
                RoundedRectangle2D(tip_width, size, radius=r1)
            support = Box(120, 4, 120, name="Base").move(y=-2)
            model = support + Loft([foot, tip])
            result = forge.execute(ModelIR((model.to_ir(),)))
            sections = result.created_sketches
            assert len(sections) == 2
            commands = [c.to_dict() for c in backend.last_commands]
            lofts = [c["params"] for c in commands if c["command"] == "solid.loft"]
            assert len(lofts) == 1
            assert lofts[0]["targets"] == ["Base"]
            assert lofts[0]["operation"] == "join"
            assert not any(c["command"] == "solid.combine" for c in commands)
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
            # Research only: retain the original independent proof above.
            # Compare spacing on the same pair and two deliberately altered
            # seam profiles. No coarser sampling is an acceptance gate.
            _diagnostic_compare_spacing(backend, output, ref_body.name, comparison)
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


def _diagnostic_compare_spacing(backend, output, ref_name, baseline):
    results = [{"fit_mm": 0.25, "spacing_mm": 0.25, "comparison": baseline}]
    for fit_mm in (0.25, 0.31, 0.45, 0.25):
        changed = _query(
            backend,
            "parameters.change",
            {"name": "mid_fit_mm", "expression": fit_mm},
        )
        assert changed["errors"] == []
        for spacing_mm in (0.25, 0.5, 1.0):
            comparison = _query(
                backend,
                "inspect.compare",
                {
                    "a": "Base",
                    "b": ref_name,
                    "tolerance": 0.05,
                    "spacing": spacing_mm,
                    "measure_regions": False,
                },
            )
            results.append(
                {
                    "fit_mm": fit_mm,
                    "spacing_mm": spacing_mm,
                    "comparison": comparison,
                }
            )
    _write(output, "diagnostic-compare-spacing", results)
    assert results[-3]["comparison"]["identical"]

    # A local 0.4 mm diameter, 0.1 mm deep defect on the flat support.
    # Its ideal volume is below the existing 0.05 mm3 volume assertion.
    _query(
        backend,
        "solid.hole",
        {
            "targets": ["Base"],
            "position": [35, 0, 35],
            "direction": [0, -1, 0],
            "diameter": 0.4,
            "depth": 0.1,
        },
    )
    local = []
    for spacing_mm in (0.25, 0.5, 1.0):
        comparison = _query(
            backend,
            "inspect.compare",
            {
                "a": "Base",
                "b": ref_name,
                "tolerance": 0.05,
                "spacing": spacing_mm,
                "measure_regions": False,
            },
        )
        local.append({"spacing_mm": spacing_mm, "comparison": comparison})
    _write(output, "diagnostic-local-defect", local)
