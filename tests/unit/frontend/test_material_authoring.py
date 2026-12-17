"""Check shared frontend commit without expanding modeling capabilities."""

from functools import partial

import pytest

import cbpf.frontend.bodies.shape as authoring
import cbpf.frontend.operations.creation as creation
from cbpf import (
    Axis,
    Box,
    Circle2D,
    ForgeError,
    Keep,
    Loft,
    Parameter,
    Plane,
    Sketch,
    cut,
    feature,
)
from cbpf.frontend.authoring import collect_component, collect_roots, register
from cbpf.ir.operations.history import MaterialUse, RestrictedMaterial
from cbpf.ir.shape import SplitSideIR


@pytest.mark.parametrize(
    "operation", ["move", "role-move", "scale", "split", "joint-cut", "boolean"]
)
def test_material_commit_is_shared_and_atomic(operation, monkeypatch):
    """Given: Current material operands and a selected operation.
    When: Registration fails after changing the owner and is retried.
    Then: Restore exact roots and reuse the same commit for the successful retry.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        if operation == "role-move":
            partition = stock.split(Plane.YZ)
            side = partition.positive
            action = partial(side.move, x=3)
        elif operation == "joint-cut":
            tool = Box(1, 2, 3)
            action = partial(cut, targets=(stock, witness), tool=tool)
        else:
            actions = {
                "move": lambda: stock.move(x=3),
                "scale": lambda: stock.scale(2),
                "split": lambda: stock.split(Plane.YZ),
                "boolean": lambda: stock - witness,
            }
            action = actions[operation]
        before = tuple(roots.values())
        commit = authoring._commit_application
        calls = []

        def observe(steps, *operands):
            calls.append((steps, operands))
            return commit(steps, *operands)

        def fail(result, *operands, intent=None):
            register(result, *operands, intent=intent)
            if not isinstance(result.to_ir().geometry, SplitSideIR):
                raise RuntimeError("registration failed")

        monkeypatch.setattr(authoring, "_commit_application", observe)
        with monkeypatch.context() as patch:
            patch.setattr(authoring, "register", fail)
            with pytest.raises(RuntimeError, match="registration failed"):
                action()
        assert tuple(roots.values()) == before
        assert len(calls) == 1

        result = action()
        assert len(calls) == 2
        assert result.to_ir() is calls[-1][0][-1]
        if operation == "role-move":
            assert tuple(roots.values()) == (witness, partition.negative, result)
        elif operation in ("joint-cut", "boolean"):
            assert tuple(roots.values()) == (result,)
        else:
            assert tuple(roots.values()) == (witness, result)


@pytest.mark.parametrize("operation", ["scale", "split"])
@pytest.mark.parametrize("metadata", ["configured", "edited"])
def test_exclusive_preflight_without_collector(operation, metadata):
    """Given: A configured or edited stock outside a collector.
    When: Request an exclusive material operation.
    Then: Reject it without discarding its final metadata.
    """
    size = Parameter("size_mm", 20)
    stock = Box(size, 8, 6)
    if metadata == "configured":
        stock.configure(active="A", columns=(size,), rows={"A": (20,)})
        expected = "INVALID_CONFIGURATION"
    else:
        stock.set(size_mm=21)
        expected = "INVALID_PARAMETER_EDIT"
    config, edits = stock._configuration, stock._parameter_edits
    with pytest.raises(ForgeError) as caught:
        if operation == "scale":
            stock.scale(2)
        else:
            stock.split(Plane.YZ)
    assert caught.value.code == expected
    assert stock._configuration is config and stock._parameter_edits is edits


def test_move_capture_and_root_rollback(monkeypatch):
    """Given: A current primitive and an active feature capture.
    When: Move registration fails after mutation and is retried.
    Then: Restore the original root and capture before a successful retry.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        handle = feature("Moved")

        def fail(result, *operands, intent=None):
            register(result, *operands, intent=intent)
            raise RuntimeError("registration failed")

        with monkeypatch.context() as patch:
            patch.setattr(authoring, "register", fail)
            with pytest.raises(RuntimeError, match="registration failed"), handle:
                stock.move(x=3)
        assert tuple(roots.values()) == (stock,)
        assert handle._intent is None
        with handle:
            moved = stock.move(x=3)
        assert tuple(roots.values()) == (moved,)
        assert handle._configuration_target() is moved.to_ir()


@pytest.mark.parametrize("local", [False, True])
@pytest.mark.parametrize(
    "history, operation, accepted",
    [
        ("scale", "move", True),
        ("scale", "rotate", True),
        ("scale", "scale", True),
        ("scale", "cut", False),
        ("retained", "move", True),
        ("retained", "rotate", False),
        ("retained", "scale", False),
        ("retained", "cut", False),
        ("complete", "move", False),
        ("complete", "rotate", False),
        ("complete", "scale", False),
        ("complete", "cut", False),
    ],
)
def test_existing_continuation_contract_across_owners(
    local, history, operation, accepted
):
    """Given: The same material history at root or in a component.
    When: Apply an existing continuation or an independent material consumer.
    Then: Preserve the qualified operation and owner rules, without scope mutation on refusal.
    """
    collector = collect_component if local else collect_roots
    with collector() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        if history == "scale":
            result = stock.scale(2)
        else:
            keep = Keep.POSITIVE if history == "retained" else Keep.BOTH
            result = stock.split(Plane.YZ, keep=keep)
        before = tuple(roots.values())
        action = {
            "move": lambda: result.move(x=3),
            "rotate": lambda: result.rotate(z=10),
            "scale": lambda: result.scale(2),
            "cut": lambda: result - witness,
        }[operation]
        if accepted:
            continued = action()
            assert continued.to_ir().geometry.source is result.to_ir()
            assert tuple(roots.values()) == (witness, continued)
        else:
            with pytest.raises(ForgeError) as caught:
                action()
            assert caught.value.code == (
                "INVALID_SCALE" if history == "scale" else "INVALID_SPLIT"
            )
            assert tuple(roots.values()) == before


def test_frontend_consults_shared_continuation_policy(monkeypatch):
    """Given: A scaled body and a shared policy that refuses Move.
    When: Author a relative displacement.
    Then: Consult the shared rule and preserve the original root.
    """
    with collect_roots() as roots:
        result = Box(20, 8, 6).scale(2)
        before = tuple(roots.values())
        original = RestrictedMaterial.accepts
        calls = []

        def accepts(restriction, use):
            calls.append((restriction, use))
            if restriction is RestrictedMaterial.SCALED and use is MaterialUse.MOVE:
                return False
            return original(restriction, use)

        monkeypatch.setattr(RestrictedMaterial, "accepts", accepts)
        with pytest.raises(ForgeError) as caught:
            result.move(x=3)
        assert caught.value.code == "INVALID_SCALE"
        assert (RestrictedMaterial.SCALED, MaterialUse.MOVE) in calls
        assert tuple(roots.values()) == before


@pytest.mark.parametrize("operation", ["profile", "sketch", "revolve", "loft"])
def test_profile_creation_reuses_atomic_material_commit(operation, monkeypatch):
    """Given: Completed planar operands and an unrelated current body.
    When: Solid creation fails during registration and is retried.
    Then: Use the existing material commit and preserve exact source identity.
    """
    with collect_roots() as roots:
        witness = Box(1, 2, 3)
        height = Parameter("height_mm", 10)
        if operation == "profile":
            first = Circle2D(r=2)
            action = partial(first.extrude, height, name="Result")
            participants = (first,)
        else:
            with Sketch("First") as first:
                Circle2D(r=2).move(x=5)
            if operation == "loft":
                with Sketch("Second", offset=height) as second:
                    Circle2D(r=3).move(x=5)
                action = partial(Loft, [first, second], name="Result")
                participants = (first, second)
            elif operation == "revolve":
                action = partial(first.revolve, axis=Axis.Y, name="Result")
                participants = (first,)
            else:
                action = partial(first.extrude, height, name="Result")
                participants = (first,)
        before = tuple(roots.values())
        sources = tuple(participant.to_ir() for participant in participants)
        calls = []
        commit = creation._commit_application

        def observe(steps, *operands):
            calls.append((steps, operands))
            return commit(steps, *operands)

        def fail(result, *operands, intent=None):
            register(result, *operands, intent=intent)
            raise RuntimeError("registration failed")

        monkeypatch.setattr(creation, "_commit_application", observe)
        with monkeypatch.context() as patch:
            patch.setattr(authoring, "register", fail)
            with pytest.raises(RuntimeError, match="registration failed"):
                action()
        assert tuple(roots.values()) == before
        assert len(calls) == 1

        result = action()
        assert len(calls) == 2
        steps, operands = calls[-1]
        assert tuple(map(id, operands)) == tuple(map(id, participants))
        assert result.to_ir() is steps[0]
        producer = result.to_ir().producer
        assert tuple(map(id, producer.operands().by_role("profile"))) == tuple(
            map(id, sources)
        )
        assert tuple(roots.values()) == (witness, result)
