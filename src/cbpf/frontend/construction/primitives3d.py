"""Convert solid constructor arguments into typed, unregistered IR."""

from cbpf.frontend.parameters import Scalar, dimension_value, round_dimension
from cbpf.ir import BoxIR, ConeIR, CylinderIR, Shape3DIR, SphereIR, TorusIR
from cbpf.shared.diagnostics import invalid_dimension
from cbpf.shared.geometry import Anchor, Axis, Vector


def box(
    length: Scalar,
    width: Scalar,
    height: Scalar,
    *,
    anchor: Anchor | str,
    name: str | None,
) -> Shape3DIR:
    """Prepare a rectangular solid with its authored anchor."""
    return Shape3DIR(
        BoxIR(dimension_value(length), dimension_value(width), dimension_value(height)),
        anchor=anchor,
        name=name,
    )


def cylinder(
    *,
    d: Scalar | None,
    r: Scalar | None,
    h: Scalar,
    axis: Axis | Vector | str,
    anchor: Anchor | str,
    name: str | None,
) -> Shape3DIR:
    """Prepare an oriented cylinder."""
    return Shape3DIR(
        CylinderIR(round_dimension(r, d), dimension_value(h), axis),
        anchor=anchor,
        name=name,
    )


def cone(
    *,
    d: Scalar | None,
    r: Scalar | None,
    h: Scalar,
    top_d: Scalar | None,
    top_r: Scalar | None,
    axis: Axis | Vector | str,
    anchor: Anchor | str,
    name: str | None,
) -> Shape3DIR:
    """Prepare a cone or frustum with its authored axis and anchor."""
    return Shape3DIR(
        ConeIR(
            round_dimension(r, d, label="base size"),
            dimension_value(h),
            round_dimension(top_r, top_d, allow_omitted=True, label="top size"),
            axis,
        ),
        anchor=anchor,
        name=name,
    )


def sphere(
    radius: Scalar | None,
    *,
    r: Scalar | None,
    d: Scalar | None,
    anchor: Anchor | str,
    name: str | None,
) -> Shape3DIR:
    """Resolve the legacy radius alias and prepare a sphere."""
    if radius is not None and r is not None:
        raise invalid_dimension("size", "only one of radius, r or d")
    size = round_dimension(radius if radius is not None else r, d, as_radius=True)
    return Shape3DIR(SphereIR(size), anchor=anchor, name=name)


def torus(
    *, major: Scalar, minor: Scalar, anchor: Anchor | str, name: str | None
) -> Shape3DIR:
    """Prepare a ring torus."""
    return Shape3DIR(
        TorusIR(dimension_value(major), dimension_value(minor)),
        anchor=anchor,
        name=name,
    )
