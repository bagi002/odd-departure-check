---
name: write-requirements
description: Write or change requirements (req) for the ODD monitor. Use it to turn the project brief and the team's use cases into a requirements specification, to add or split a requirement, or to review existing ones for testability and traceability.
---

# Write requirements

The rules, categories, fields and examples are in `docs/docs/process/writing_requirements.rst`.
Read that file first. This skill adds the procedure.

## Read before writing

1. `docs/docs/process/writing_requirements.rst`: the rules
2. `docs/docs/process/project_brief.rst`: the items `PB-…`
3. `docs/requirements/visions/*.rst`: the four views and their use cases `UC-…`
4. `docs/requirements/inputs/odd.json`: the 21 conditions
5. The existing requirements in `docs/requirements/*.rst`

## A. First specification, from the four views

Work in this order and stop where it says so.

1. **Check the views.** If one is not written yet, say so and ask whether to go on without it.
2. **Merge them in a table**, one row for each theme:

   | Theme | Brief items | Use cases | Agreement | Proposal |
   |---|---|---|---|---|

   *Agreement* is one of: all agree, only some mention it, contradiction. A brief item that no
   use case touches gets a row too.
3. **List the decisions the team has to make:** contradictions, missing numbers, themes only one
   person sees. Quote both sides of a contradiction with their IDs. Do not decide it yourself.
4. **STOP.** Show the table and the decisions, and wait for answers.
5. **Write the requirements**, one category page at a time, with `:status: draft`.
6. **Split** what holds more than one statement (see below).
7. **Check coverage** with `make status`, and list every brief item and use case that is still
   open with a reason.

Aim for 15 to 30 requirements, parts not counted.

## B. One requirement

1. Search for a requirement that already says it. Extend or split that one instead of adding a
   duplicate.
2. Find its origin: a brief item, a use case, an ODD condition. No origin means it may not belong
   here, so ask.
3. Write it on the page of its category with the next free number.
4. When you change an approved requirement, set it back to `draft`, and name the architecture
   elements and test cases that link to it, because they may be wrong now.

## Template

```rst
.. req:: <short title, says what is achieved>
   :id: REQ-<CAT>-<NNN>
   :status: draft
   :priority: must | should | could
   :verification: test | measurement | inspection
   :acceptance: <threshold that decides pass or fail>
   :justification: <why this number: source, measurement or physical limit>
   :source: <brief item, ODD condition such as H-03, paper, measurement>
   :derives: PB-…, UC-…
   :refines: REQ-…

   The monitor **shall** <one thing it does, under which condition>.
```

Leave out `:refines:` if it is not a part of another one, and `:justification:` if the acceptance
has no number.

## Splitting

Split when the sentence contains "and", when one half could pass while the other fails, or when
two people would build the halves.

- The parent stays, with the overall statement. Each part has `:refines:` with the parent's ID.
- The parts together say everything the parent says. If not, add the missing part.
- Architecture and test cases link to the parts.
- At most two levels. More means that the parent is a theme, not a requirement.
- A part has one parent. If two parents need it, it is a requirement of its own.

Other relations between requirements go into the text with the ID, such as "in the states of
:need:`REQ-FUN-002`".

## Numbers

A number without a reason is not accepted. If you do not have a source, write the requirement
with the open number marked, and list it for the team:

```rst
   :acceptance: The median lead time is at least TBD seconds.
```

Never fill in a plausible value. `TBD` keeps the requirement in `draft`.

## Before you finish

- [ ] One statement, with "shall" for must and "should" for should and could
- [ ] No vague word: fast, good, robust, reliable, early, sufficient
- [ ] Says what, not how
- [ ] You can name the test that decides it, in one sentence
- [ ] Missing, late and invalid data are covered, not only the happy path
- [ ] The four states are distinct, and missing data never leads to `inside`
- [ ] No requirement changes the ODD, controls the vehicle or uses information a real vehicle does
      not have
- [ ] `make docs` passes
- [ ] You listed: open decisions, every `TBD`, and what is not covered
