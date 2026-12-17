"""Factories for the demo portal's sample type."""

import factory
from fairdm.factories import SampleFactory

from .models import DemoSample


class DemoSampleFactory(SampleFactory):
    """Build a demo sample, filling in a material."""

    class Meta:
        model = DemoSample

    material = factory.Faker(
        "random_element", elements=["basalt", "granite", "river water", "soil"]
    )
