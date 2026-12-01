from forge.backend.solidcraft.commands import BoxCommand


def test_native_box_command() -> None:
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
