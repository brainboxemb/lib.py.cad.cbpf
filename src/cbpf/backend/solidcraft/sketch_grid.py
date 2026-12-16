"""Map an observed native circle grid to initial semantic grid indices."""

import math
from dataclasses import dataclass
from typing import Any

from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class GridBinding:
    """Numeric validation evidence, separate from symbolic native command fields."""

    shape: tuple[int, int]
    direction: tuple[float, float]
    direction2: tuple[float, float] | None
    pitch: tuple[float | None, float | None]
    suppress: tuple[tuple[int, int], ...] = ()
    offsets: tuple[float, ...] | None = None
    offsets2: tuple[float, ...] | None = None

    def resolve(
        self, source: str, instances: tuple[str, ...], observed: dict[str, Any]
    ) -> dict[tuple[int, int], str]:
        """Match complete observed circle positions to an integer grid.

        Indices increase along authored local directions, independent of
        sign/reversal and native curve return order.
        """
        records = {
            curve["id"]: curve
            for curve in observed["curves"]
            if curve["id"] in instances
        }
        if (
            len(records) != math.prod(self.shape)
            or set(records) != set(instances)
            or source not in records
            or any(record.get("type") != "circle" for record in records.values())
        ):
            raise _invalid("Expected one native circle per grid position.")
        ax, ay = _normalized(self.direction)
        bx, by = (-ay, ax) if self.direction2 is None else _normalized(self.direction2)
        det = ax * by - ay * bx
        if abs(det) < 1e-12:
            raise _invalid("Grid directions are not independent.")
        ox, oy = records[source]["center_at"]
        signed: dict[tuple[int, int], str] = {}
        for identity, curve in records.items():
            x, y = curve["center_at"]
            dx, dy = x - ox, y - oy
            offset = (dx * by - dy * bx) / det
            u = (
                _station_coordinate(offset, self.offsets)
                if self.offsets is not None
                else _grid_coordinate(offset, self.pitch[0], self.shape[0])
            )
            offset2 = (ax * dy - ay * dx) / det
            v = (
                _station_coordinate(offset2, self.offsets2)
                if self.offsets2 is not None
                else _grid_coordinate(offset2, self.pitch[1], self.shape[1])
            )
            i, j = round(u), round(v)
            if (
                not math.isclose(u, i, abs_tol=1e-6)
                or not math.isclose(v, j, abs_tol=1e-6)
                or (i, j) in signed
            ):
                raise _invalid("Native circle centers do not form the authored grid.")
            signed[i, j] = identity
        low_i = min(index[0] for index in signed)
        low_j = min(index[1] for index in signed)
        indexed = {
            (i - low_i, j - low_j): identity for (i, j), identity in signed.items()
        }
        if set(indexed) != {
            (i, j) for i in range(self.shape[0]) for j in range(self.shape[1])
        }:
            raise _invalid("Native grid positions do not match the authored counts.")
        return indexed


def _station_coordinate(offset: float, stations: tuple[float, ...]) -> int:
    """Match one projected coordinate to an unambiguous initial station."""
    matches = [
        i
        for i, value in enumerate(stations)
        if math.isclose(offset, value, rel_tol=0, abs_tol=1e-6)
    ]
    if len(matches) != 1:
        raise _invalid("Circle centers do not match one authored station.")
    return matches[0]


def _grid_coordinate(offset: float, pitch: float | None, count: int) -> float:
    """A collapsed axis must stay at the original position, without division."""
    if pitch is None:
        raise _invalid("Missing grid pitch or station positions.")
    if count == 1 and pitch == 0:
        if not math.isclose(offset, 0, abs_tol=1e-6):
            raise _invalid("Circle centers do not form the authored grid.")
        return 0
    return offset / abs(pitch)


def _normalized(vector: tuple[float, float]) -> tuple[float, float]:
    length = math.hypot(*vector)
    return vector[0] / length, vector[1] / length


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_PATTERN_GRID_MISMATCH", message, "backend_execution")
