# fairdm-publishing — Context

The words this repository uses, what each one means here, and the words it avoids. Issues, pull
requests, code and tests use these terms. FairDM's own terms (portal, project, dataset, sample)
mean what they mean in FairDM.

## Glossary

**Portal**
A FairDM site that installs this package. _Avoid_: instance, app.

**Portal developer**
The person who builds a portal and configures this package for it: which registration service it
uses, which templates, and what happens after a request. _Avoid_: admin (a portal administrator
is a FairDM role and configures nothing here).

**Published** (FairDM's term)
A dataset whose data has been released within the portal after FairDM's peer review. Being
published says nothing about a DOI. _Avoid_: using it for anything this package does.

**Formal publication**
Giving a dataset or a sample a persistent identifier through a registration service, so that it
can be cited outside the portal. The whole process this package provides. _Avoid_: publishing,
publication on its own (both mean FairDM's release).

**Identifier**
The persistent identifier a registration service issues: a **DOI** for a dataset, an **IGSN**
for a sample. An IGSN is a DataCite DOI. _Avoid_: handle, PID (in user-facing text).

**Registration agency**
The organisation that stands behind an identifier and runs its resolver: DataCite. _Avoid_:
registrar, publisher.

**Registration service**
The organisation a portal sends its records to, which holds an account with the agency and
registers identifiers under its prefix, for example an institution's data repository. Each has
its own rules: which schema versions it accepts, whether it reserves, whether it needs the data.
_Avoid_: registrar, provider, publisher.

**Service integration**
The code in this package that talks to one registration service and declares what it supports.
_Avoid_: backend, connector, plugin (FairDM's plugin is a different thing).

**Reserved**
An identifier in DataCite's draft state: its number is known and can go into a manuscript, but it
does not resolve and can still be deleted. _Avoid_: draft DOI (in user-facing text), pending.

**Registered**
An identifier that resolves and can never be deleted. DataCite names two such states:
**registered**, whose metadata is hidden from the public, and **findable**, whose metadata is
public and indexed. Moving out of reserved is final. _Avoid_: minted, activated.

**Metadata format**
A way of writing a record that FairDM's format registry knows, such as DataCite XML 4.5. This
package adds its formats to that registry. _Avoid_: export type, serializer.

**Schema version**
One version of an agency's metadata schema (DataCite 3, 4.0 … 4.7; IGSN 2.0). Each has its own
template. _Avoid_: kernel (DataCite's own word, kept only in schema addresses).

**Template**
The Django template that writes one schema version, or one service's variant of it, from a record
dictionary. A template never reads a model. _Avoid_: renderer, writer.

**Record dictionary**
The single dictionary this package builds from a dataset or a sample, holding everything every
template of that kind may need. _Avoid_: payload, context (except where Django's template
context is meant).

**Data package**
The archive of a dataset's files that FairDM builds and a registration service may require.
FairDM's, not this package's. _Avoid_: bundle, zip.
