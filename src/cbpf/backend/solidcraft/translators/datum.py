"""Backend-owned exact-support planning for cardinal datum through cuts."""

import math
from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.sketch import SketchCreateCommand
from cbpf.backend.solidcraft.faces import NativeFace
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value, scale_scalar
from cbpf.ir.shape import (
    BooleanIR,
    Face,
    Reference,
    ScalarXYZ,
    Shape3DIR,
    Translation3DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces
from cbpf.shared.geometry.frame import Frame, dot, sub


@dataclass(frozen=True)
class CardinalDatumPlan:
    """Bounded authored frame plus the exact receiver topology to verify."""

    support: Face | None
    origin: ScalarXYZ
    sign: int
    attach_face: bool
    basis: Frame | None = None

    @property
    def frame(self) -> Frame:
        """Evaluate the initial frame only for independent native validation."""
        x, y, z = (scalar_value(value) for value in self.origin)
        if self.basis is not None:
            return self.basis.translated((x, y, z))
        return Frame((x, y, z), (1, 0, 0), (0, self.sign, 0), (0, 0, self.sign))

    def sketch_command(self, name: str) -> SketchCreateCommand:
        """Keep authored scalar dependencies in an explicit component plane."""
        frame = self.frame
        return SketchCreateCommand(
            name,
            {
                "origin": [native_scalar(value) for value in self.origin],
                "x_dir": list(frame.x),
                "y_dir": list(frame.y),
            },
            frame="component",
        )

    def validate_support(self, face: NativeFace) -> None:
        """Reject topology that does not certify the expected support plane."""
        frame = self.frame
        if (
            not face.exact
            or not math.isclose(dot(face.normal, frame.z), 1, abs_tol=1e-7)
            or abs(dot(sub(face.point, frame.point), frame.z)) > 1e-6
        ):
            raise _unsupported("Native face does not certify the authored datum.")

    def validate_frame(self, plane: object) -> None:
        """Check exact origin and axes before executing a through cut."""
        frame = self.frame
        if not isinstance(plane, dict):
            raise _unsupported("Native sketch frame unavailable.")
        for key, expected in (
            ("origin", frame.point),
            ("x_dir", frame.x),
            ("y_dir", frame.y),
        ):
            observed = plane.get(key)
            if (
                not isinstance(observed, list)
                or len(observed) != 3
                or not all(
                    isinstance(value, (int, float))
                    and math.isclose(value, target, rel_tol=0, abs_tol=1e-6)
                    for value, target in zip(observed, expected, strict=True)
                )
            ):
                raise _unsupported(f"Native sketch differs from authored datum: {key}.")


def plan_cardinal_datum(reference: Reference) -> CardinalDatumPlan:
    """Resolve a bounded Box datum without changing global Reference semantics."""
    if reference.name not in {"top", "bottom"}:
        raise _unsupported("Only Box-derived top and bottom are qualified candidates.")
    center, geometry = _box_center(reference.owner)
    sign = 1 if reference.name == "top" else -1
    x, y, z = center
    origin = (x, y, add_scalar(z, scale_scalar(geometry.height, sign / 2)))
    attach_face = all(not isinstance(v, ScalarIR) and v == 0 for v in (x, y))
    if not attach_face and not isinstance(native_scalar(geometry.height), str):
        raise _unsupported("Moved datum requires an authored symbolic thickness.")
    return CardinalDatumPlan(
        Face(reference.owner, Faces.TOP if sign == 1 else Faces.BOTTOM),
        origin,
        sign,
        attach_face,
    )


def plan_extrusion_datum(reference: Reference) -> CardinalDatumPlan:
    """Lower an authored extrusion datum, not a current observed topology pick."""
    origin, basis = reference.extrusion_datum()
    return CardinalDatumPlan(None, origin, 1, False, basis)


def _box_center(owner: Shape3DIR) -> tuple[ScalarXYZ, BoxIR]:
    geometry = owner.geometry
    if isinstance(geometry, BoxIR):
        return owner.primitive_center_coordinates(), geometry
    if isinstance(geometry, Translation3DIR):
        center, box = _box_center(geometry.source)
        x, y, z = center
        dx, dy, dz = geometry.displacement()
        px, py, pz = owner.position
        return (
            (
                add_scalar(add_scalar(x, dx), px),
                add_scalar(add_scalar(y, dy), py),
                add_scalar(add_scalar(z, dz), pz),
            ),
            box,
        )
    if isinstance(geometry, BooleanIR) and geometry.operation == "cut":
        if owner.position != (0, 0, 0):
            raise _unsupported("Shifted Boolean datum is not qualified.")
        return _box_center(geometry.left)
    raise _unsupported("Datum requires a Box, translation or Box-derived cut history.")


def _unsupported(message: str) -> ForgeError:
    return ForgeError(
        "DATUM_THROUGH_ALL_UNSUPPORTED",
        f"{message} Use an explicit Face if its local frame is intended.",
        "backend_translation",
    )
