# Set up a development environment

This page gets the repository, its dependencies, its hooks and its demo portal running on your
machine.

## What to install

- [uv](https://docs.astral.sh/uv/), which installs Python 3.13 and the dependencies.
- [Docker](https://docs.docker.com/engine/install/), because FairDM needs PostgreSQL with PostGIS
  and the GDAL, GEOS and PROJ libraries, and its development image carries them.

## Clone and install

```bash
git clone https://github.com/FAIR-DM/fairdm-publishing.git
cd fairdm-publishing
uv sync
uv run pre-commit install
```

## Start a database

Tests and the demo both need PostGIS. This starts a throwaway one on port 5432, with a `postgres`
user whose password is `postgres`:

```bash
docker run -d --rm --name fairdm-publishing-db \
  -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=fairdm_publishing \
  -p 5432:5432 postgis/postgis:17-3.5
```

If port 5432 is taken, publish another, such as `-p 55433:5432`, and use that port as
`POSTGRES_PORT` below. Stop the database with `docker stop fairdm-publishing-db`.

## Run the demo

The demo is a FairDM portal with the add-on installed. It runs in the FairDM development image
against that database, and publishes port 8040:

```bash
docker run --rm -p 8040:8040 --add-host host.docker.internal:host-gateway \
  --user root -v "$PWD:/app" -w /app \
  -e POSTGRES_HOST=host.docker.internal -e POSTGRES_PORT=5432 -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=fairdm_publishing \
  -e DJANGO_SETTINGS_MODULE=demo.settings \
  ghcr.io/fair-dm/fairdm:1.0.0-dev sh -c \
  'uv sync --locked && python manage.py migrate && python manage.py seed_demo \
   && python manage.py runserver 0.0.0.0:8040'
```

Open `http://localhost:8040/demo/` to see what the add-on adds. `seed_demo` creates one project, a
dataset with three samples, and three accounts, all with the password `password`:

| Role | Email |
|---|---|
| Regular user | `regular.user@example.com` |
| Staff user | `staff.user@example.com` |
| Superuser | `super.user@example.com` |

Running `seed_demo` again changes nothing. It refuses to run outside development, because the
accounts' password is written down.
