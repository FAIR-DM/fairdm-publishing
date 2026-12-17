"""Settings for the test suite: a FairDM portal with fairdm_publishing installed."""

import os
from pathlib import Path

import fairdm

# Development-shaped, so it says so: an unset DJANGO_ENV resolves to production, which refuses to
# boot on this configuration.
os.environ.setdefault("DJANGO_ENV", "development")

# Read before ``setup()``, which rebinds ``__file__`` while it applies each settings layer.
VOCABULARY_FILES = Path(__file__).resolve().parent.parent / "demo" / "vocabularies"

# The demo app supplies the concrete sample type that FairDM's pages need.
fairdm.setup(apps=["demo"], addons=["fairdm_publishing"])

ROOT_URLCONF = "demo.urls"

# FairDM's own vocabularies, read from the copies the demo ships so the suite never fetches them
# over the network.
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
