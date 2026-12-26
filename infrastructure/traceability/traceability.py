#!/usr/bin/env python3
"""Traceability of requirements, architecture and tests.

collect   needs.json + JUnit XML  ->  traceability.json and a Markdown summary
site      dev and main traceability.json  ->  index.html, the project status page

A test result finds its test case through the name of the test function:
``test_tc_unit_001_given_...`` is a result of ``TC-UNIT-001``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path

from status_page import render

TC_IN_NAME = re.compile(r"tc_(unit|int|qa)_(\d{3})(?!\d)", re.IGNORECASE)


# --- Input ---------------------------------------------------------------


def load_needs(path: Path) -> dict[str, dict]:
    """Needs of the current version of a needs.json file, by ID."""
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["versions"][data["current_version"]]["needs"]


def load_results(paths: list[Path]) -> tuple[dict[str, str], list[str]]:
    """Results per test case ID, and the names of tests that name no test case.

    One test case may have several runs (parameters, repeated runs). It passes
    only if all of them pass.
    """
    runs: dict[str, list[str]] = {}
    unnamed: list[str] = []
    files = [f for p in paths for f in (sorted(p.rglob("*.xml")) if p.is_dir() else [p])]
    for file in files:
        for case in ET.parse(file).getroot().iter("testcase"):
            name = case.get("name", "")
            match = TC_IN_NAME.search(name)
            if not match:
                unnamed.append(name)
                continue
            tc_id = f"TC-{match[1].upper()}-{match[2]}"
            if case.find("failure") is not None or case.find("error") is not None:
                result = "fail"
            elif case.find("skipped") is not None:
                result = "not_run"
            else:
                result = "pass"
            runs.setdefault(tc_id, []).append(result)
    return {tc: worst(results) for tc, results in runs.items()}, unnamed


# --- Analysis ------------------------------------------------------------


def worst(results: list[str]) -> str:
    """Combine results: one failure fails, one missing run leaves it open."""
    if not results:
        return "no_test"
    if "fail" in results:
        return "fail"
    if all(r == "pass" for r in results):
        return "pass"
    return "not_run"


def links_to(needs: dict[str, dict], link: str) -> dict[str, list[str]]:
    """Reverse index of a link type: target ID -> IDs of the needs that link to it."""
    index: dict[str, list[str]] = {}
    for need_id, need in needs.items():
        for target in need.get(link) or []:
            index.setdefault(target, []).append(need_id)
    return index


def find_cycles(children: dict[str, list[str]]) -> list[str]:
    """Requirements that refine themselves, directly or through others."""

    def reaches(start: str) -> bool:
        seen, stack = set(), list(children.get(start, []))
        while stack:
            node = stack.pop()
            if node == start:
                return True
            if node not in seen:
                seen.add(node)
                stack.extend(children.get(node, []))
        return False

    return sorted(node for node in children if reaches(node))


def analyse(needs: dict[str, dict], results: dict[str, str], unnamed: list[str]) -> dict:
    """Coverage and results of every item, plus the problems found on the way."""
    by_type = {
        t: {i: n for i, n in sorted(needs.items()) if n["type"] == t} for t in ("brief", "uc", "req", "arch", "tc")
    }
    children = links_to(needs, "refines")
    satisfied_by = links_to(needs, "satisfies")
    verified_by = links_to(needs, "verifies")
    derived_by = links_to(needs, "derives")

    problems = [f"{r} refines itself, directly or through other requirements" for r in find_cycles(children)]
    problems += [f"{tc} has a test result but no test case in docs/tests" for tc in sorted(set(results) - set(needs))]
    problems += [f"Test '{name}' names no test case ID" for name in sorted(set(unnamed))]
    in_cycle = set(find_cycles(children))

    def covered(req: str, index: dict[str, list[str]]) -> bool:
        """Linked directly, or split into parts that are all covered."""
        if index.get(req):
            return True
        parts = [] if req in in_cycle else children.get(req, [])
        return bool(parts) and all(covered(p, index) for p in parts)

    def result_of(item: str) -> str:
        """Result of the item's own tests and of all parts it is split into."""
        found = [results.get(tc, "not_run") for tc in verified_by.get(item, [])]
        parts = [] if item in in_cycle else children.get(item, [])
        found += [result_of(p) for p in parts]
        if "fail" in found:
            return "fail"
        if item in by_type["req"] and not covered(item, verified_by):
            return "no_test"
        return worst(found)

    def base(need_id: str, need: dict) -> dict:
        page = f"{need['docname']}.html#{need_id}" if need.get("docname") else ""
        return {"id": need_id, "title": need["title"], "status": need.get("status") or "", "url": page}

    items = {
        "req": [
            base(i, n)
            | {
                "priority": n.get("priority") or "",
                "refines": n.get("refines") or [],
                "refined_by": children.get(i, []),
                "arch": satisfied_by.get(i, []),
                "tests": verified_by.get(i, []),
                "has_arch": covered(i, satisfied_by),
                "has_test": covered(i, verified_by),
                "result": result_of(i),
            }
            for i, n in by_type["req"].items()
        ],
        "arch": [
            base(i, n)
            | {
                "requirements": n.get("satisfies") or [],
                "tests": verified_by.get(i, []),
                "has_test": bool(verified_by.get(i)),
                "result": result_of(i),
            }
            for i, n in by_type["arch"].items()
        ],
        "tc": [
            base(i, n)
            | {
                "verifies": n.get("verifies") or [],
                "execution": n.get("execution") or "",
                "result": results.get(i, "not_run"),
            }
            for i, n in by_type["tc"].items()
        ],
        "origin": [
            base(i, n) | {"type": n["type"], "requirements": derived_by.get(i, [])}
            for t in ("brief", "uc")
            for i, n in by_type[t].items()
        ],
    }
    return {"metrics": metrics(items), "items": items, "problems": problems}


def metrics(items: dict[str, list[dict]]) -> dict[str, list[int]]:
    """Each metric is [items that meet it, items in total]."""

    def count(kind: str, test) -> list[int]:
        return [sum(1 for i in items[kind] if test(i)), len(items[kind])]

    def origin(kind: str) -> list[int]:
        rows = [i for i in items["origin"] if i["type"] == kind]
        return [sum(1 for i in rows if i["requirements"]), len(rows)]

    return {
        "brief_covered": origin("brief"),
        "uc_covered": origin("uc"),
        "req_arch": count("req", lambda i: i["has_arch"]),
        "req_test": count("req", lambda i: i["has_test"]),
        "req_pass": count("req", lambda i: i["result"] == "pass"),
        "arch_test": count("arch", lambda i: i["has_test"]),
        "arch_pass": count("arch", lambda i: i["result"] == "pass"),
        "tc_pass": count("tc", lambda i: i["result"] == "pass"),
        "tc_fail": count("tc", lambda i: i["result"] == "fail"),
        "tc_not_run": count("tc", lambda i: i["result"] == "not_run"),
    }


# --- Output --------------------------------------------------------------

METRIC_LABELS = {
    "brief_covered": "Brief items covered by a requirement",
    "uc_covered": "Use cases covered by a requirement",
    "req_arch": "Requirements covered by architecture",
    "req_test": "Requirements covered by a test case",
    "req_pass": "Requirements with all tests passing",
    "arch_test": "Architecture elements covered by a test case",
    "arch_pass": "Architecture elements with all tests passing",
    "tc_pass": "Test cases passing",
    "tc_fail": "Test cases failing",
    "tc_not_run": "Test cases without a result",
}


def markdown(report: dict) -> str:
    """Short summary for the terminal and the GitHub job summary."""
    lines = [
        f"### Traceability of {report['channel']} {report['version']} ({report['commit'][:7]})",
        "",
        "| Metric | Count | Share |",
        "|---|---:|---:|",
    ]
    for key, (done, total) in report["metrics"].items():
        share = f"{100 * done // total} %" if total else "no items yet"
        lines.append(f"| {METRIC_LABELS[key]} | {done} / {total} | {share} |")
    if report["problems"]:
        lines += ["", "**Problems**", ""] + [f"- {p}" for p in report["problems"]]
    return "\n".join(lines) + "\n"


def cmd_collect(args: argparse.Namespace) -> int:
    results, unnamed = load_results([p for p in args.junit if p.exists()])
    report = {
        "channel": args.channel,
        "version": args.version,
        "commit": args.commit,
        "generated": datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC"),
    } | analyse(load_needs(args.needs), results, unnamed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(markdown(report))
    if args.strict:
        full = ("brief_covered", "uc_covered", "req_arch", "req_test", "req_pass", "arch_test", "arch_pass")
        gaps = [k for k in full if report["metrics"][k][0] < report["metrics"][k][1]]
        if gaps or report["problems"]:
            print("strict: not complete: " + ", ".join(gaps or ["problems"]), file=sys.stderr)
            return 1
    return 0


def cmd_site(args: argparse.Namespace) -> int:
    reports = {}
    for channel in ("dev", "main"):
        file = args.root / channel / "traceability.json"
        reports[channel] = json.loads(file.read_text(encoding="utf-8")) if file.exists() else None
    (args.root / "index.html").write_text(render(reports, METRIC_LABELS, args.repo_url), encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)

    collect = sub.add_parser("collect", help="write traceability.json")
    collect.add_argument("--needs", type=Path, required=True, help="needs.json of the documentation build")
    collect.add_argument("--junit", type=Path, nargs="*", default=[], help="JUnit XML files or folders")
    collect.add_argument("--out", type=Path, required=True)
    collect.add_argument("--channel", default="local")
    collect.add_argument("--version", default="0.0.0")
    collect.add_argument("--commit", default="unknown")
    collect.add_argument("--strict", action="store_true", help="fail if anything is uncovered or not passing")
    collect.set_defaults(run=cmd_collect)

    site = sub.add_parser("site", help="write index.html from dev/ and main/")
    site.add_argument("--root", type=Path, required=True)
    site.add_argument("--repo-url", required=True)
    site.set_defaults(run=cmd_site)

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
