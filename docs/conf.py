"""Sphinx configuration. The need types, fields and links live in ubproject.toml."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/bagi002/odd-departure-check"

project = "ODD Departure Check"
author = "ODD Departure Check team"
project_copyright = "2026, ODD Departure Check team"
release = version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()

# "dev" and "main" are set by the pipelines, "local" is a build on your machine.
channel = os.environ.get("DOCS_CHANNEL", "local")

extensions = [
    "sphinx_needs",
    "sphinxcontrib.mermaid",
    "sphinx_copybutton",
    "sphinx_design",
]
exclude_patterns = ["_build"]
nitpicky = True

# --- Sphinx-Needs ---
needs_from_toml = "ubproject.toml"
needs_css = "modern.css"
graphviz_output_format = "svg"
mermaid_height = "auto"

# --- HTML ---
html_theme = "furo"
html_title = "ODD Departure Check"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_logo = "_static/logo.svg"
html_favicon = "_static/logo.svg"
html_last_updated_fmt = "%Y-%m-%d %H:%M"
html_show_sphinx = False
html_theme_options = {
    "source_repository": REPO_URL,
    "source_branch": "dev",
    "source_directory": "docs/",
    "light_css_variables": {
        "color-brand-primary": "#1757ac",
        "color-brand-content": "#1757ac",
    },
    "dark_css_variables": {
        "color-brand-primary": "#84b9f3",
        "color-brand-content": "#84b9f3",
    },
}
if channel == "dev":
    html_theme_options["announcement"] = (
        "Development documentation, rebuilt from <code>dev</code> every night. "
        '<a href="https://bagi002.github.io/odd-departure-check/">Project status</a>'
    )
elif channel == "main":
    html_theme_options["announcement"] = (
        f"Released documentation, version {release}. "
        '<a href="https://bagi002.github.io/odd-departure-check/">Project status</a>'
    )
