"""Application configuration for the demo portal."""

from django.apps import AppConfig


class DemoConfig(AppConfig):
    """Configure the demo app, which holds the portal's sample type and its development data."""

    name = "demo"
    default_auto_field = "django.db.models.BigAutoField"
