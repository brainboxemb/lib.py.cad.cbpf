"""Stable backend contract identities after separating shared services."""

from cbpf import backend
from cbpf.backend import transport
from cbpf.backend.core import contracts
from cbpf.backend.core import stub_connector as core_stub
from cbpf.backend.core import transport as core_transport
from cbpf.backend.mitcad import MitcadBackend
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector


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


def test_backend_service_import_identity() -> None:
    """Given: Retained public transport and SolidCraft package exports.
    When: Import the shared classes through their supported public paths.
    Then: Both packages expose the original core objects, not wrappers.
    """
    assert StubConnector is core_stub.StubConnector
    assert transport.Connector is core_transport.Connector
    assert transport.ProcessConnector is core_transport.ProcessConnector
