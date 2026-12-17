# normalize-project-requirements: turn customer material into a basis you can cite

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Picks customer requirements, business agreements and communication records from the folder you name, organizes them in one format with references to the originals and builds an index. PRDs, prototypes and discussions can later look up their basis there.

## When to use it

| Situation | Use |
|---|---|
| The customer has provided requirements, minutes or rules | this skill |
| There is only one sentence or one interview and the business is unclear | `understand-business` |
| You have business data such as orders, tickets or inspection records | `classify-project-data` or `prepare-business-data` |

It can be combined with `understand-business`: this skill organizes **what the customer gave you**, the other one **what you learned by asking**.

## Before you start

- The path of the source folder, usually `Raw/`.
- Which project the result belongs to.

## How to call it

Codex: `$normalize-project-requirements`. Claude Code: `/normalize-project-requirements`. For example:

- "Organize the customer material in Raw and don't decide disputed questions for me."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Organize customer material**

```text
Use `normalize-project-requirements` to select customer requirements, business agreements and communication records
from <source folder, for example Raw/> and organize them in
docs/01_normalize-project-requirements/ with an index, and register the entry in the project AGENTS.md.
Keep the originals and do not change numbers, dates or confirmation status.
Mark conflicts between documents and do not decide them for me.
```

**Add new material**

```text
Use `normalize-project-requirements` to add the newly received <file or folder>
to the existing requirement material, keeping the IDs and folders.
Tell me what was added and whether it conflicts with existing content.
```

## What it does

1. Looks at folders and file names, selects the three kinds of requirement material and lists the scope. Business data, system exports, images, audio and video are not included just because they share the folder.
2. Reads file by file, unifies titles and metadata, and gives every entry an ID and a source position.
3. Keeps the meaning: numbers, conditions, dates and confirmation status stay. Conflicts are marked, not decided.
4. Writes an index with the topics and problems of each document.
5. Registers one entry in the project `AGENTS.md` without copying all material into it.
6. Checks that sources are unchanged and links and positions work.

## What you get

```text
docs/01_normalize-project-requirements/
├── index.md        start here: scope, topics, paths, known problems
├── customer-requirements/
├── business-agreements/
└── communication-records/
```

Files that were read incompletely, are encrypted or cannot be recognized are listed in the index and not counted as processed.

## What you decide

- Which side applies when documents contradict each other.
- Whether to update or use another place when the output folder exists.

## How it connects to other skills

- Before: `prepare-requirement-materials` (optional).
- After: `review-project-requirements` to check relations yourself, `build-frontend-prototype` to align usage with the customer, `product-prd` for the formal basis.

## Limits and trial results

- There is no script; the Agent checks the format item by item.
- No database, vector search or extra model interface is needed.
- There is no separate trial record yet.

## Folder contents

| File | Content |
|---|---|
| `references/material-format.md` | format and metadata of the three kinds of material |
| `references/agents-md-guide.md` | how to register the entry in `AGENTS.md` |
