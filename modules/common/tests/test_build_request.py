import json

import pytest

from forge_dev_tools.build_request import read_build_request


def test_read_module_only_request(tmp_path):
    request = {"schema": 1, "branch": "issue/1140", "modules": ["ci", "build"]}
    (tmp_path / "build.yml").write_text(json.dumps(request))
    assert read_build_request(tmp_path, "issue/1140", allow_modules=True) == request
    with pytest.raises(ValueError):
        read_build_request(tmp_path, "issue/1140")


@pytest.mark.parametrize(
    "extra",
    [
        {},
        {"modules": []},
        {"modules": ["ci", "ci"]},
        {"modules": "ci"},
        {"modules": ["ci"], "steps": ["step0185"]},
        {"modules": ["ci"], "library_tests": "all"},
        {"modules": ["ci"], "pages_preview": 1},
    ],
)
def test_invalid_module_request(tmp_path, extra):
    request = {"schema": 1, "branch": "issue/1140", **extra}
    (tmp_path / "build.yml").write_text(json.dumps(request))
    with pytest.raises(ValueError):
        read_build_request(tmp_path, "issue/1140", allow_modules=True)
