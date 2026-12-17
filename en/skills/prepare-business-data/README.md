# prepare-business-data: choose how to parse and clean data

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when material is mixed and plentiful (PDF, scans, spreadsheets, Word, JSON). It looks at files and the local environment, settles limits with you, recommends suitable tools and processes after you agree. Results can be traced to their position in the original, and originals are not changed.

## When to use it

| Situation | Use |
|---|---|
| You don't know which parser to use, whether it may go online, or whether quality is sufficient | this skill |
| The tool is decided and you need one conversion | `docling`, `mineru`, `paddleocr-doc-parsing` or `langextract-usage` directly |
| You don't know by which business meaning to classify | `classify-project-data` |
| You need a retrieval solution | `select-rag-architecture` |

## Before you start

- File path and purpose of the result.
- Two decisions about external transfer: **may files go to an external service**, and **how is personal data handled before that**. Without your consent nothing is uploaded, not even as a test.
- Whether you are willing to install dependencies or download models, and whether you have a GPU or your own service.

## How to call it

Codex: `$prepare-business-data`. Claude Code: `/prepare-business-data`. For example:

- "These contracts are partly scans and partly Word files and must not be uploaded. What should we use?"
- "Count how many empty values and phone numbers this ticket table has."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Recommend a solution**

```text
Use `prepare-business-data` to check <location of material> and this machine,
and recommend a suitable way to parse and clean the data for <retrieval / analysis / modeling and so on>.
External transfer: <not allowed / only certain files / allowed>.
Explain reasons, limits, cost and what has to be installed.
Only give the plan for now. Do not install, upload or process anything.
```

**Try a small sample first**

```text
Use `prepare-business-data` to process a few representative files first, following the agreed plan.
Check whether IDs, amounts, tables and sources are correct and tell me which content is unreliable.
Do not change the originals and store the results separately. Process everything after I confirm the quality.
```

**Only count a table**

```text
Use `prepare-business-data` to count rows, time range, empty values,
different spellings with the same meaning and rows with personal data in <path of table>.
Give numbers only. Do not show personal data and do not change the file.
```

## What it does

1. Runs read-only scripts for formats, size and environment; tables get complete counts.
2. Reads representative content instead of judging by file extension.
3. Asks one question at a time, the one that affects the choice most.
4. Gives one main solution and, if useful, an alternative with basis, limits, cost and dependencies.
5. After you agree, tries a small sample and checks IDs, amounts, tables and sources before processing everything.

When local processing fails, it never switches to an external upload by itself.

## What you get

- Plan, inventory and quality records in `docs/data-preparation/`.
- Parsed results in a separate folder excluded from Git.
- If needed, candidate facts with positions in the original. You confirm them; they are not business conclusions.

## Scripts

```bash
# look at formats and environment; no network, no installation
python3 -B <skill folder>/scripts/inspect_inputs.py <file or folder>

# count a table: rows, date range, empty values, spelling variants, rows with personal data
python3 -B <skill folder>/scripts/profile_table.py <table.csv|.tsv|.jsonl>

# check the format of extracted evidence; needs pip install jsonschema first
python3 -B <skill folder>/scripts/validate_evidence.py <evidence.jsonl>
```

`profile_table.py` recognizes phone numbers, e-mail addresses, ID numbers and street addresses and gives row counts only. It works with patterns and can miss some.

## How it connects to other skills

- Before: `classify-project-data` (optional).
- Calls: `docling`, `mineru`, `paddleocr-doc-parsing`, `langextract-usage`.
- After: `select-rag-architecture` or the ontology skills.

## Limits and trial results

- `profile_table.py` was used in trials with correct counts.
- The selection conversation and real parsing have no separate trial record yet.
- Without `jsonschema` installed, 9 tests of the evidence check are skipped.

## Folder contents

| File | Content |
|---|---|
| `references/providers.md` | what each tool is good for and its limits |
| `references/output-contract.md`, `quality-gates.md` | output requirements, quality checks and stop conditions |
| `references/evidence-contract.md`, `evidence-item.schema.json`, `evidence-examples.jsonl` | fields, format and examples of evidence files |
| `references/data-governance.md`, `modeling-handoff.md` | data management requirements and handover to modeling |
| `references/upstream-skills.json` | fixed versions and checksums of the four upstream tool skills |
