"""Source test catalog retains authored intent without executing test modules."""

from forge_dev_tools.test_catalog import build_test_catalog


def test_catalog_preserves_unmarked_and_missing_description(tmp_path):
    product = tmp_path / "tests/unit/test_demo.py"
    product.parent.mkdir(parents=True)
    product.write_text(
        '"""Boundary."""\n'
        "raise RuntimeError('must never import')\n"
        "def test_legacy():\n"
        "    assert 2 == 2\n"
        "class TestNested:\n"
        "    def test_scenario(self, fixture):\n"
        '        """Intent.\n\n'
        "        Given: a value\n"
        "        When: observed\n"
        '        Then: independently known value."""\n'
        "        def helper():\n"
        "            assert False\n"
        "        assert fixture == 4\n"
        "        with pytest.raises(ValueError):\n"
        "            int('bad')\n"
    )
    tooling = tmp_path / "modules/example/tests/test_tools.py"
    tooling.parent.mkdir(parents=True)
    tooling.write_text("def test_tool(): pass\n")
    catalog = build_test_catalog(tmp_path, [])
    assert len(catalog) == 2
    rows = catalog["tests-unit-test-demo-py"]["definitions"]
    assert rows[0]["logical_id"] is None
    assert rows[0]["purpose"] == ""
    assert rows[0]["scenario"] == {}
    assert rows[1]["function"] == "TestNested::test_scenario"
    assert rows[1]["arguments"] == ["fixture"]
    assert rows[1]["scenario"]["then"] == "independently known value."
    assert [r["expression"] for r in rows[1]["assertions"]] == ["fixture == 4"]
    assert rows[1]["other_checks"][0]["expression"] == "pytest.raises(ValueError)"
    assert catalog["modules-example-tests-test-tools-py"]["group"] == "tooling"


def test_given_first_is_not_a_purpose(tmp_path):
    path = tmp_path / "tests/test_given_first.py"
    path.parent.mkdir()
    path.write_text(
        'def test_given():\n    """Given: A\n    When: B\n    Then: C."""\n'
    )
    row = build_test_catalog(tmp_path, [])["tests-test-given-first-py"]["definitions"][
        0
    ]
    assert row["purpose"] == ""
    assert row["scenario"] == {"given": "A", "when": "B", "then": "C."}
