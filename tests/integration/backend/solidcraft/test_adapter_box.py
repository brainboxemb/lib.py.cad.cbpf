"""Measure a rectangular solid created from neutral BoxIR."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR


@pytest.mark.verifies("VER-BOX-NATIVE-GEOMETRY", id="TEST-BOX-NATIVE-GEOMETRY")
def test_adapter_box_geometry(native_backend, native_query):
    """Measure a centered rectangular solid and its six planar faces.

    Given: A centered BoxIR, 60 x 40 x 10 mm.
    When: The SolidCraft adapter executes the model.
    Then: One closed body has volume 24000 mm³, the stated bounds
          and six planar faces at the corresponding face centers.
    """
    model = ModelIR((Shape3DIR(BoxIR(60, 40, 10)),))
    result = native_backend.execute(model)
    (body,) = native_backend.measure()

    assert not result.simulated
    assert result.created_bodies == (body.name,)
    assert body.closed
    assert body.volume_mm3 == pytest.approx(60 * 40 * 10)
    assert body.minimum == pytest.approx((-30, -20, -5))
    assert body.maximum == pytest.approx((30, 20, 5))

    faces = native_query(native_backend, "model.faces", {"body": body.name})["faces"]
    assert len(faces) == 6
    expected = (
        ((-1, 0, 0), (-30, 0, 0), 400),
        ((1, 0, 0), (30, 0, 0), 400),
        ((0, -1, 0), (0, -20, 0), 600),
        ((0, 1, 0), (0, 20, 0), 600),
        ((0, 0, -1), (0, 0, -5), 2400),
        ((0, 0, 1), (0, 0, 5), 2400),
    )
    for normal, centroid, area in expected:
        (face,) = [
            face for face in faces if face["plane_normal"] == pytest.approx(normal)
        ]
        assert face["centroid"] == pytest.approx(centroid)
        assert face["area"] == pytest.approx(area)
