# ODD Departure Check

A runtime monitor for [Autoware](https://autoware.org) that decides whether the vehicle is
inside its operational design domain (ODD) and predicts, early enough to react, that it is
about to leave it.

> How early and how reliably can an ODD departure be predicted from information available on
> board, and what does earlier warning cost in false alarms?

**[Project status](https://bagi002.github.io/odd-departure-check/)** ·
[Documentation of `dev`](https://bagi002.github.io/odd-departure-check/dev/) ·
[Documentation of the last release](https://bagi002.github.io/odd-departure-check/main/)

The project is being set up: there is no monitor to run yet. The next step is the
requirements.

## Start here

1. Read the [project brief](docs/docs/process/project_brief.rst) and the
   [development process](docs/docs/process/development_process.rst).
2. Read [CONTRIBUTING.md](CONTRIBUTING.md): issue, branch, pull request, review.
3. Set up the tools:

   ```bash
   sudo apt install python3-venv graphviz
   make setup
   make docs     # build/docs/html/index.html
   ```

   The tools need Python 3.11 or newer. Ubuntu 22.04 has 3.10, so install a second one there:
   `sudo apt install python3.11-venv`, then `make setup PYTHON=python3.11`.

`make` lists all commands. `make check` runs what the pull request pipeline runs. Docker is
needed once `src/` contains ROS 2 packages.

In VS Code, install the recommended extension ubCode: it previews the documentation and
completes requirement IDs while you type.

## What is where

| Folder | Content |
|---|---|
| `docs/requirements` | Our four views of the project, the requirements, the provided inputs |
| `docs/docs` | Architecture in the arc42 chapters, and how we work (`process/`) |
| `docs/tests` | Test cases, experiment protocol, evidence |
| `src` | ROS 2 packages (a [proposed layout](src/README.md) for now) |
| `infrastructure` | Scripts behind the pipelines, traceability tool, repository rules |
| `.github/workflows` | The pipelines |
| `.claude/skills` | Skills for AI tools, with [AGENTS.md](AGENTS.md) as the context |

## Pipelines

| Pipeline | When | What |
|---|---|---|
| Pull request | Every pull request | Build, static checks, unit, integration and QA tests |
| Nightly | 03:00 Belgrade time | The same on `dev`, then documentation, traceability and publishing |
| Release | Started by hand on `dev` | The same, then `dev` into `main`, a version tag, `main` into `dev`, and publishing |

## Licence of the map data

The lanelet data in `docs/requirements/inputs` comes from the Nishi-Shinjuku Autoware map,
licensed [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), and is used for coursework only.
