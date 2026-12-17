"""Registration of the demo portal's sample type with FairDM."""

import fairdm
from fairdm.core.sample.config import BaseSampleConfiguration
from fairdm.registry.config import ModelMetadata

from .models import DemoSample


@fairdm.register
class DemoSampleConfig(BaseSampleConfiguration):
    """Register the demo sample type, so the portal draws pages and forms for it."""

    model = DemoSample
    metadata = ModelMetadata(
        description="A specimen of some material, used to try the add-on out."
    )
    fields = [*BaseSampleConfiguration.fields, "material"]
