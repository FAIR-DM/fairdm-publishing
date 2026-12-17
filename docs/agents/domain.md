# Domain Docs

How an agent should read this repo's domain documentation before working on the codebase.

## Before exploring, read these

- **`CONTEXT.md`** at the repo root: the vocabulary this repository uses, and the words it
  deliberately avoids.
- **`docs/adr/`**, when it exists: the decisions that touch the area you are about to work in.

If any of these files don't exist, proceed silently. Don't flag their absence, and don't suggest
creating them upfront.

## File structure

Single-context repo:

```
/
├── CONTEXT.md
├── CONSTITUTION.md
├── docs/adr/        (created when the first decision is recorded)
└── fairdm_publishing/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, say, or a test name), use the term as
defined in `CONTEXT.md`. Don't drift to synonyms the glossary explicitly avoids. Three are worth
repeating:

- Getting a DOI or an IGSN is **registering** an identifier, and the whole process is **formal
  publication**. Never call it publishing: in FairDM a **published** dataset is one whose data has
  been released within the portal after peer review.
- A **registration service** is who this package talks to; a **registration agency** (DataCite)
  is who stands behind the identifier. They are not the same.
- A **reserved** identifier is DataCite's draft state: known, but not resolving and deletable.
  Leaving that state is final.

## Flag conflicts with a recorded decision

If your output contradicts a decision in `docs/adr/`, surface it explicitly rather than silently
overriding it.
