from django.apps import apps

import fairdm_publishing


class TestInstallation:
    def test_the_app_is_installed(self):
        assert apps.is_installed("fairdm_publishing")

    def test_the_package_declares_its_setup_module(self):
        assert fairdm_publishing.__fdm_setup_module__ == "fairdm_publishing.fdm_setup"

    def test_the_app_has_no_models_yet(self):
        assert list(apps.get_app_config("fairdm_publishing").get_models()) == []

    def test_the_demo_is_installed_beside_it(self):
        assert apps.is_installed("demo")
