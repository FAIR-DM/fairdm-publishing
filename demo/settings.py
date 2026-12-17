"""Settings for the demo portal: a FairDM portal with fairdm_publishing installed.

Run it with ``DJANGO_SETTINGS_MODULE=demo.settings``. These are development settings and are
not meant for a deployed portal.
"""

import os
from pathlib import Path

import fairdm

# Development-shaped, so it says so: an unset DJANGO_ENV resolves to production, which refuses to
# boot on this configuration.
os.environ.setdefault("DJANGO_ENV", "development")

# Read before ``setup()``, which rebinds ``__file__`` while it applies each settings layer.
VOCABULARY_FILES = Path(__file__).resolve().parent / "vocabularies"

fairdm.setup(apps=["demo"], addons=["fairdm_publishing"])

ROOT_URLCONF = "demo.urls"

DEBUG = True
ALLOWED_HOSTS = ["*"]
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# FairDM's own vocabularies, loaded from the copies in this directory so that neither the demo
# nor the test suite fetches anything over the network.
CONTROLLED_VOCABULARIES = {
    slug: {"source": VOCABULARY_FILES / f"{slug}.ttl"}
    for slug in (
        "contributor-roles",
        "date-types",
        "description-types",
        "identifier-types",
        "organization-types",
        "project-status",
        "relation-types",
        "sample-relation-types",
        "sample-status",
    )
}
