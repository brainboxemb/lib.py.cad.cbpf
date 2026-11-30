"""High-level Forge Engine entry point."""

import runpy
from pathlib import Path

from forge import Box
from forge.ir import BoxIR


class ForgeEngine:
    """Load CAD model files independently of any backend."""

    def load_model(self, path: Path) -> BoxIR:
        """Execute a trusted Python file defining a single Box named model.

        Args:
            path: Path to the Python model script.

        Returns:
            The backend-independent IR of the model.

        Raises:
            ValueError: The file does not define a model.
            TypeError: The model is not a Box.
            OSError: The file cannot be read.
        """
        namespace = runpy.run_path(str(path))
        if "model" not in namespace:
            raise ValueError(f"{path}: missing model")
        model = namespace["model"]
        if not isinstance(model, Box):
            raise TypeError(f"{path}: model must be a Box")
        return model.to_ir()


__all__ = ["ForgeEngine"]
