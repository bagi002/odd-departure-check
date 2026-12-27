# Context for AI assistants

## The project

An MSc project (8 weeks, team of four): a ROS 2 component that supervises Autoware. It decides
whether the vehicle is inside its operational design domain (ODD) and predicts that it is
about to leave it, with a probability and enough lead time to react.

Research question: how early and how reliably can an ODD departure be predicted from on-board
information, and what does earlier warning cost in false alarms?

**Current state:** infrastructure only. The team first writes four views of the project
(`docs/requirements/visions/`), then requirements, then architecture, then code.

## Where to look

| Need | File |
|---|---|
| The assignment as numbered items (`PB-…`) | `docs/docs/process/project_brief.rst` |
| Stages, deliverables, milestones, experiment rules | `docs/docs/process/development_process.rst` |
| Rules for requirements | `docs/docs/process/writing_requirements.rst` |
| How this team uses AI | `docs/docs/process/working_with_ai.rst` |
| Map, geofence, routes, poses, ROS commands | `docs/docs/process/test_environment.rst` |
| The ODD (21 conditions) | `docs/requirements/inputs/odd.json` |
| Need types, fields, links, ID formats | `docs/ubproject.toml` |
| Workflow, commits, reviews, releases | `CONTRIBUTING.md` |
| Pipeline scripts and repository rules | `infrastructure/README.md` |

## Skills

Load the matching skill from `.claude/skills/<name>/SKILL.md` before you write:

| Task | Skill |
|---|---|
| Requirements, use cases into requirements | `write-requirements` |
| arc42 chapters, architecture elements, decisions | `write-architecture` |
| Test cases and test code | `write-test-cases` |
| Issues, branches, commits, pull requests | `write-issue-and-pr` |

## Data model

Documentation is reStructuredText with Sphinx-Needs. Items link upwards, the reverse direction
is generated:

| Item | ID | Links to |
|---|---|---|
| Brief item `brief` | `PB-IMP-01` | |
| Use case `uc` | `UC-BLA-001` (BLA, LUK, MAR, PET) | |
| Requirement `req` | `REQ-FUN-001` (FUN, INT, PRF, CFG, ROB, LOG, REP) | `derives` → `brief`, `uc`; `refines` → parent `req` |
| Architecture `arch` | `ARC-BLK-001` (BLK, INT, RUN, DEP, CON) | `satisfies` → `req` |
| Decision `adr` | `ADR-001` | `decides` → `req`, `arch` |
| Test case `tc` | `TC-UNIT-001` (UNIT, INT, QA) | `verifies` → `req`, `arch` |

- Every requirement needs architecture and a test case. Every architecture element needs a test
  case of its own.
- A split requirement is covered when all its parts are.
- `test_tc_unit_001_given_…_when_…_then_…` is the code of `TC-UNIT-001`.
- IDs are never reused or renumbered. Find the last one with
  `grep -hoE ":id: REQ-FUN-[0-9]{3}" docs/requirements/*.rst | sort | tail -1`. Architecture is in
  `docs/docs/*.rst`, test cases are in `docs/tests/*.rst`. IDs in code blocks are fictional
  examples.

## Rules of the assignment

- NEVER change the files in `docs/requirements/inputs`. If a condition cannot be monitored,
  document the gap.
- The monitor NEVER sees reference labels or injected truth, only what a real vehicle would
  see. Keep that code in separate packages.
- The monitor reports `inside`, `departure expected`, `outside` or `cannot be determined`.
  Missing data is never reported as `inside`.
- The monitor signals. It does not control the vehicle.
- All experiments use Route A and Route B on the provided map.
- Thresholds and topic names are ROS 2 parameters.

## How to work here

- Everything in the repository is in English, in plain and short sentences.
- Propose a plan first when the task changes requirements, architecture or several files, and
  wait for approval. Architectural decisions belong to the team. Exception: writing requirements
  from the four views goes straight to a pull request, which is where the team decides.
- If something important is missing or ambiguous, ask, one question at a time. If you are not
  sure, say so.
- Mark what you assume. Verify topic names, message types and versions against the installed
  Autoware or its documentation, or write that they are unverified.
- Never invent numbers, measurements, results or references. A number needs a source.
- Do not approve on behalf of the team: new requirements and architecture start as `draft`.
- Work on a branch from `dev`. Never push to `dev` or `main`, and never start a release unless
  asked.
- Delete a local branch once its pull request is merged, and check the merge with `gh pr view`
  first. Never delete a branch that is not merged without asking.
- When a change makes a document untrue, fix the document in the same change.

## Commands

```bash
make setup    # .venv with all tools
make docs     # documentation, every warning is an error
make status   # documentation and traceability summary
make check    # everything the pull request pipeline runs
```

Run `make docs` after every change of the documentation and `make check` before you call
something done. Output goes to `build/`, which is not committed.
