"""Settings a portal receives from listing fairdm_publishing as an add-on.

Installs the app that carries the package's configuration. The package adds no models
yet, so listing it changes nothing a portal's users see.
"""

INSTALLED_APPS = [
    *INSTALLED_APPS,  # type: ignore[has-type]  # noqa: F821
    "fairdm_publishing.apps.PublishingConfig",
]
