# fairdm-publishing

[![Tests](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/tests.yml/badge.svg)](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/tests.yml)
[![Build](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/build.yml/badge.svg)](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/build.yml)
[![Docs](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/docs.yml/badge.svg)](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/docs.yml)
[![Publish](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/publish.yml/badge.svg)](https://github.com/FAIR-DM/fairdm-publishing/actions/workflows/publish.yml)
[![Coverage](https://codecov.io/gh/FAIR-DM/fairdm-publishing/branch/main/graph/badge.svg)](https://codecov.io/gh/FAIR-DM/fairdm-publishing)
[![PyPI](https://img.shields.io/pypi/v/fairdm-publishing)](https://pypi.org/project/fairdm-publishing/)
[![Development status](https://img.shields.io/pypi/status/fairdm-publishing)](https://pypi.org/project/fairdm-publishing/)
[![Python](https://img.shields.io/pypi/pyversions/fairdm-publishing)](https://pypi.org/project/fairdm-publishing/)
[![Django](https://img.shields.io/pypi/djversions/fairdm-publishing)](https://pypi.org/project/fairdm-publishing/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Licence](https://img.shields.io/github/license/FAIR-DM/fairdm-publishing)](https://github.com/FAIR-DM/fairdm-publishing/blob/main/LICENSE)

A FairDM add-on for formal publication of a portal's datasets and samples through DOI and IGSN
registration services.

> **Status: planning.** The package is a scaffold. It installs and does nothing yet.

## Why

A FairDM portal does not register DOIs or IGSNs. Registering one is reserved for members of an
agency such as DataCite, or for the services those members run, so a portal cannot offer formal
publication on its own. What it can do is hand a dataset or a sample to a registration service in
a form that service accepts.

`fairdm-publishing` is the add-on a portal installs when it wants that. It will write a record's
metadata in the format a service accepts, let the portal's developer choose the service and
customise what happens after a user asks for publication, guide the user through it, and keep
track of the identifier the service issues.

Several projects already cover parts of this, such as writing DataCite XML or talking to
DataCite's API. None provides a publication workflow for FairDM or for Django in general. The
[design notes](https://github.com/FAIR-DM/fairdm-publishing/blob/main/docs/developer/brainstorm.md) list what exists, how this package relates to it, and the
questions still open.

## Scope & philosophy

**What it is.** Formal publication of FairDM datasets and samples through registration services:

- Metadata written in the formats the services accept.
- A guided workflow on the dataset or sample page.
- Tracking of the identifier a service issues, on the record it was issued for.

**What it deliberately is not.**

- **Not a registration agency.** It never issues an identifier itself. A registration service
  does, and this package talks to it.
- **Not FairDM's own publishing.** FairDM's peer-reviewed release of a dataset within a portal
  stays in FairDM. Formal publication is a separate step that follows it.
- **Not a packager of files.** Packaging a dataset's files into an archive for a service is
  FairDM's job.

**Tie-break principles**, when a design choice is contested:

1. **The registration service's rules win over convenience.** If a service rejects a record, the
   record is wrong, however awkward the rule.
2. **A portal developer configures and never forks.** Choosing a service, changing a template or
   adding a value to the record is a setting or a hook, not a change to this package's code.
3. **One agency's format lives here and never in FairDM.** Conversion code that belongs to a
   single registration agency is kept in this package, so no portal carries the code of an agency
   it does not use.

## Requirements

- Python 3.13
- Django 6.0
- FairDM 0.10 or later

## Installation

```bash
pip install fairdm-publishing
```

`fairdm-publishing` does not install FairDM, because your portal already depends on it and pins
its own version.

In your portal's settings, list `fairdm_publishing` as an add-on:

```python
# settings.py
import fairdm

fairdm.setup(addons=["fairdm_publishing"])
```

The package has no models yet, so there is nothing to migrate.

## Demo

The `demo/` directory is a FairDM portal with the add-on installed, for trying the package out as
it grows. [Set up a development environment](docs/contributing/set-up.md) shows how to run it.

## Documentation

The documentation is built with [fairdm-docs](https://github.com/FAIR-DM/fairdm-docs) and lives in
[docs/](docs/index.md). To build the site locally:

```bash
uv sync --group docs
uv run --no-sync sphinx-build -E -W -b html docs docs/_build
```

## Contributing

See [docs/contributing/](docs/contributing/index.md).

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Licence

MIT. See [LICENSE](LICENSE).
