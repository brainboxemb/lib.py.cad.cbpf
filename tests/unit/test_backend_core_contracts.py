"""Stable backend contract identities after separating shared services."""

from forge import backend
from forge.backend.core import contracts
from forge.backend.mitcad import MitcadBackend
from forge.backend.solidcraft import SolidCraftBackend


def test_backend_contract_identity() -> None:
    """Given: The public backend facade and generic core contract module.
    When: Import contracts and the two concrete adapters.
    Then: Every exported contract is the same class and adapters share the ABC.
    """
    assert backend.Backend is contracts.Backend
    assert backend.BodyMeasurement is contracts.BodyMeasurement
    assert backend.ComponentResult is contracts.ComponentResult
    assert backend.ExecutionResult is contracts.ExecutionResult
    assert backend.OccurrenceResult is contracts.OccurrenceResult
    assert backend.PlacementResult is contracts.PlacementResult
    assert issubclass(SolidCraftBackend, contracts.Backend)
    assert issubclass(MitcadBackend, contracts.Backend)
