from forge import Box, Parameter
from forge.ir.operations.origin import AuthoredOriginIR
from forge.ir.scalar import scalar_value


def test_boolean_and_source_operations_own_authored_origins():
    left = Box(20, 20, 10).at(3, 4, 5)
    right = Box(8, 8, 8).at(2, 1, 0)
    joined = (left + right).to_ir()
    assert isinstance(joined.geometry, AuthoredOriginIR)
    assert joined.geometry.origin_coordinates() == (3, 4, 5)

    moved = (left + right).move(x=Parameter("offset_mm", 7)).to_ir()
    assert isinstance(moved.geometry, AuthoredOriginIR)
    xyz = moved.geometry.origin_coordinates()
    assert tuple(scalar_value(v) for v in xyz) == (10, 4, 5)
    assert xyz[0].to_dict()["type"] != "literal"
    assert moved.origin_coordinates() == xyz
