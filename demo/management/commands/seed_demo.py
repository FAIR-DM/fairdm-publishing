"""Seed the demo portal with the standard sign-in accounts and a little example data.

Development only. Creates three accounts, a regular user, a staff user and a superuser, all with
the password ``password``, then one public project with one dataset and a few samples. The
regular user is on the project's and the dataset's team. It refuses outside development,
because the accounts' password is written down.

Safe to run twice: it creates only what is missing and changes nothing that exists.

    DJANGO_SETTINGS_MODULE=demo.settings python manage.py seed_demo
"""

from allauth.account.models import EmailAddress
from django.apps import apps
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from fairdm.contrib.contributors.choices import ContributionLevel
from fairdm.contrib.contributors.models import Person
from fairdm.contrib.contributors.services.crediting import Crediting
from fairdm.core.dataset.models import Dataset
from fairdm.core.project.models import Project
from fairdm.factories import DatasetFactory, ProjectFactory
from fairdm.management.commands.create_dev_accounts import (
    DEV_ACCOUNT_PASSWORD,
    EXAMPLE_ACCOUNTS,
)
from fairdm.utils.choices import Visibility

from demo.factories import DemoSampleFactory
from demo.models import DemoSample

PROJECT_NAME = "Demonstration project"
DATASET_NAME = "Demonstration dataset"
SAMPLES = [
    ("Basalt core", "DEMO-0001", "basalt"),
    ("Granite block", "DEMO-0002", "granite"),
    ("Spring water", "DEMO-0003", "river water"),
]


def create_accounts() -> dict[str, Person]:
    """Return the three standard accounts by name, creating the ones that are missing.

    An account that already exists is returned as it is: its password, names and rights stay
    whatever they were.

    Returns:
        ``regular.user``, ``staff.user`` and ``super.user``, keyed by the part of the address
        before the ``@``.
    """
    users = {}
    for email, first, last, staff, superuser in EXAMPLE_ACCOUNTS:
        user = Person.objects.filter(email=email).first()
        if user is None:
            user = Person.objects.create_user(
                email=email,
                password=DEV_ACCOUNT_PASSWORD,
                first_name=first,
                last_name=last,
                is_claimed=True,
            )
            user.name = f"{first} {last}"
            user.is_staff, user.is_superuser = staff, superuser
            user.save()
            # Confirmed, so the sign-in's mandatory email verification admits the account.
            EmailAddress.objects.update_or_create(
                user=user, email=email, defaults={"verified": True, "primary": True}
            )
        users[email.split("@")[0]] = user
    return users


def join_team(user: Person, record: Project | Dataset) -> None:
    """List ``user`` on a project or dataset at the manage level.

    A person already listed is left as they are.

    Args:
        user: The account that joins the team.
        record: The project or dataset to join.
    """
    crediting = Crediting(record)
    if record.contributors.filter(contributor=user).exists():
        return
    contribution = crediting.add(user)
    crediting.update(contribution, roles=[], level=ContributionLevel.MANAGE)


class Command(BaseCommand):
    """Create the standard accounts and one project, dataset and a few samples."""

    help = "Seed the demo portal with the standard accounts and example records (development only)."

    @transaction.atomic
    def handle(self, *args, **options):
        """Create what is missing, refusing outside development."""
        # Deferred: FairDM's settings are not applied until Django has started.
        from fairdm.conf.environment import NON_PRODUCTION_ENVIRONMENTS

        environment = apps.get_app_config("fairdm").resolved_environment()
        if environment not in NON_PRODUCTION_ENVIRONMENTS:
            raise CommandError(
                f"Refusing to seed development data: the resolved environment {environment!r} "
                "is not a development one. The accounts sign in with a written-down password."
            )
        # The licence a dataset needs, and the vocabularies that credits and statuses draw on,
        # exist in the database only once something creates them.
        call_command("seed_licenses", verbosity=0)
        call_command("sync_vocabularies", verbosity=0)

        users = create_accounts()
        project = Project.objects.filter(name=PROJECT_NAME).first() or ProjectFactory(
            name=PROJECT_NAME, visibility=Visibility.PUBLIC
        )
        dataset = Dataset.all_objects.filter(
            project=project, name=DATASET_NAME
        ).first() or DatasetFactory(
            name=DATASET_NAME, project=project, visibility=Visibility.PUBLIC
        )
        for name, local_id, material in SAMPLES:
            if not DemoSample.objects.filter(
                dataset=dataset, local_id=local_id
            ).exists():
                DemoSampleFactory(
                    dataset=dataset, name=name, local_id=local_id, material=material
                )
        join_team(users["regular.user"], project)
        join_team(users["regular.user"], dataset)

        self.stdout.write(
            f"Seeded {PROJECT_NAME!r} with {len(SAMPLES)} samples and {len(users)} accounts."
        )
