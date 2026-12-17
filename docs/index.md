# FairDM Publishing

FairDM Publishing is an add-on for FairDM portals that hands a dataset or a sample to a
registration service, such as DataCite for a DOI or an IGSN service for a sample, in a form that
service accepts. FairDM portals do not register identifiers themselves, because registering one
is reserved for members of an agency and for the services those members run.

## Features

The package is at the scaffold stage and has no features yet. The
[design notes](brainstorm.md) describe what it is meant to cover:

- Writing a record's metadata in the format a registration service accepts.
- Letting a portal's developer choose the registration service and customise what happens after
  a user asks for publication.
- A guided workflow on the dataset or sample page.
- Tracking the identifier a service issues, through the states the service gives it.

## Requirements

- Python 3.13
- Django 6.0
- FairDM 0.10 or later

## Installation

```bash
pip install fairdm-publishing
```

Then list the package as an add-on in your portal's settings:

```python
# settings.py
import fairdm

fairdm.setup(addons=["fairdm_publishing"])
```

The [installation page](developer/installation.md) says what each step sets up.

## Example

The repository's `demo/` directory is a FairDM portal with the add-on installed. Run it to see
the package in a portal. [Set up a development environment](contributing/set-up.md) shows how.

## Next steps

- [Developer guide](developer/index.md): install the add-on in a portal.
- [Reference](reference/index.md): what the package makes public.
- [Design notes](brainstorm.md): what the package is for, what exists already, and the open
  questions.

## About the project

- [Changelog](https://github.com/FAIR-DM/fairdm-publishing/blob/main/CHANGELOG.md): what changed in each release.

## Support

Report a problem or ask a question in the
[issue tracker](https://github.com/FAIR-DM/fairdm-publishing/issues).

## Licence

MIT. See [LICENSE](https://github.com/FAIR-DM/fairdm-publishing/blob/main/LICENSE).

```{toctree}
:hidden:

Home <self>
developer/index
reference/index
Design notes <brainstorm>
contributing/index
Changelog <https://github.com/FAIR-DM/fairdm-publishing/blob/main/CHANGELOG.md>
```
