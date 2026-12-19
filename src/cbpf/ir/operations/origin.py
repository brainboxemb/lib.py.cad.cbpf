"""Authored origin semantics shared by body operations."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from cbpf.ir.coordinates import ScalarXYZ, add_xyz
from cbpf.ir.operations.history import Lineage, Shape3DOperationIR, SourceContinuity

if TYPE_CHECKING:
    from cbpf.ir.shape import Shape3DIR
    from cbpf.shared.geometry.frame import XYZ, Frame


class AuthoredOriginIR(Shape3DOperationIR, ABC):
    """An operation that determines its authored origin from its operands."""

    @abstractmethod
    def origin_coordinates(self) -> ScalarXYZ:
        """Return the authored origin without resolving native topology."""


class SourceOperationIR(AuthoredOriginIR):
    """An operation whose authored origin follows its source by default."""

    source: Shape3DIR
    _source_continuity = SourceContinuity.STOP

    def lineage(self) -> Lineage:
        """Return the default same-receiver modifier relationship."""
        return Lineage(self.source, source_continuity=self._source_continuity)

    def origin_coordinates(self) -> ScalarXYZ:
        """Preserve the source's symbolic authored origin."""
        return self.source.origin_coordinates()


class RigidDatumOperationIR(SourceOperationIR):
    """Source operation retaining associative datum identity through rigid motion."""

    def has_associative_datum(self) -> bool:
        """Preserve the source's eligibility without classifying its producer."""
        return self.source.has_associative_datum()

    def associative_datum(
        self, owner: Shape3DIR, normal: XYZ
    ) -> tuple[ScalarXYZ, Frame]:
        """Resolve the source once and apply the operation and owner placement."""
        origin, basis = self.source.associative_datum(normal)
        origin, basis = self.transform_datum(origin, basis)
        return add_xyz(origin, owner.position), basis

    @abstractmethod
    def transform_datum(
        self, origin: ScalarXYZ, basis: Frame
    ) -> tuple[ScalarXYZ, Frame]:
        """Apply the concrete rigid operation to the authored point and basis."""
        ...
