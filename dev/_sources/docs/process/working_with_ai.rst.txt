Working with AI
===============

AI tools are allowed. Treat them as an engineering assistant, not as an authority: they can
research, explain, draft and implement, and they can also invent facts or make design
decisions nobody asked for. We stay responsible for every line we hand in, and each of us
must be able to explain it.

What the repository gives an AI
-------------------------------

- ``AGENTS.md`` holds the project context. Claude Code reads it through ``CLAUDE.md``. Give
  it to any other tool at the start of a session.
- ``.claude/skills/`` holds one skill for each kind of writing. Claude Code picks them up by
  itself, or type the name. In another tool, paste the ``SKILL.md``.

.. list-table::
   :header-rows: 1

   * - Skill
     - Use it to
   * - ``/write-requirements``
     - Turn the brief and the use cases into requirements, or add one
   * - ``/write-architecture``
     - Write arc42 chapters, architecture elements and decisions
   * - ``/write-test-cases``
     - Specify test cases and implement them test-first
   * - ``/write-issue-and-pr``
     - Write issues, branches, commits and pull requests

The flow
--------

**Context, scope, criteria, approved plan, execution, verification.**

1. **Context.** Say what the problem is, what exists, what was tried. Add the relevant
   code, logs or documents. Do not expect the tool to guess them.
2. **Scope.** Name the exact task, the files it may touch and the interfaces that must not
   change. Keep research, design and implementation separate.
3. **Criteria.** Say what a complete answer contains: output format, requirement IDs, edge
   cases, failure handling.
4. **Plan.** Ask for the plan first, correct it, then approve it.
5. **Execute** in small steps and look at each result.
6. **Verify** against the criteria: run the tests, check the references yourself.

Wording
-------

- Be measurable. Instead of "improve performance", give the metric, the baseline and how it
  is measured.
- Say what to do instead of only what to avoid: "keep the public interface and change only
  the handler".
- Describe failure too: invalid input, timeouts, recovery, error messages.
- Keep MUST and NEVER for what is really critical.
- Be exact with destructive words. "Cut" can mean delete or hide, "update" can mean amend or
  rewrite.

Limits
------

- Name the sources it may use. Prefer official documentation, and ask for facts and
  assumptions to be marked as such.
- Ask for approval before it deletes, rewrites or deploys anything.
- Never share credentials or confidential data.
- It does not know the latest state of the repository unless you give it.
- We make the architectural decisions. The tool compares options, and implements the design
  we approved.
- Ask it to say "I am not sure" rather than guess, and never to invent numbers, studies or
  citations. A plausible answer is not proof.

Say where it was used
---------------------

The final report must state where and how AI was used. Fill in the *AI assistance* section of
every pull request, and the report can be written from those.
