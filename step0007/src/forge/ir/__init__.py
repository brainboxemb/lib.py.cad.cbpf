"""Backend-independent model intent."""

from forge.ir.box import BoxIR
from forge.ir.cylinder import CylinderIR
from forge.ir.model import ModelIR
from forge.ir.shape import BooleanIR, ShapeIR
from forge.ir.sphere import SphereIR

__all__ = ["BooleanIR", "BoxIR", "CylinderIR", "ModelIR", "ShapeIR", "SphereIR"]
