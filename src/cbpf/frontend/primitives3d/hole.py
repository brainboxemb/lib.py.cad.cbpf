"""Target-dependent native drilling intent, independent of any backend."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Literal

from cbpf.frontend.authoring import require_owned, track_owned
from cbpf.frontend.operations import Application
from cbpf.frontend.parameters import Scalar, dimension_value, round_dimension
from cbpf.frontend.transformations.rotation import rotation_arguments
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, coordinate
from cbpf.ir.dimensions import positive_scalar_dimension
from cbpf.ir.operations.history import Relation
from cbpf.ir.primitives3d.hole import (
    CounterboreIR,
    CountersinkIR,
    Depth,
    HoleIR,
    HoleThreadIR,
    validate_tip_angle,
)
from cbpf.ir.scalar import add_scalar, scalar_value, scale_scalar
from cbpf.ir.shape import Face, Reference, Shape3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Axis, Faces, Vector
from cbpf.shared.geometry.frame import XYZ
from cbpf.shared.geometry.rotation import Matrix3, rotation_matrix


@dataclass(frozen=True, init=False)
class Hole:
    """Describe a drilled hole without creating an independent solid."""

    diameter: ScalarValue | None
    depth: ScalarValue | Depth
    direction: XYZ | None
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None
    tip_angle_deg: ScalarValue | None

    def __init__(
        self,
        *,
        d: Scalar | None = None,
        r: Scalar | None = None,
        depth: Scalar | None = None,
        through_all: bool | None = None,
        direction: Axis | Vector | None = None,
        tip_angle_deg: Scalar | None = None,
    ) -> None:
        """Create a through-all or blind hole.

        Args:
            d: Positive diameter in mm; alternative to r.
            r: Positive radius in mm; alternative to d.
            depth: Positive blind cylindrical depth in mm, excluding the tip.
            tip_angle_deg: Optional included drill point angle in degrees.
            through_all: True for through-all; omit both extent arguments for through-all.
            direction: Optional drilling direction; otherwise resolve at execution.
        """
        _initialize(
            self,
            round_dimension(r, d),
            depth,
            through_all,
            direction,
            None,
            tip_angle_deg,
        )

    def at(self, x: Scalar, y: Scalar, z: Scalar) -> PlacedHole:
        """Set the actual entry point in owner coordinates.

        Args:
            x: Entry X in mm.
            y: Entry Y in mm.
            z: Entry Z in mm.

        Returns:
            A placed operation that can be applied to a receiver using +.
        """
        placed = PlacedHole(
            self,
            (dimension_value(x), dimension_value(y), dimension_value(z)),
            self.direction,
        )
        track_owned(placed._identity)
        return placed

    def on(
        self, target: Face | Reference, *, x: Scalar = 0, y: Scalar = 0
    ) -> PlacedHole:
        """Place one hole in an exact receiver's attached face sketch.

        Args:
            target: Actual planar face or a cardinal support datum.
            x: Face-local X offset in mm.
            y: Face-local Y offset in mm.

        Returns:
            A placed operation bound to the receiver snapshot.
        """
        if isinstance(target, Reference):
            try:
                selector = Faces(target.name)
            except ValueError as error:
                raise ForgeError(
                    "INVALID_HOLE",
                    "Expected a cardinal face datum.",
                    "model_definition",
                ) from error
            target = Face(target.owner, selector, local=True)
        if not isinstance(target, Face):
            raise ForgeError(
                "INVALID_HOLE", "Expected a planar face.", "model_definition"
            )
        placed = PlacedHole(
            self,
            (dimension_value(x), dimension_value(y), 0),
            self.direction,
            target,
        )
        track_owned(placed._identity, support=target.owner)
        return placed

    def _accepts_relation(self, relation: Relation) -> bool:
        if relation is Relation.JOIN:
            raise _invalid("Place the hole first.")
        if relation is Relation.CUT:
            raise _invalid("Apply placed holes using +, not -.")
        return False

    def _apply_to(self, receiver: Shape3DIR, relation: Relation) -> Application:
        raise _invalid("Place the hole first.")

    def _source_key(self) -> object:
        raise ForgeError("INVALID_FEATURE", "Place the hole first.", "model_definition")


@dataclass(frozen=True, init=False)
class CounterboreHole(Hole):
    """Describe a drilled hole with a larger cylindrical head recess."""

    def __init__(
        self,
        *,
        d: Scalar | None = None,
        r: Scalar | None = None,
        counterbore_d: Scalar | None = None,
        counterbore_r: Scalar | None = None,
        counterbore_depth: Scalar,
        depth: Scalar | None = None,
        through_all: bool | None = None,
        direction: Axis | Vector | None = None,
        tip_angle_deg: Scalar | None = None,
    ) -> None:
        """Create a counterbored hole with independent drill and recess depths."""
        _initialize(
            self,
            round_dimension(r, d),
            depth,
            through_all,
            direction,
            CounterboreIR(
                round_dimension(counterbore_r, counterbore_d),
                dimension_value(counterbore_depth),
            ),
            tip_angle_deg,
        )


@dataclass(frozen=True, init=False)
class CountersinkHole(Hole):
    """Describe a drilled hole with a conical head recess."""

    def __init__(
        self,
        *,
        d: Scalar | None = None,
        r: Scalar | None = None,
        countersink_d: Scalar | None = None,
        countersink_r: Scalar | None = None,
        countersink_angle: Scalar = 90,
        depth: Scalar | None = None,
        through_all: bool | None = None,
        direction: Axis | Vector | None = None,
        tip_angle_deg: Scalar | None = None,
    ) -> None:
        """Create a countersunk hole; the angle is included degrees."""
        _initialize(
            self,
            round_dimension(r, d),
            depth,
            through_all,
            direction,
            CountersinkIR(
                round_dimension(countersink_r, countersink_d),
                dimension_value(countersink_angle),
            ),
            tip_angle_deg,
        )


@dataclass(frozen=True, init=False)
class ThreadedHole(Hole):
    """Describe a tapped hole using a native thread designation."""

    def __init__(
        self,
        *,
        thread: str,
        d: Scalar | None = None,
        r: Scalar | None = None,
        depth: Scalar | None = None,
        through_all: bool | None = None,
        direction: Axis | Vector | None = None,
        tip_angle_deg: Scalar | None = None,
        hand: Literal["right", "left"] = "right",
        thread_depth: Scalar | None = None,
        modeled: bool = False,
        ease_out: Scalar | Literal["standard", "short"] | None = None,
    ) -> None:
        """Use the standard drill diameter unless an explicit d or r is supplied."""
        _initialize(
            self,
            None if d is None and r is None else round_dimension(r, d),
            depth,
            through_all,
            direction,
            HoleThreadIR(
                thread,
                hand,
                None if thread_depth is None else dimension_value(thread_depth),
                modeled,
                ease_out
                if isinstance(ease_out, str) or ease_out is None
                else dimension_value(ease_out),
            ),
            tip_angle_deg,
        )


@dataclass(frozen=True)
class PlacedHole:
    """A placed drilling intent or ordered composition, not a material body."""

    hole: Hole
    entry: ScalarXYZ
    direction: XYZ | None
    face: Face | None = None
    _identity: object = field(default_factory=object, compare=False, repr=False)

    _following: tuple[PlacedHole, ...] = field(default=(), repr=False)

    def __add__(self, other: PlacedHole) -> PlacedHole:
        """Compose ordered drilling intents without creating a body."""
        if not isinstance(other, PlacedHole):
            raise _invalid("Compose placed holes only; apply them to a Shape using +.")
        members = self._members() + other._members()
        for member in members:
            member._require_free(direction=True)
        return _compose(members)

    def copy(self) -> PlacedHole:
        """Copy the authored intent, preserving dimensions and dependencies."""
        self._require_free()
        return _compose(
            tuple(replace(member, _identity=object()) for member in self._members())
        )

    def at(self, x: Scalar, y: Scalar, z: Scalar) -> PlacedHole:
        """Set the first entry absolutely, preserving all relative entries."""
        self._require_free()
        return self._reposition(
            (dimension_value(x), dimension_value(y), dimension_value(z))
        )

    def move(self, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> PlacedHole:
        """Translate all entries relatively in owner coordinates."""
        self._require_free()
        return self._reposition(
            _add(
                self.entry, (dimension_value(x), dimension_value(y), dimension_value(z))
            )
        )

    def rotate(
        self,
        axis: Axis | None = None,
        angle: float | None = None,
        *,
        x: float | None = None,
        y: float | None = None,
        z: float | None = None,
    ) -> PlacedHole:
        """Rotate entries and drill directions about the first entry, in XYZ order."""
        self._require_free(direction=True)
        a, b, c = rotation_arguments(axis, angle, x=x, y=y, z=z)
        try:
            angles = (coordinate(a, "x"), coordinate(b, "y"), coordinate(c, "z"))
        except ForgeError as error:
            raise ForgeError(
                "INVALID_ROTATION",
                "Hole rotation requires fixed numeric degrees.",
                "model_definition",
            ) from error
        matrix = rotation_matrix(angles)
        members = []
        for member in self._members():
            assert member.direction is not None
            direction = _transform(matrix, member.direction)
            members.append(
                replace(
                    member,
                    entry=_add(
                        self.entry,
                        _transform(matrix, _relative(member.entry, self.entry)),
                    ),
                    direction=(
                        scalar_value(direction[0]),
                        scalar_value(direction[1]),
                        scalar_value(direction[2]),
                    ),
                    _identity=object(),
                )
            )
        return _compose(tuple(members))

    def to_ir(self, source: Shape3DIR) -> HoleIR:
        """Bind one operation to the exact authored receiver."""
        if self._following:
            raise _invalid("Apply a composition to a Shape, not one HoleIR.")
        return HoleIR(
            source,
            self.hole.diameter,
            self.hole.depth,
            self.entry,
            self.direction,
            self.hole.options,
            self.face,
            self._identity,
            tip_angle_deg=self.hole.tip_angle_deg,
        )

    def _accepts_relation(self, relation: Relation) -> bool:
        if relation is Relation.CUT:
            raise _invalid("Apply placed holes using +, not -.")
        return relation is Relation.JOIN

    def _source_key(self) -> object:
        if self._following:
            raise ForgeError(
                "INVALID_FEATURE",
                "Pattern source must identify exactly one applied cut.",
                "model_definition",
            )
        return self._identity

    def _apply_to(self, receiver: Shape3DIR, relation: Relation) -> Application:
        assert relation is Relation.JOIN
        members = self._members()
        require_owned(*(member._identity for member in members))
        for member in members:
            if member.face is not None:
                require_owned(member.face.owner)
        steps = []
        for member in self._application_members():
            receiver = Shape3DIR(member.to_ir(receiver), name=receiver.name)
            steps.append(receiver)
        return Application(tuple(steps))

    def _members(self) -> tuple[PlacedHole, ...]:
        if not self._following:
            return (self,)
        return (replace(self, _following=()), *self._following)

    def _application_members(self) -> tuple[PlacedHole, ...]:
        if not self._following:
            return (self,)
        # Every group application has independent authored operation identities.
        return tuple(replace(member, _identity=object()) for member in self._members())

    def _require_free(self, *, direction: bool = False) -> None:
        members = self._members()
        require_owned(*(member._identity for member in members))
        for member in members:
            if member.face is not None:
                raise _invalid(
                    "Exact face-attached holes cannot be transformed or composed."
                )
            if direction and member.direction is None:
                raise _invalid(
                    "Composition and rotation require explicit drilling directions."
                )

    def _reposition(self, target: ScalarXYZ) -> PlacedHole:
        return _compose(
            tuple(
                replace(
                    member,
                    entry=_add(target, _relative(member.entry, self.entry)),
                    _identity=object(),
                )
                for member in self._members()
            )
        )


def _compose(members: tuple[PlacedHole, ...]) -> PlacedHole:
    result = replace(members[0], _following=members[1:])
    for member in members:
        track_owned(member._identity)
    return result


def _add(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    return (
        add_scalar(a[0], b[0]),
        add_scalar(a[1], b[1]),
        add_scalar(a[2], b[2]),
    )


def _relative(point: ScalarXYZ, pivot: ScalarXYZ) -> ScalarXYZ:
    def difference(a: ScalarValue, b: ScalarValue) -> ScalarValue:
        return 0 if a == b else add_scalar(a, scale_scalar(b, -1))

    return (
        difference(point[0], pivot[0]),
        difference(point[1], pivot[1]),
        difference(point[2], pivot[2]),
    )


def _transform(matrix: Matrix3, vector: ScalarXYZ) -> ScalarXYZ:
    def project(row: tuple[float, ...]) -> ScalarValue:
        return add_scalar(
            add_scalar(
                scale_scalar(vector[0], row[0]), scale_scalar(vector[1], row[1])
            ),
            scale_scalar(vector[2], row[2]),
        )

    return project(matrix[0]), project(matrix[1]), project(matrix[2])


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_HOLE", message, "model_definition")


def _initialize(
    hole: Hole,
    d: ScalarValue | None,
    depth: Scalar | None,
    through_all: bool | None,
    direction: Axis | Vector | None,
    options: CounterboreIR | CountersinkIR | HoleThreadIR | None,
    tip_angle_deg: Scalar | None,
) -> None:
    if d is None and not isinstance(options, HoleThreadIR):
        raise ForgeError(
            "INVALID_HOLE", "Expected a drill diameter.", "model_definition"
        )
    object.__setattr__(
        hole,
        "diameter",
        None if d is None else positive_scalar_dimension(d, "d"),
    )
    if (
        (through_all is not None and type(through_all) is not bool)
        or (through_all is True and depth is not None)
        or (through_all is False and depth is None)
        or isinstance(depth, Depth)
    ):
        raise ForgeError(
            "INVALID_HOLE",
            "Use through_all=True or a positive blind depth, not both.",
            "model_definition",
        )
    object.__setattr__(
        hole,
        "depth",
        Depth.THROUGH_ALL
        if depth is None
        else positive_scalar_dimension(dimension_value(depth), "depth"),
    )
    if direction is not None and not isinstance(direction, (Axis, Vector)):
        raise ForgeError("INVALID_HOLE", "Expected Axis or Vector.", "model_definition")
    object.__setattr__(
        hole, "direction", None if direction is None else direction.unit_vector()
    )
    object.__setattr__(hole, "options", options)
    object.__setattr__(
        hole,
        "tip_angle_deg",
        validate_tip_angle(
            None if tip_angle_deg is None else dimension_value(tip_angle_deg),
            hole.depth,
        ),
    )
