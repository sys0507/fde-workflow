# classify-project-data: classify data together with you

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when you have a batch of business files and don't know how to organize them. It reads the content, suggests categories, settles them with you one by one and starts organizing only after you confirm the plan.

You decide the categories; it reads the material and makes suggestions.

## When to use it

| Situation | Use |
|---|---|
| A pile of PDFs, spreadsheets and e-mails must be organized by business | this skill |
| Categories are clear and you need parsing, cleaning or extraction | `prepare-business-data` |
| The material is requirements, minutes or agreements | `normalize-project-requirements` |
| You only want to know whether the data is enough to start | `understand-business` |

## Before you start

- Where the material is and which part to handle this time.
- Who will use the result and for what.

## How to call it

Codex: `$classify-project-data`. Claude Code: `/classify-project-data`. For example:

- "Help me sort the files in Data, first tell me which kinds there are."
- "Only list the formats, don't classify."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Classify data together**

```text
Use `classify-project-data` to take stock of the file types in <location> first, then read the files one by one
and discuss with me how to classify them for the business need.
Ask me only one key question at a time, with your suggestion and reason.
Write the plan to docs/data-classification/classification-plan.md
and create the classification index after I confirm. Do not move, rename or copy the originals.
```

**Inventory only**

```text
Use `classify-project-data` only to list which file types are in <location>, how many of each
and which cannot be read. Do not classify yet and do not create other files.
```

## What it does

1. Takes stock by form: PDF, CSV, Excel, JSON, e-mail, image, audio/video and so on.
2. Reads file by file and notes what was read, how much, and what is unclear.
3. Asks only the most important classification question per round, with suggestion and reason.
4. Writes a complete plan: categories, where each file belongs, what will be created and whether originals change.
5. **Waits for your confirmation** before creating results. No objection is not consent, and approving one category does not approve the plan.

## What you get

```text
docs/data-classification/
├── classification-plan.md     the plan and your decisions
└── index.md                   index by business category, linked to the originals
```

By default only an index is created; originals are not moved, renamed or copied. Parsed results or copies are created only with your clear consent.

## What you decide

- How many categories, where the boundaries are, and what happens to files with several topics.
- Whether originals may be touched.

## Scripts

It has no script of its own. Tables are counted with `profile_table.py` from `prepare-business-data`, which prints numbers only and no personal data.

## How it connects to other skills

- After: `prepare-business-data`. You do not always need both.

## Limits and trial results

- No reconciliation across files, merging, entity linking or knowledge graph.
- There is no separate trial record yet.

## Folder contents

| File | Content |
|---|---|
| `references/classification-format.md` | format of plan and index |
| `references/dialogue-examples.md` | dialogue examples |
