# Installation

This page adds fairdm-publishing to a FairDM portal. The package is at the scaffold stage, so
installing it changes nothing a portal's users see.

## Install the package

```bash
pip install fairdm-publishing
```

The package does not install FairDM, because your portal already depends on it and pins its own
version. It needs FairDM 0.10 or later.

## List the add-on in your settings

Add `fairdm_publishing` to the `addons` of your portal's `fairdm.setup()` call:

```python
# settings.py
import fairdm

fairdm.setup(
    apps=["myportal"],
    addons=["fairdm_publishing"],
)
```

Listing the add-on installs the `fairdm_publishing` app and applies the settings the package
declares. Replace `myportal` with your own app.

## Check the install

Start your portal. `python manage.py check` reports no problem, and
`python manage.py showmigrations fairdm_publishing` lists nothing, because the package has no
models yet.
