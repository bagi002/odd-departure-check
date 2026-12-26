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

The result is one pull request with the requirements, and one comment on it with every
disagreement between the views. The team decides there. Do not stop to ask on the way, except in
step 1.

1. **Check the views.** If one is not written yet, say whose, and ask whether to go on without it.
2. **Compare them**, theme by theme, across the text and the use cases of all four. Sort each theme:

   | What you find | What it is | What you do |
   |---|---|---|
   | Several say the same, maybe in other words | Agreement | One requirement that derives from all their use cases |
   | Each adds something the others leave out | They complete each other | Combine it, split if needed |
   | Only one or some mention it | **Fine, not a disagreement** | Write it like any other |
   | Two statements cannot both be true, or cannot both be built | **Disagreement** | Step 4 |
   | A view contradicts the brief or the ODD | The assignment wins | Follow the assignment, and report it in the comment |

   Test for a disagreement: can one monitor satisfy both? If yes, it is none. Different numbers for
   the same thing, different behaviour in the same situation, and "in scope" against "out of scope"
   are disagreements.
3. **Write the requirements**, one category page at a time, with `:status: draft`. Each one derives
   from the use cases and brief items it comes from. A brief item that no view mentions still needs
   a requirement. Aim for 15 to 30, parts not counted.
4. **Never pick a side.** Write what is undisputed, and put `TBD` where the views differ. If they
   disagree on whether something should exist at all, leave it out. Both cases go into the comment.
5. **Split** what holds more than one statement (see below).
6. **Check coverage** with `make status`. Every brief item and use case is covered, or listed in the
   description with the reason.
7. **Open the pull request** to `dev` with the `write-issue-and-pr` skill. The description says what
   was written and what is not covered.
8. **Add the comment** with the disagreements, using the form below:
   `gh pr comment <number> --body-file disagreements.md`

When the team has answered, work the decisions into the requirements on the same branch, remove the
`TBD`, and answer the comment with what changed. Somebody else approves and merges.

### The comment

```markdown
## Disagreements between our views

Compared: Blagoje, Luka, Marijana, Petar. Found: 2. Please answer below each number.

### 1. What the monitor reports when localization is lost

- **@<login of A>** (UC-…-003): "<short quote>"
- **@<login of B>** (UC-…-002): "<short quote>"

**The conflict:** A wants …, B wants …. One monitor cannot do both, because ….
**Waiting for it:** REQ-ROB-002 (`TBD`)
**To decide:** <one question that can be answered in a sentence>

### 2. …

## Against the assignment

- **@<login>** (UC-…-004) wants …. PB-GRD-03 rules it out, so it is not in the requirements.
```

- Name who disagrees **with whom** and **about what**, for every point. If three say one thing and
  one says another, name all four on their sides.
- Quote with the use case ID, or with the section if there is no use case. Do not paraphrase a
  position into something weaker or stronger.
- You may add a suggestion with its reason, marked as **Suggestion**. The requirement stays `TBD`.
- Most important first: what blocks the most requirements.
- Without a disagreement, still write the comment: what was compared, and that none was found.
- Leave out the section *Against the assignment* if it is empty.

| View | Use cases | GitHub login |
|---|---|---|
| Blagoje | `UC-BLA` | `bagi002` |
| Luka | `UC-LUK` | `r4d0v1c` |
| Marijana | `UC-MAR` | `marijanac14` |
| Petar | `UC-PET` | `resetarp` |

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
with the open number marked, and list it in the pull request:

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
- [ ] Every `TBD` and everything that is not covered is listed in the pull request
- [ ] After a comparison of the views: the comment names who disagrees with whom and about what, and
      nobody is listed for only leaving something out
