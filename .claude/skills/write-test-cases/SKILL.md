---
name: write-test-cases
description: Specify test cases (tc) and implement them test-first for the ODD monitor. Use it to cover requirements or architecture elements with tests, to write pytest code for a test case, to plan simulation experiments, or to record evidence of tests the pipelines cannot run.
---

# Write test cases

A test case has two halves: the specification in `docs/tests`, and the code in
`src/<package>/test/<level>`. The ID connects them.

**One test = one scenario = one behaviour.**

## 1. Choose the level

| Level | Checks | Page |
|---|---|---|
| `UNIT` | One function or module, without ROS | `docs/tests/unit.rst` |
| `INT` | Topics, message types, rates, behaviour of connected nodes | `docs/tests/integration.rst` |
| `QA` | A requirement on the whole function, in a scenario on Route A or B | `docs/tests/qa.rst` |

Use the lowest level that can prove the behaviour. Performance requirements and detection metrics
are usually `QA`.

## 2. Specify

```rst
.. tc:: <the behaviour as a sentence>
   :id: TC-<UNIT|INT|QA>-<NNN>
   :status: draft
   :verifies: REQ-…, ARC-…
   :execution: ci | evidence
   :metrics: <what is measured, only if something is>
   :pass_criterion: <threshold, taken from the acceptance criterion of the requirement>

   | **GIVEN** <preconditions: map, route, state, parameters, seed>
   | **WHEN** <one action or event>
   | **THEN** <observable result, with numbers>
```

- Every THEN is an assertion that a program can decide.
- The pass criterion is never weaker than the acceptance criterion of the requirement. If they
  disagree, stop and ask.
- For every requirement consider: the normal case, exactly at the limit, just over and just under
  it, and missing, late, NaN and extreme input.
- For the prediction also consider: gradual departure, sudden departure, near miss without a
  departure, no departure at all, injected fault.
- Every requirement and every architecture element needs its own test case. One test case may
  verify a requirement and the element that realises it, if it really checks both.

## 3. Name the code

```text
test_tc_<level>_<number>_given_<precondition>_when_<action>_then_<outcome>
```

```python
def test_tc_unit_001_given_goal_beside_lane_when_checked_then_rejected_off_lane():
    # GIVEN
    lane = straight_lane(length_m=50.0)

    # WHEN
    result = check_goal(goal_beside(lane, offset_m=5.0), [lane])

    # THEN
    assert result.status == "REJECTED"
    assert result.reason == "OFF_LANE"
```

Without the ID in the name, the result reaches no test case and is reported as a problem. Several
runs of one test case use `@pytest.mark.parametrize`. A skipped test does not count as passed.

## 4. Implement test-first

For each test case, in this order:

1. **RED.** Write this one test. Run it and see it fail for the expected reason.
2. **GREEN.** Write just enough code to pass. Unsure how? Return a constant first, and let the next
   test case force the general solution. Sure? Write it directly, and if the test surprises you, go
   back to small steps.
3. Run **all** tests.
4. **REFACTOR** only on green, in small steps: remove duplication, improve names, simplify
   conditions. Run all tests after each step.
5. **Commit:** `#12 feat(monitor): implement TC-UNIT-001 goal beside the lane is rejected`
6. Next test case.

- Never write code before its test, or more than one failing test at a time.
- Never commit on red.
- Never change a test to make it pass. If the test is wrong, the specification is wrong: fix both,
  and say so.
- Order: core logic (`UNIT`), then nodes (`INT`), then the whole function (`QA`).

## 5. Experiments

`QA` test cases that measure something follow `docs/tests/experiment_protocol.rst`. **The protocol
is committed before the first evaluation run.** If it is missing or incomplete, write it first.

- Same scenario, map, parameters and seeds for the monitor and for each baseline.
- At least 10 runs for each condition. Report mean, standard deviation and the 95 % confidence
  interval, never one lucky run.
- "Better" needs a statistical test or intervals that do not overlap.
- Scripts in the repository compute every number.
- Reference labels are built without the monitor, and the monitor never reads them. A test that
  gives the monitor the truth is worthless.
- Report failed runs too.

## 6. Tests the pipelines cannot run

Simulator runs, measurements and inspections have `:execution: evidence`. Run them on a team
machine with `--junitxml`, and commit the file as `docs/tests/evidence/<TC-ID>_<commit>.xml`. The
pull request names the commit, scenario, route, seeds, and where the raw data is.

Never write such a file by hand to make a test case pass. For an inspection, the file records who
inspected what and when.

## Before you finish

- [ ] The test failed before the code existed
- [ ] It fails if the behaviour breaks, not only if the code crashes
- [ ] It depends on no other test, on the clock or on an unseeded random number
- [ ] `make check` passes
- [ ] `make status` shows the test case with a result and lists no problem
