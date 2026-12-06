"""Stable pytest/JUnit identity shared by verification and native execution."""


def junit_identity(node: str) -> str:
    """Normalize a pytest node ID to its exact xunit2 identity."""
    path, name = node.split("::", 1)
    member, bracket, params = name.partition("[")
    parts = member.split("::")
    classname = path.removesuffix(".py").replace("/", ".")
    if len(parts) > 1:
        classname += "." + ".".join(parts[:-1])
    return f"{classname}::{parts[-1]}{bracket}{params}"
