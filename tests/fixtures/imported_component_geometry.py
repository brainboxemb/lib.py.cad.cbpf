"""Reusable decorated components without model-source preprocessing."""

from forge import Box, assembly, component


@component
class ImportedPart:
    """A simple component with dependent geometry."""

    length_mm = 10
    height_mm = 5

    def build(self):
        return Box(self.length_mm, self.length_mm / 2, self.height_mm * 2)


@component
class ImportedChild:
    """A child with its own local defaults."""

    child_width_mm = 3

    def build(self):
        return Box(self.child_width_mm, 2, 1)


@component
class ImportedAssembly:
    """A standalone assembly with an independently authored child."""

    offset_mm = 20

    def build(self):
        ImportedChild().at(x=self.offset_mm)


def ordinary_helper():
    """A plain imported helper is not a decorated root."""
    return ImportedPart()


def imported_box(length_mm=10, height_mm=5):
    """An ordinary reusable model function; no Forge decorator needed."""
    return Box(length_mm, length_mm / 2, height_mm * 2)


@assembly
class ImportedStaticFrame:
    """Reusable joint-free assembly with a parent-owned placement input."""

    span_mm = 40

    def build(self):
        first = ImportedPart()
        second = first.copy()
        first.at(x=-self.span_mm / 2)
        second.at(x=self.span_mm / 2)
        return first + second
