import pytest
from django.apps import apps
from django.core.management import CommandError, call_command
from fairdm.contrib.contributors.models import Person
from fairdm.core.dataset.models import Dataset
from fairdm.core.project.models import Project

from demo.models import DemoSample

ACCOUNTS = [
    "regular.user@example.com",
    "staff.user@example.com",
    "super.user@example.com",
]


@pytest.mark.django_db
class TestSeedDemo:
    def test_running_twice_creates_the_accounts_once(self):
        call_command("seed_demo", verbosity=0)
        call_command("seed_demo", verbosity=0)

        for email in ACCOUNTS:
            assert Person.objects.filter(email=email).count() == 1

    def test_the_accounts_have_the_roles_their_names_give(self):
        call_command("seed_demo", verbosity=0)

        assert not Person.objects.get(email=ACCOUNTS[0]).is_staff
        assert Person.objects.get(email=ACCOUNTS[1]).is_staff
        assert Person.objects.get(email=ACCOUNTS[2]).is_superuser

    def test_the_accounts_sign_in_with_the_published_password(self):
        call_command("seed_demo", verbosity=0)

        assert Person.objects.get(email=ACCOUNTS[0]).check_password("password")

    def test_running_twice_creates_one_project_dataset_and_set_of_samples(self):
        call_command("seed_demo", verbosity=0)
        call_command("seed_demo", verbosity=0)

        assert Project.objects.filter(name="Demonstration project").count() == 1
        assert Dataset.all_objects.filter(name="Demonstration dataset").count() == 1
        assert DemoSample.objects.count() == 3

    def test_it_refuses_outside_development(self, monkeypatch):
        monkeypatch.setattr(apps.get_app_config("fairdm"), "resolved_environment", lambda: "production")

        with pytest.raises(CommandError, match="Refusing to seed"):
            call_command("seed_demo", verbosity=0)


@pytest.mark.django_db
class TestOverviewPage:
    def test_the_overview_page_loads(self, client):
        response = client.get("/demo/")

        assert response.status_code == 200
        assert "What this add-on adds" in response.content.decode()
