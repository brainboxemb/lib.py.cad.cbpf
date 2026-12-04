"""Intentionally retired sentinel; it must never execute."""


def test_retired_sentinel():
    """Fail if qualification accidentally executes a retired node."""
    raise AssertionError("Retired test executed")
