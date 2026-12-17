---
name: prepare-requirement-materials
description: "Create three folders in Raw/confirmed-requirements/ of the outer working directory and guide the FDE to put confirmed customer requirements, communication records and business agreements there. For preparing the collection of requirement originals; does not rewrite originals, normalize requirements or design solutions."
---

# Preparing Confirmed Requirement Material

Prepare the entry for requirement originals for later MVP and architecture discussions. By default only create missing folders and tell the FDE which files belong where; do not write requirement texts or sample business material.

## Folder Structure

Read the applicable project instructions first and determine the outer working directory: reuse a path given by the user or settled in the conversation, and ask only when information is missing. `Raw/` sits next to the separate development project; do not create a second folder for originals inside the project. When the user has named a folder for originals, use it.

```text
<working directory>/
├── Raw/
│   └── confirmed-requirements/
│       ├── customer-requirements/
│       ├── communication-records/
│       └── business-agreements/
└── <development project>/
```

Use these folder names; customer file names stay as they are. Add only the three folders and necessary parents and leave existing folders and files alone. When folders with the same purpose and other names exist, explain how they relate to this structure first; do not rename, migrate or duplicate material automatically. The structure of other business data in Raw does not have to change.

## Guide the FDE

After creating the folders, show the actual path and tree and explain the three kinds:

| Folder | Files that belong there |
| --- | --- |
| `customer-requirements/` | requirement descriptions, business goals, scope and acceptance agreements provided by the customer or confirmed by both sides |
| `communication-records/` | checked meeting minutes, interviews and additional communication related to the requirements |
| `business-agreements/` | business definitions, processing rules, responsibilities and restrictions confirmed by both sides |

Remind the FDE to keep file names, content, dates and confirmation notes. The folder name does not change the status inside a file; partly unconfirmed, not yet approved or personal content stays as it is. Do not treat unchecked material as confirmed.

The FDE can put files there. Copy only when the user names a source and asks for it: follow the given categories and keep the originals. List files with name conflicts or unclear category first; do not overwrite, guess or split texts. When one file covers several aspects, keep one original in one place, not three copies.

## Boundaries

- Check that the three folders exist and no files were overwritten; list paths created or reused.
- After copying, report copied files and why others were not. When no files are there yet, say so; do not claim that requirements were organized.
- This step creates no normalized documents, does not change AGENTS.md, decide the MVP scope or design an architecture; later tasks use the material as the user requests.

## Prompt

```text
Use `prepare-requirement-materials` to prepare confirmed-requirements/ in Raw/ of the current working directory,
with the sub-folders customer-requirements/,
communication-records/ and business-agreements/.
Tell me which files belong in each. Only prepare the folders for now and keep existing content.
```
