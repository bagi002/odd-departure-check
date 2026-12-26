"""The documentation build must reject items that break the rules in docs/ubproject.toml."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

GOOD = """
Sample
======

.. uc:: A use case
   :id: UC-BLA-001
   :actor: Engineer

   Text.

.. req:: Parent
   :id: REQ-FUN-001
   :priority: must
   :verification: test
   :acceptance: Every goal gets exactly one answer.
   :source: Example
   :derives: UC-BLA-001

   Text.

.. req:: Part
   :id: REQ-FUN-002
   :priority: must
   :verification: measurement
   :acceptance: The answer arrives within 100 ms.
   :justification: Planning starts after 200 ms.
   :source: Example
   :refines: REQ-FUN-001

   Text.

.. arch:: Checker
   :id: ARC-BLK-001
   :satisfies: REQ-FUN-002

   Text.

.. tc:: Checked
   :id: TC-UNIT-001
   :verifies: REQ-FUN-002, ARC-BLK-001
   :execution: ci
   :pass_criterion: The answer is REJECTED.

   Text.
"""

BROKEN = {
    "requirement without acceptance": ("   :acceptance: Every goal gets exactly one answer.\n", ""),
    "requirement without source": ("   :source: Example\n   :derives:", "   :derives:"),
    "number without justification": ("   :justification: Planning starts after 200 ms.\n", ""),
    "unknown priority": (":priority: must\n   :verification: test", ":priority: high\n   :verification: test"),
    "link to nothing": (":refines: REQ-FUN-001", ":refines: REQ-FUN-099"),
    "wrong ID format": (":id: UC-BLA-001", ":id: UC-1"),
    "duplicate ID": (":id: REQ-FUN-002", ":id: REQ-FUN-001"),
    "architecture without requirement": ("   :satisfies: REQ-FUN-002\n", ""),
    "architecture that satisfies a use case": (":satisfies: REQ-FUN-002", ":satisfies: UC-BLA-001"),
    "test case without a target": ("   :verifies: REQ-FUN-002, ARC-BLK-001\n", ""),
}


def build(tmp_path: Path, text: str) -> subprocess.CompletedProcess:
    docs = tmp_path / "docs"
    docs.mkdir()
    for name in ("conf.py", "ubproject.toml", "needs_rules.json"):
        shutil.copy(ROOT / "docs" / name, docs)
    shutil.copytree(ROOT / "docs" / "_static", docs / "_static")
    shutil.copy(ROOT / "VERSION", tmp_path)
    (docs / "index.rst").write_text(text, encoding="utf-8")
    command = [
        sys.executable,
        "-m",
        "sphinx",
        "-W",
        "-q",
        "--keep-going",
        "-b",
        "needs",
        str(docs),
        str(tmp_path / "out"),
    ]
    return subprocess.run(command, capture_output=True, text=True, check=False)


def test_correct_items_build(tmp_path):
    result = build(tmp_path, GOOD)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("name", BROKEN)
def test_broken_items_fail_the_build(tmp_path, name):
    old, new = BROKEN[name]
    text = GOOD.replace(old, new, 1)
    assert text != GOOD
    assert build(tmp_path, text).returncode != 0
