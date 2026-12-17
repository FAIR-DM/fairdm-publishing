"""Sphinx settings for the package's documentation.

The site is built on fairdm-docs, which reads the project's name, version, authors and
repository from pyproject.toml and supplies the sphinx-daisyui theme, the extensions and MyST
options. The pages are written by hand and the package is not imported, because the build
needs no FairDM installation beyond what fairdm-docs brings.
"""

from fairdm_docs.conf import *  # noqa: F403

# The package ships no static files of its own, and the logo and icon come from
# fairdm-docs.
html_static_path: list[str] = []

# docs/agents/ configures tooling for automated contributors and is not part of the site.
exclude_patterns.append("agents")  # noqa: F405
