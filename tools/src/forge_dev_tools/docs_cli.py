"""Invoke documentation generation without importing the CAD library."""

import sys
from pathlib import Path

from forge_dev_tools.documentation import generate

if __name__ == "__main__":
    generate(Path(sys.argv[1]), Path(sys.argv[2]))
