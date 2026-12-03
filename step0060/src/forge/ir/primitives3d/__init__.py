"""Typed three-dimensional primitive intent."""

from forge.ir.primitives3d.box import BoxIR
from forge.ir.primitives3d.cone import ConeIR
from forge.ir.primitives3d.cylinder import CylinderIR
from forge.ir.primitives3d.primitive import PrimitiveGeometryIR
from forge.ir.primitives3d.sphere import SphereIR
from forge.ir.primitives3d.torus import TorusIR

__all__ = [
    "BoxIR",
    "ConeIR",
    "CylinderIR",
    "PrimitiveGeometryIR",
    "SphereIR",
    "TorusIR",
]
