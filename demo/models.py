"""The demo portal's one sample type.

FairDM's base ``Sample`` cannot be created directly, so a portal defines at least one concrete
sample type. This one carries a single field, which is all the demo needs.
"""

from django.db import models
from fairdm.core.sample.models import Sample


class DemoSample(Sample):
    """A specimen of some material, the demo portal's only sample type."""

    material = models.CharField(
        "material",
        max_length=100,
        blank=True,
        help_text="What the specimen is made of, such as basalt or river water.",
    )

    class Meta:
        verbose_name = "demo sample"
        verbose_name_plural = "demo samples"
