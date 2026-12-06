"""Source-only collaboration without a native runtime."""

from cbpf import RectTube


def test_rect_tube_constructs_ir():
    """Verify the public helper returns shell intent without CAD.

    Given: Literal rectangular tube dimensions.
    When: The frontend creates neutral IR.
    Then: The top-level geometry is a ShellIR.
    """
    from cbpf.ir import ShellIR

    assert isinstance(RectTube(80, 50, 2, 30).to_ir().geometry, ShellIR)
