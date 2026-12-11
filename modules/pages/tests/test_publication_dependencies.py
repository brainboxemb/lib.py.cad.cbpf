"""Keep the independent document publisher free of producer dependencies."""

import subprocess
import sys


def test_document_publisher_does_not_import_producer() -> None:
    subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import sys; "
                "from forge_dev_tools.pages.publication.documents import accept_projection; "
                "assert 'forge_dev_tools.pages.content.generator' not in sys.modules; "
                "assert 'forge_dev_tools.pages.doc_projection' not in sys.modules; "
                "assert 'forge_dev_tools.pages.doc_publish' not in sys.modules"
            ),
        ],
        check=True,
    )
