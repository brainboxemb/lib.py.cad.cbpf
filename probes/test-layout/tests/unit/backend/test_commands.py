"""Wire serialization contracts of individual native commands."""

from forge.backend.solidcraft.commands import BoxCommand


def test_native_box_command() -> None:
    """Serialize a centered box command.
    
    Given: A 60 x 40 x 10 mm BoxCommand and explicit corner/name.
    When: It is converted to the native wire dictionary.
    Then: The command name, dimensions, corner, mode and identity are exact.
    """
    command = BoxCommand(60, 40, 10, (-30, -20, -5), "Box")
    assert command.to_dict() == {
        "command": "solid.box",
        "params": {
            "length": 60,
            "width": 40,
            "height": 10,
            "corner": [-30, -20, -5],
            "operation": "new",
            "body_name": "Box",
        },
    }
