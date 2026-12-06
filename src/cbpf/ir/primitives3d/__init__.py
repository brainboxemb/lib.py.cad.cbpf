"""Typed three-dimensional primitive intent."""

from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.primitives3d.cone import ConeIR
from cbpf.ir.primitives3d.cylinder import CylinderIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR
from cbpf.ir.primitives3d.sphere import SphereIR
from cbpf.ir.primitives3d.torus import TorusIR

__all__ = [
    "BoxIR",
    "ConeIR",
    "CylinderIR",
    "PrimitiveGeometryIR",
    "SphereIR",
    "TorusIR",
]
