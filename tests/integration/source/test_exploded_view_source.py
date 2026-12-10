"""Compile exploded views and bind their SolidCraft commands."""

import pytest

from cbpf import ForgeError
from cbpf.backend.solidcraft.presentation import apply_exploded_views
from cbpf.forge import Forge
from cbpf.ir.component import ComponentIR, OccurrenceIR

SOURCE = """from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
"""


def test_exploded_document_and_native_binding():
    """Bind automatic and manual exploded views to realized occurrences.
    
    Given: Three cubes, an automatic scale and two manual offsets.
    When: Load the source and apply its views to scripted occurrence IDs.
    Then: IR retains the exact paths and the commands create both views
          and select Manual with the stated occurrence IDs and offsets.
    """
    model = Forge().load_model(
        SOURCE
        + """
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view("Manual", moves=[
    (second, (0, 25, 0)), (third, (0, 50, 10))
])
model = assembly.show_exploded("Manual")
"""
    )
    data = model.to_dict()
    assert data["active_exploded_view"] == "Manual"
    assert data["exploded_views"] == [
        {"name": "Automatic", "scale": 1.5},
        {
            "name": "Manual",
            "moves": [
                {"path": [1], "translate": [0, 25, 0]},
                {"path": [3], "translate": [0, 50, 10]},
            ],
        },
    ]
    first, second, third = (
        obj for obj in model.objects if isinstance(obj, (ComponentIR, OccurrenceIR))
    )
    instances = {id(first): (5, 11), id(second): (5, 12), id(third): (5, 13)}
    observed = []

    def call(command):
        request = command.to_dict()
        observed.append(request)
        params = request["params"]
        if request["command"] == "explode.create":
            return {
                "view": 20 + len(observed),
                "name": params["name"],
                "moves": params.get(
                    "moves",
                    [
                        {"occurrence": 11, "translate": [-45, 0, 0]},
                        {"occurrence": 13, "translate": [45, 0, 0]},
                    ],
                ),
            }
        return {"view": 22, "name": "Manual"}

    apply_exploded_views(
        call, model.exploded_views, model.active_exploded_view, instances
    )
    assert observed == [
        {"command": "explode.create", "params": {"name": "Automatic", "scale": 1.5}},
        {
            "command": "explode.create",
            "params": {
                "name": "Manual",
                "moves": [
                    {"occurrence": 12, "translate": [0, 25, 0]},
                    {"occurrence": 13, "translate": [0, 50, 10]},
                ],
            },
        },
        {"command": "explode.show", "params": {"view": 22}},
    ]


@pytest.mark.parametrize(
    "body",
    [
        'model = assembly.with_exploded_view("V", scale=0)',
        'model = assembly.with_exploded_view("V", scale=1, moves=[(second, (1, 0, 0))])',
        'model = assembly.with_exploded_view("V", moves=[(second, (0, 0, 0))])',
        'model = assembly.with_exploded_view("V", moves=[(second, (1, 0, 0)), (second, (2, 0, 0))])',
        'model = assembly.show_exploded("missing")',
        'assembly.with_exploded_view("V"); model = first',
    ],
)
def test_invalid_exploded_views(body):
    """Reject invalid exploded-view source declarations.
    
    Given: An assembly and one invalid view declaration or selection.
    When: Load the source model.
    Then: The diagnostic code is INVALID_EXPLODED_VIEW.
    """
    with pytest.raises(ForgeError) as error:
        Forge().load_model(SOURCE + body)
    assert error.value.code == "INVALID_EXPLODED_VIEW"


def test_named_assembly_child_path():
    """Resolve a named child to its exact occurrence path.
    
    Given: A frame containing a cube and a named copy.
    When: Declare a manual view for Second and select assembled display.
    Then: The move uses path [0, 1] and no exploded view is active.
    """
    model = Forge().load_model(
        """
from cbpf import Assembly, Box, Component
with Assembly("Frame") as model:
    with Component("Cube") as first:
        Box(10, 10, 10)
    second = first.copy(name="Second").at(x=30)
model.with_exploded_view("Manual", moves=[(model.child("Second"), (0, 25, 0))])
model.show_assembled()
"""
    )
    assert model.to_dict()["exploded_views"] == [
        {"name": "Manual", "moves": [{"path": [0, 1], "translate": [0, 25, 0]}]}
    ]
    assert model.active_exploded_view is None


def test_repeated_parent_child_is_not_an_independent_target():
    """Reject a child move through a repeated parent occurrence.
    
    Given: An assembly and a linked copy of its parent.
    When: Load a manual view that targets a child of that copy.
    Then: The diagnostic code is INVALID_EXPLODED_VIEW.
    """
    with pytest.raises(ForgeError) as error:
        Forge().load_model(
            """
from cbpf import Assembly, Box, Component
with Assembly("Frame") as group:
    with Component("Cube"):
        Box(10, 10, 10)
second = group.copy(name="Second").at(x=30)
model = group + second
model.with_exploded_view("Manual", moves=[(second.child("Cube"), (0, 25, 0))])
"""
        )
    assert error.value.code == "INVALID_EXPLODED_VIEW"
