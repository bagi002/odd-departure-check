---
name: write-architecture
description: Write or change the arc42 architecture documentation of the ODD monitor. Use it for chapters 1 to 12 in docs/docs, architecture elements (arch), diagrams, interface and parameter tables, trade studies and decision records (adr).
---

# Write architecture

The architecture is deliverable D2 and follows arc42, one file for each chapter in `docs/docs`.
It must be detailed enough that somebody else could build the monitor from it.

## Read before writing

1. `docs/requirements/*.rst`: every element exists because of a requirement
2. `docs/docs/index.rst`: which chapter holds which part of D2
3. The chapters that exist, so that names stay the same everywhere
4. `docs/docs/02_constraints.rst`: what is fixed

If there are no approved requirements for what you design, say so before you go on.

## Procedure

1. Work on **one chapter at a time**, and stop for a review after each.
2. Start with the decisions, not with prose: name the options, compare them against criteria, let
   the team choose. Record the choice as an ADR.
3. Replace the "To be written" box with content. Remove the box when everything it lists is there.
4. Verify topic names, message types and rates against the installed Autoware
   (`ros2 topic list`, `ros2 interface show`) or its documentation of our version. If you cannot,
   write *unverified* next to the name.
5. Run `make status`, and list the requirements without architecture.

Good order: 3 context, 9 trade study and first decisions, 4 strategy, 5 building blocks with the
ODD mapping, 6 runtime, 8 concepts, 7 deployment, then 1, 10, 11 and 12 brought up to date.

## Architecture elements

```rst
.. arch:: <name of the module, interface or behaviour>
   :id: ARC-<BLK|INT|RUN|DEP|CON>-<NNN>
   :status: draft
   :satisfies: REQ-…, REQ-…

   **Responsibility:** one sentence.

   **Input:** … **Output:** …

   **On missing or invalid input:** …
```

- One responsibility for each building block. If it needs "and", make it two.
- An element satisfies at least one requirement. Without one, it is not needed, or a requirement is
  missing.
- Link to the parts of a split requirement, not to the parent.
- Every element needs its own test case. If you cannot imagine a test, the element is too vague.

## What the chapters must contain

- **3 Context:** a diagram of the monitor and its neighbours in Autoware, with the topics.
- **5 Building blocks:** a diagram of the modules and the data between them, and three tables:

  | Table | Columns |
  |---|---|
  | ODD mapping, 21 rows | condition, observed / estimated / not monitored, source of the value, uncertainty, delay, reason |
  | Interfaces | name, message type, direction, rate, QoS, frame, units |
  | Parameters | name, default, unit, valid range, meaning |

- **6 Runtime:** a state diagram with every transition and its hysteresis, sequence diagrams, and
  what happens when an input is late or missing.
- **9 Decisions:** at least one trade study of two or more designs.

## Diagrams

Mermaid, with an `:alt:` text that says what the diagram shows. Use the C4 levels: context in
chapter 3, building blocks in chapter 5. Use the names of the `arch` elements, and put the topic
or data on every arrow. One message for each diagram, at most about ten boxes.

```rst
.. mermaid::
   :alt: The input stage feeds the estimators, …

   flowchart LR
     input["Input validation"] -- "checked values" --> estimators["Estimators"]
```

## Decision records

```rst
.. adr:: <the decision as a statement>
   :id: ADR-<NNN>
   :status: proposed
   :decides: ARC-…, REQ-…

   **Context:** the problem, and what makes it hard.

   **Options:** each one with its strengths and weaknesses. For a trade study, a table of options
   against criteria such as accuracy, latency, complexity and safety.

   **Decision:** what we chose, and the reason that decided it.

   **Consequences:** what gets easier, what gets harder, what we have to check later.
```

You write `proposed`. The team sets `accepted`. A later decision does not rewrite an old one: the
old one becomes `superseded` and names its successor.

## Before you finish

- [ ] No arrow or dependency leads from reference labels or injected truth to the monitor
- [ ] The monitor signals and does not control
- [ ] Each interface has its unit, frame, rate, and behaviour when data is missing
- [ ] Context diagram, building blocks and tables use the same names
- [ ] No invented topic, rate or number, and assumptions are marked
- [ ] New terms are in chapter 12, new risks in chapter 11
- [ ] `make docs` passes
