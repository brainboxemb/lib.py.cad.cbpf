"""Keep modeling evidence selection independent of the page writers."""

import subprocess
import sys


def test_modeling_reader_does_not_import_content_or_publication() -> None:
    subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import sys; "
                "from forge_dev_tools.pages.inputs.modeling import ModelingInputs; "
                "assert not any(name.startswith("
                "('forge_dev_tools.pages.content.', "
                "'forge_dev_tools.pages.publication.')) for name in sys.modules); "
                "assert 'forge_dev_tools.pages.publish' not in sys.modules"
            ),
        ],
        check=True,
    )
