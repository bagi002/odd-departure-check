"""Tests of the traceability tool. They are tooling tests, so they name no test case."""

import json

import pytest
import traceability as t


def need(kind, **links):
    return {"type": kind, "title": kind, "docname": "page", **links}


NEEDS = {
    "PB-IMP-01": need("brief"),
    "PB-IMP-02": need("brief"),
    "UC-BLA-001": need("uc"),
    # Split into 002 and 003, nothing links to it directly.
    "REQ-FUN-001": need("req", derives=["PB-IMP-01", "UC-BLA-001"]),
    "REQ-FUN-002": need("req", refines=["REQ-FUN-001"]),
    "REQ-FUN-003": need("req", refines=["REQ-FUN-001"]),
    "ARC-BLK-001": need("arch", satisfies=["REQ-FUN-002"]),
    "ARC-BLK-002": need("arch", satisfies=["REQ-FUN-003"]),
    "TC-UNIT-001": need("tc", verifies=["REQ-FUN-002", "ARC-BLK-001"]),
    "TC-QA-001": need("tc", verifies=["REQ-FUN-003"]),
}
ALL_PASS = {"TC-UNIT-001": "pass", "TC-QA-001": "pass"}


def item(report, item_id):
    return next(i for rows in report["items"].values() for i in rows if i["id"] == item_id)


def without(*ids):
    return {i: n for i, n in NEEDS.items() if i not in ids}


def test_split_requirement_is_covered_when_all_its_parts_are():
    parent = item(t.analyse(NEEDS, ALL_PASS, []), "REQ-FUN-001")
    assert (parent["has_arch"], parent["has_test"], parent["result"]) == (True, True, "pass")


def test_split_requirement_is_uncovered_when_one_part_is():
    parent = item(t.analyse(without("ARC-BLK-002", "TC-QA-001"), ALL_PASS, []), "REQ-FUN-001")
    assert (parent["has_arch"], parent["has_test"], parent["result"]) == (False, False, "no_test")


def test_failure_of_a_part_fails_the_split_requirement():
    report = t.analyse(NEEDS, ALL_PASS | {"TC-QA-001": "fail"}, [])
    assert item(report, "REQ-FUN-001")["result"] == "fail"
    assert item(report, "REQ-FUN-002")["result"] == "pass"


def test_failure_is_reported_even_if_another_part_has_no_test():
    report = t.analyse(without("TC-QA-001"), {"TC-UNIT-001": "fail"}, [])
    assert item(report, "REQ-FUN-001")["result"] == "fail"


def test_test_case_without_a_result_is_not_a_pass():
    report = t.analyse(NEEDS, {"TC-UNIT-001": "pass"}, [])
    assert item(report, "TC-QA-001")["result"] == "not_run"
    assert item(report, "REQ-FUN-001")["result"] == "not_run"


def test_architecture_needs_its_own_test():
    report = t.analyse(NEEDS, ALL_PASS, [])
    assert item(report, "ARC-BLK-001")["result"] == "pass"
    assert item(report, "ARC-BLK-002")["result"] == "no_test"
    assert report["metrics"]["arch_test"] == [1, 2]


def test_metrics_count_origins():
    metrics = t.analyse(NEEDS, ALL_PASS, [])["metrics"]
    assert metrics["brief_covered"] == [1, 2]
    assert metrics["uc_covered"] == [1, 1]
    assert metrics["req_pass"] == [3, 3]


def test_requirements_that_refine_each_other_are_a_problem():
    needs = {
        "REQ-FUN-001": need("req", refines=["REQ-FUN-002"]),
        "REQ-FUN-002": need("req", refines=["REQ-FUN-001"]),
    }
    report = t.analyse(needs, {}, [])
    assert len(report["problems"]) == 2
    assert item(report, "REQ-FUN-001")["result"] == "no_test"


def test_results_that_match_no_test_case_are_problems():
    report = t.analyse(NEEDS, {"TC-UNIT-099": "pass"}, ["test_something"])
    assert "TC-UNIT-099" in report["problems"][0]
    assert "test_something" in report["problems"][1]


JUNIT = """<testsuites><testsuite>
<testcase name="test_tc_unit_001_given_a_when_b_then_c[1]"/>
<testcase name="test_tc_unit_001_given_a_when_b_then_c[2]"><failure/></testcase>
<testcase name="test_tc_int_002_given_a_when_b_then_c"><error/></testcase>
<testcase name="test_tc_qa_003_given_a_when_b_then_c"><skipped/></testcase>
<testcase name="test_tc_qa_004_given_a_when_b_then_c"/>
<testcase name="test_tc_qa_0051_typo"/>
</testsuite></testsuites>"""


def test_junit_results_are_combined_per_test_case(tmp_path):
    (tmp_path / "unit").mkdir()
    (tmp_path / "unit" / "a.xml").write_text(JUNIT)
    results, unnamed = t.load_results([tmp_path])
    assert results == {"TC-UNIT-001": "fail", "TC-INT-002": "fail", "TC-QA-003": "not_run", "TC-QA-004": "pass"}
    assert unnamed == ["test_tc_qa_0051_typo"]


@pytest.fixture
def needs_file(tmp_path):
    file = tmp_path / "needs.json"
    file.write_text(json.dumps({"current_version": "1", "versions": {"1": {"needs": NEEDS}}}))
    return file


def test_strict_fails_while_anything_is_open(needs_file, tmp_path):
    args = ["collect", "--needs", str(needs_file), "--out", str(tmp_path / "t.json")]
    assert t.main(args) == 0
    assert t.main([*args, "--strict"]) == 1


def test_status_page_shows_both_channels(needs_file, tmp_path):
    for channel in ("dev", "main"):
        out = tmp_path / channel / "traceability.json"
        t.main(["collect", "--needs", str(needs_file), "--out", str(out), "--channel", channel, "--version", "1.2.3"])
    t.main(["site", "--root", str(tmp_path), "--repo-url", "https://example.org/repo"])
    page = (tmp_path / "index.html").read_text()
    assert 'href="dev/index.html"' in page and 'href="main/index.html"' in page
    assert 'href="dev/page.html#REQ-FUN-001"' in page


@pytest.mark.parametrize("existing", [[], ["dev"]])
def test_status_page_works_before_the_first_release(needs_file, tmp_path, existing):
    for channel in existing:
        t.main(["collect", "--needs", str(needs_file), "--out", str(tmp_path / channel / "traceability.json")])
    t.main(["site", "--root", str(tmp_path), "--repo-url", "https://example.org/repo"])
    assert "Nothing published yet" in (tmp_path / "index.html").read_text()


def test_titles_are_escaped(tmp_path):
    needs = {"REQ-FUN-001": need("req") | {"title": "<script>alert(1)</script>"}}
    report = t.analyse(needs, {}, []) | {"channel": "dev", "version": "1", "commit": "abc", "generated": "now"}
    page = t.render({"dev": report, "main": None}, t.METRIC_LABELS, "https://example.org/repo")
    assert "<script>" not in page
