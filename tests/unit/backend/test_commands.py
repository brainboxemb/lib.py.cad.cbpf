"""Wire serialization contracts of individual SolidCraft commands."""

from cbpf.backend.solidcraft.commands import BoxCommand
from cbpf.backend.solidcraft.commands.align import AlignCommand


def test_native_box_command() -> None:
    """Serialize a centered box command.

    Given: A 60 x 40 x 10 mm BoxCommand and explicit corner/name.
    When: It is converted to the command dictionary.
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


def test_native_alignment_command_uses_structured_exact_frames():
    """Serialize an alignment between two observed face identities.
    
    Given: Child and Target with exact bottom and top face names.
    When: Bind the alignment and serialize the command.
    Then: The two structured face frames retain their respective body names.
    """
    command = AlignCommand().bind("Child", None)
    command = command.bind_frames("observed_bottom", "Target", "observed_top")
    assert command.to_dict() == {
        "command": "solid.align",
        "params": {
            "bodies": ["Child"],
            "from_frame": {"face": "observed_bottom", "body": "Child"},
            "to_frame": {"face": "observed_top", "body": "Target"},
        },
    }
