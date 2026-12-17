# Run the tests and checks

This page runs the test suite, the linters and the documentation build, each as the continuous
integration workflows run it.

## Run the tests

The suite runs in the FairDM development image against PostGIS, with a database as described in
[Set up a development environment](set-up.md):

```bash
docker run --rm --network host --user root -v "$PWD:/app" -w /app \
  -e POSTGRES_HOST=localhost -e POSTGRES_PORT=5432 -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=fairdm_publishing \
  -e DJANGO_SETTINGS_MODULE=tests.settings \
  ghcr.io/fair-dm/fairdm:1.0.0-dev sh -c 'uv sync --locked && pytest --cov'
```

The image tag is the `image` value FairDM declares under `[tool.fairdm.platform]` in its
`pyproject.toml`, for the FairDM version `uv.lock` pins. To run one file while you work, replace
`pytest --cov` with `pytest <path> -x`.

## Run the linters and type checks

```bash
uv run pre-commit run --all-files
uv run mypy
uv run deptry .
```

The pre-commit hooks run ruff, mypy, deptry and pydoclint. A hook that changes a file fails the
run, so run it again and commit what it changed.

## Build the package

```bash
uv build
```

## Build the documentation

```bash
uv sync --group docs
uv run --no-sync sphinx-build -E -W -b html docs docs/_build
```

Warnings are errors, so a page missing from a contents list or a broken link fails the build.

## Bump the version

Use `uv version`, never an edit to `pyproject.toml` alone, because `uv.lock` records the
package's own version too. A release is cut by running **Prepare Release** from the repository's
Actions tab, never by hand.
