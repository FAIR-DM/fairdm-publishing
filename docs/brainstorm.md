# Brainstorm

Working notes on what fairdm-publishing is for, what exists already, and the questions still open. Nothing here is a ratified design decision; those become architecture decision records once a feature settles them.

## The idea

FairDM portals do not register DOIs or IGSNs. Registering one is reserved for members of an agency such as DataCite, or for services those members run, so a portal cannot offer formal publication on its own. What it can do is hand a dataset or a sample to a registration service in a form that service accepts.

fairdm-publishing is an add-on a portal installs when it wants that. FairDM does not ship it. It acts on a dataset or a sample and covers:

- writing the record's metadata in the format a registration service accepts: several DataCite schema versions, IGSN formats, and a service's own variant of either;
- letting the portal's developer choose the registration service and the template it needs, and customise what happens after a user asks for publication;
- a guided workflow on the dataset or sample page: what will be sent, where it goes, and what happens after the user confirms;
- tracking the identifier the service issues through its states, and recording it on the record.

Packaging a dataset's files into a single archive for a service is FairDM's job, not this package's.

## What exists already

| Project | What it does | Health | Relation to this package |
|---|---|---|---|
| [inveniosoftware/datacite](https://github.com/inveniosoftware/datacite) | Writes DataCite XML from JSON for schema 4.0 to 4.5, and is a client for DataCite's MDS and REST APIs | Maintained, v1.4.2 released 2026-11 | A candidate dependency for talking to DataCite. It neither knows FairDM nor provides a workflow |
| [ISI-MIP/django-datacite](https://github.com/ISI-MIP/django-datacite) | Stores the DataCite schema as relational models and exports them | v1.2.0, one maintainer, little use | A different approach: it keeps DataCite metadata as its own records, while FairDM's models are the source here |
| [IGSN Metadata Schema 2.0 by GFZ Data Services](https://github.com/anti101/IGSN-Metadata-Schema-2.0-by-GFZ-Data-Services) | The XSD and documentation of the IGSN 2.0 core schema, from the FAIR AIMS project | Active, updated 2026-11, still in development | The schema this package targets for samples in the long run |
| FairDM's `fairdm/contrib/formats` | A registry of metadata formats with content negotiation and a viewer; ships DataCite 4.7 JSON and XML | Released in FairDM 0.10.0 | The registry is the extension point this package uses. Its DataCite format moves here (below) |

Nothing found provides a publication workflow for FairDM or for Django in general.

## Directions agreed so far

### DataCite and IGSN conversion live here, not in FairDM

FairDM keeps its format registry (`MetadataFormat`, `FormatList.register()`, content negotiation, the metadata viewer and `BaseTransform`), the formats that serve the portal and the open web (its own JSON, JSON-LD and citations), and the DataCite vocabularies its data model uses (relation types, funding references, contributor roles, date types).

DataCite is one registration agency's format. Supporting it in the core invites requests to support every other agency's, and each would add code and tests that every portal carries. So the DataCite writer and transforms move to this package, which registers DataCite JSON and XML through the same `register()` any add-on uses. FairDM's report of what a dataset lacks for a publisher (FS-016 US-6) moves here with them, because what is missing depends on the publisher's schema.

This package ships DataCite first, then FairDM removes it, so no FairDM release lacks it before this package supplies it. Proposed to FairDM in https://github.com/FAIR-DM/fairdm/issues/923.

### Templates render a dictionary this package builds

Each schema version is a Django template. The templates do not read the models: this package builds one DataCite dictionary from the record, and each template only decides how a version writes it. A service's custom template overrides a version's template, and a hook can add values to the dictionary before it renders. Samples follow the same pattern with a sample dictionary that carries what IGSN 2.0 needs beyond DataCite.

### An identifier follows the agency's states, and registering waits for FairDM's review by default

DataCite gives a record one of three states:

| State | Resolves | Metadata public | Can be deleted |
|---|---|---|---|
| Draft | No | No | Yes |
| Registered | Yes | No | No |
| Findable | Yes | Yes | No |

Leaving Draft is final. This package tracks each dataset's DOI and each sample's IGSN through these states.

- **Reserving** (Draft) is offered before FairDM's peer review, once the record's metadata passes the chosen service's checks. No data is needed. The author gets the identifier to put in a manuscript.
- **Registering** (Registered or Findable) is allowed by default only once FairDM has published the dataset through its peer-reviewed process. A portal setting changes which FairDM state allows which step.
- Each service's integration declares whether it supports reserving, because some may not accept a record without its data.

FairDM's "published" means the dataset's data has been released within the portal after peer review. It is not formal publication, which is what this package adds.

## Open questions

These need answers from the people who run registration at the institutions involved.

1. **A paper published before the portal's review ends.** The DOI in the paper must then resolve, but registering it is permanent and commits to data nobody has reviewed yet. Is the DOI registered early, pointing at the dataset's public metadata with the data embargoed, or does the paper wait?
2. **The first registration service.** Which service comes first? Does it accept a reserved identifier with metadata only, and does it need the data files when the identifier is registered?
3. **IGSN.** Are IGSNs registered through the same service as DOIs? Is IGSN 2.0 from FAIR AIMS the first target, or a format services accept today?
4. **DataCite schema versions.** Which versions do the services still accept for new registrations? Older versions may be closed to them.
5. **Who asks, and who approves.** Who may ask for a DOI: anyone on the dataset's team? Does someone in the portal approve the request, such as a data curator?
6. **Credentials.** Whose account with the service does the portal use: one per portal, or one per institution?
7. **Handing over the data.** How does FairDM's packaged dataset reach the service: through an upload API, or by hand?
8. **Versions.** Does each version of a published dataset get its own DOI? FairDM's dataset versions are planned but not built.
9. **Takedown.** A registered DOI cannot be deleted. After a dataset is taken down, what does its DOI resolve to?
