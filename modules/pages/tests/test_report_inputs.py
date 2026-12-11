"""Verify exact historical report selection independently of rendering."""

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.test_reports import read_test_reports


def test_report_inventory_excludes_other_steps_and_coverage(tmp_path, monkeypatch):
    root = "step0123/tests/"
    artifacts = {
        root + "z.xml": '<testsuite tests="4" failures="1" errors="1" skipped="1"/>',
        root + "a.xml": '<testsuite tests="2" failures="0" errors="0" skipped="0"/>',
        root + "coverage.xml": '<coverage line-rate="0.625"/>',
        root + "nested/coverage.xml": "not a JUnit report",
        root + "notes.txt": "not a report",
        "step0122/tests/other.xml": "unrelated",
    }
    reader = GitSource(tmp_path)
    reads = []

    def read(revision, path):
        assert revision == "exact-build"
        reads.append(path)
        return artifacts[path]

    monkeypatch.setattr(reader, "read", read)
    result = read_test_reports(reader, "exact-build", "step0123", set(artifacts))
    assert [path for path, _ in result.reports] == [root + "a.xml", root + "z.xml"]
    assert result.counts == (3, 2, 1)
    assert result.coverage == "62.5%"
    assert reads == [root + "a.xml", root + "z.xml", root + "coverage.xml"]
    absent = read_test_reports(reader, "exact-build", "step0124", set(artifacts))
    assert absent.reports == ()
    assert absent.counts == (0, 0, 0)
    assert absent.coverage == "Unavailable"
