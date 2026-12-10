"""Check command suppression when no exploded view is requested."""

import pytest

from cbpf.backend.solidcraft.presentation import apply_exploded_views


def test_no_views_does_not_send_commands():
    """Do not issue SolidCraft commands for an empty view list.
    
    Given: No views, active selection or realized occurrences.
    When: Apply the empty view list with a callback that fails if called.
    Then: No command is sent.
    """
    def unexpected(command):
        pytest.fail(str(command))

    apply_exploded_views(unexpected, (), None, {})
