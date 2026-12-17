"""Application configuration for fairdm_publishing."""

from django.apps import AppConfig


class PublishingConfig(AppConfig):
    """Configure the app that publishes FairDM datasets and samples to registration services."""

    name = "fairdm_publishing"
    label = "fairdm_publishing"
    verbose_name = "Publishing"
    default_auto_field = "django.db.models.BigAutoField"
