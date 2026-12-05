"""Stable backend contract identities after separating shared services."""

from forge import backend
from forge.backend import execution, mcp_session, references, stub_connector, transport
from forge.backend.core import contracts
from forge.backend.core import execution as core_execution
from forge.backend.core import mcp_session as core_session
from forge.backend.core import references as core_references
from forge.backend.core import stub_connector as core_stub
from forge.backend.core import transport as core_transport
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


def test_backend_service_import_identity() -> None:
    """Given: Old service paths and explicit core owners.
    When: Import shared classes and functions from either path.
    Then: Compatibility aliases expose the original objects, not wrappers.
    """
    assert execution.BodyExecution is core_execution.BodyExecution
    assert references.ObservedFace is core_references.ObservedFace
    assert references.select_planar_face is core_references.select_planar_face
    assert mcp_session.McpSession is core_session.McpSession
    assert stub_connector.StubConnector is core_stub.StubConnector
    assert transport.Connector is core_transport.Connector
    assert transport.ProcessConnector is core_transport.ProcessConnector
