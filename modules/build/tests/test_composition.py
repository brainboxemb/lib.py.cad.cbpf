"""Composition proof status is derived from actual test and runtime evidence."""

import json

import pytest

from forge_dev_tools.composition import collect, load_manifest


@pytest.fixture
def fixture(tmp_path):
    step, output = tmp_path / "step0061", tmp_path / "evidence"
    (step / "api/modeling/primitives3d").mkdir(parents=True)
    (step / "tests/backend").mkdir(parents=True)
    (output / "tests").mkdir(parents=True)
    (step / "api/modeling/primitives3d/box.yml").write_text("id: primitives3d.box\n")
    (step / "api-bindings.yml").write_text("operations: {primitives3d.box: {}}\n")
    (step / "tests/backend/test_case.py").write_text("def test_case():\n    pass\n")
    runtime = {
        "version": "solidcraft-cli 0.53.0",
        "runtime": "runtime.json",
        "digest": "example@sha256:" + "a" * 64,
    }
    data = {
        "schema": 1,
        "backends": {
            "solidcraft": runtime,
            "mitcad": {**runtime, "runtime": "mitcad.json"},
        },
        "cases": [
            {
                "id": "case",
                "operations": ["primitives3d.box"],
                "selector": "none",
                "scope": "same-owner",
                "result": "one-solid",
                "dimensions": "literal",
                "evidence": {
                    "solidcraft": {
                        "kind": "native_geometry",
                        "tests": ["tests.backend.test_case::test_case"],
                        "checks": ["volume"],
                    },
                    "mitcad": {"reason": "Not qualified"},
                },
            }
        ],
        "gaps": ["Other operations"],
    }
    (step / "composition.yml").write_text(json.dumps(data))
    (output / "runtime.json").write_text(
        json.dumps(
            {"cli_version": runtime["version"], "repo_digests": [runtime["digest"]]}
        )
    )
    return step, output, data


def test_current_api_bindings_preserve_composition_contract(fixture):
    step, _, _ = fixture
    expected = load_manifest(step)
    (step / "api-bindings.yml").rename(step / "api/api-bindings.yml")
    assert load_manifest(step) == expected


def test_current_composition_manifest_preserves_contract(fixture):
    step, _, _ = fixture
    expected = load_manifest(step)
    (step / "composition.yml").rename(step / "tests/composition.yml")
    assert load_manifest(step) == expected


@pytest.mark.parametrize(
    ("inner", "status", "passed"),
    [
        ("", "verified", True),
        ("<failure/>", "incomplete_or_failed", False),
        ("<error/>", "incomplete_or_failed", False),
        ("<skipped/>", "incomplete_or_failed", False),
    ],
)
def test_result_is_derived_from_current_junit(fixture, inner, status, passed):
    step, output, _ = fixture
    (output / "tests/backend.xml").write_text(
        '<testsuite><testcase classname="tests.backend.test_case" name="test_case">'
        + inner
        + "</testcase></testsuite>"
    )
    report, actual = collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )
    assert actual is passed
    assert report["source_sha"] == "abc"
    evidence = report["cases"][0]["evidence"]
    assert evidence["solidcraft"]["status"] == status
    assert evidence["mitcad"]["status"] == "unverified"
    assert json.loads((output / "composition.json").read_text()) == report


def test_focused_missing_nodes_not_qualified(fixture):
    step, output, _ = fixture
    report, passed = collect(
        step, output, source_sha="abc", exploratory=True, require_all=False
    )
    assert passed and report["exploratory"]
    assert report["cases"][0]["evidence"]["solidcraft"]["status"] == "not_run"
    assert not collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )[1]


def test_duplicate_and_runtime_mismatch_fail(fixture):
    step, output, _ = fixture
    case = '<testcase classname="tests.backend.test_case" name="test_case"/>'
    xml = output / "tests/backend.xml"
    xml.write_text("<testsuite>" + case * 2 + "</testsuite>")
    assert not collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )[1]
    xml.write_text("<testsuite>" + case + "</testsuite>")
    (output / "runtime.json").write_text("{}")
    report, passed = collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )
    assert not passed
    assert report["cases"][0]["evidence"]["solidcraft"]["status"] == "runtime_mismatch"


def test_rejection_distinct_from_positive_geometry(fixture):
    step, output, data = fixture
    data["cases"][0]["result"] = "rejected"
    data["cases"][0]["evidence"]["solidcraft"]["kind"] = "expected_rejection"
    (step / "composition.yml").write_text(json.dumps(data))
    (output / "tests/backend.xml").write_text(
        '<testsuite><testcase classname="tests.backend.test_case" name="test_case"/></testsuite>'
    )
    report, passed = collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )
    assert passed
    assert (
        report["cases"][0]["evidence"]["solidcraft"]["status"] == "verified_rejection"
    )


@pytest.mark.parametrize("error", ["unknown-operation", "missing-test", "duplicate-id"])
def test_invalid_manifest_fails(fixture, error):
    step, _, data = fixture
    if error == "unknown-operation":
        data["cases"][0]["operations"] = ["unknown.operation"]
    elif error == "missing-test":
        data["cases"][0]["evidence"]["solidcraft"]["tests"] = [
            "tests.backend.test_case::test_missing"
        ]
    else:
        data["cases"].append(data["cases"][0])
    (step / "composition.yml").write_text(json.dumps(data))
    with pytest.raises(ValueError):
        load_manifest(step)


def test_focused_partial_proof_is_not_run(fixture):
    step, output, data = fixture
    proof = data["cases"][0]["evidence"]["solidcraft"]
    proof["tests"].append("tests.backend.test_case::test_other")
    (step / "tests/backend/test_case.py").write_text(
        "def test_case():\n    pass\n\ndef test_other():\n    pass\n"
    )
    (step / "composition.yml").write_text(json.dumps(data))
    (output / "tests/backend.xml").write_text(
        '<testsuite><testcase classname="tests.backend.test_case" name="test_case"/></testsuite>'
    )
    report, passed = collect(
        step, output, source_sha="abc", exploratory=True, require_all=False
    )
    assert passed
    assert report["cases"][0]["evidence"]["solidcraft"]["status"] == "not_run"
    assert not collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )[1]


def test_scoped_composition_defers_only_outside_scope(fixture):
    step, output, data = fixture
    data["backends"].pop("mitcad")
    case = data["cases"][0]
    case["evidence"].pop("mitcad")
    extended = json.loads(json.dumps(case))
    extended["id"] = "extended"
    extended["evidence"]["solidcraft"]["tests"] = [
        "tests.backend.test_extended::test_extended"
    ]
    data["cases"].append(extended)
    (step / "tests/backend/test_extended.py").write_text(
        "def test_extended():\n    pass\n"
    )
    (step / "qualification.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "primary": ["test_case.py"],
                "extended": ["test_extended.py"],
                "retired": [],
            }
        )
    )
    (step / "composition.yml").write_text(json.dumps(data))
    xml = output / "tests/backend.xml"
    xml.write_text(
        '<testsuite><testcase classname="tests.backend.test_case" '
        'name="test_case"/></testsuite>'
    )
    report, passed = collect(
        step,
        output,
        source_sha="abc",
        exploratory=False,
        require_all=True,
        native_scope="primary",
    )
    assert passed
    assert report["cases"][1]["evidence"]["solidcraft"]["status"] == "deferred"
    with pytest.raises(ValueError, match="outside its scope"):
        collect(
            step,
            output,
            source_sha="abc",
            exploratory=False,
            require_all=True,
            native_scope="extended",
        )
    xml.unlink()
    assert not collect(
        step,
        output,
        source_sha="abc",
        exploratory=False,
        require_all=True,
        native_scope="primary",
    )[1]


def test_central_runtime_upgrade_keeps_composition_cases(fixture):
    step, output, data = fixture
    _central_manifest(step, data)
    manifest = (step / "composition.yml").read_bytes()
    (output / "tests/backend.xml").write_text(
        '<testsuite><testcase classname="tests.backend.test_case" name="test_case"/>'
        "</testsuite>"
    )
    for version, marker in (("0.57.0", "a"), ("0.61.0", "b")):
        image = f"example:v{version}"
        digest = "example@sha256:" + marker * 64
        _central_pin(step, image, version, digest)
        (output / "runtime.json").write_text(
            json.dumps(
                {
                    "image": image,
                    "cli_version": f"solidcraft-cli {version}",
                    "repo_digests": [digest],
                }
            )
        )
        report, passed = collect(
            step, output, source_sha="abc", exploratory=False, require_all=True
        )
        assert passed
        assert report["runtimes"]["solidcraft"]["expected"]["digest"] == digest
        assert report["cases"][0]["evidence"]["solidcraft"]["status"] == "verified"
    assert (step / "composition.yml").read_bytes() == manifest


@pytest.mark.parametrize("digest", [None, "invalid", "other@sha256:" + "a" * 64])
def test_invalid_central_pin_fails_static_manifest_validation(fixture, digest):
    step, _, data = fixture
    _central_manifest(step, data)
    _central_pin(step, "example:v1", "0.61.0", digest)
    with pytest.raises(ValueError, match="digest"):
        load_manifest(step)


@pytest.mark.parametrize("field", ["image", "cli_version", "repo_digests"])
def test_central_composition_rejects_mismatched_runtime(fixture, field):
    step, output, data = fixture
    _central_manifest(step, data)
    digest = "example@sha256:" + "a" * 64
    _central_pin(step, "example:v1", "0.61.0", digest)
    evidence = {
        "image": "example:v1",
        "cli_version": "solidcraft-cli 0.61.0",
        "repo_digests": [digest],
    }
    evidence[field] = "wrong"
    (output / "runtime.json").write_text(json.dumps(evidence))
    (output / "tests/backend.xml").write_text(
        '<testsuite><testcase classname="tests.backend.test_case" name="test_case"/>'
        "</testsuite>"
    )
    report, passed = collect(
        step, output, source_sha="abc", exploratory=False, require_all=True
    )
    assert not passed
    assert report["cases"][0]["evidence"]["solidcraft"]["status"] == "runtime_mismatch"


def test_legacy_manifest_cannot_repeat_central_pin(fixture):
    step, _, _ = fixture
    _central_pin(step, "example:v1", "0.61.0", "example@sha256:" + "a" * 64)
    with pytest.raises(ValueError, match="must not repeat"):
        load_manifest(step)


def _central_manifest(step, data):
    data["schema"] = 2
    data["backends"] = ["solidcraft"]
    data["cases"][0]["evidence"].pop("mitcad")
    (step / "composition.yml").write_text(json.dumps(data))


def _central_pin(step, image, version, digest):
    pin = {"image": image, "version": version}
    if digest is not None:
        pin["digest"] = digest
    (step / "ci.yml").write_text(
        json.dumps({"schema": 1, "runtimes": {"solidcraft": pin}})
    )
