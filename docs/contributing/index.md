# Contributing

This section is for the people who maintain the package. Everyone who takes part in the project
is expected to be respectful and constructive. To report a problem with someone's conduct,
write to the maintainer at the address on their GitHub profile.

```{toctree}
:maxdepth: 1

set-up
checks
standards/index
```

## Record a change in the changelog

Record every change that a user or a developer would notice as a file in `changelog.d/`, not as a line in `CHANGELOG.md`. Run `uvx scriv create` to make the file, then write one entry under the category it asks for (Added, Changed, Deprecated, Removed, Fixed or Security). The release collects the files into `CHANGELOG.md`.
