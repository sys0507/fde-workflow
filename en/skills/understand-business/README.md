# understand-business: get the business clear first

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when there is little material and the requirement is unclear. It reads what exists, asks you one key question at a time and writes a business understanding whose statements can be traced to their sources.

The conversation partner is you (the FDE), not the customer. Your approval of the result does not mean the customer has confirmed it.

## When to use it

| Situation | Use |
|---|---|
| "I only have interview notes", "the requirement is unclear", "help me understand the problem first" | this skill |
| "Is this data enough to start?" | this skill; it starts with data statistics |
| Customer material is complete and only needs organizing | `normalize-project-requirements` |
| You want to understand an existing software system | `understand-existing-system` |

## Before you start

- Put notes, spreadsheets and e-mails into `Raw/`.
- Think about what the customer said and what is your own judgment. It records the two separately.

## How to call it

Codex: `$understand-business`. Claude Code: `/understand-business`. For example:

- "The customer wants AI to reduce order delays and I only have interview notes. Help me understand the problem first."
- "I have old tickets and meeting notes. Is that enough to start?"

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Understand the business problem**

```text
Use `understand-business` to read the material in Raw/ first, then work out the business with me step by step:
who does what, which step is difficult and what should improve.
Ask me only the one most important question at a time. When I don't know, record it as to be verified and give me a sentence I can put to the customer directly.
Write the result to docs/01_business-understanding/ and keep source text, my statements and your inferences apart.
Do not write a PRD or make a prototype.
```

**Judge whether the material is enough to start**

```text
Use `understand-business` to check whether <location of material or data> is enough to start <what you want to do>.
For tabular data, first count rows, time range, empty values, different spellings of the same value and rows with personal data. Give numbers only and show no personal data.
List what the customer must decide before the start, including whether data may leave the company and how personal data is handled before that.
Only assess for now. Do not start development.
```

## What it does

1. Lists folders and reads material first. It does not ask you what the material already answers.
2. For tabular data, counts rows, time range, empty values, spelling variants and rows with personal data.
3. Asks the most important question of each round and explains why. When you say "I don't know", it records the gap with a sentence you can put to the customer.
4. Separates content by kind: source text, your statements, assumptions, suggestions and points to verify.
5. Writes the material, checks quoted line numbers with a script and asks you to review.

## What you get

```text
docs/01_business-understanding/
├── index.md                   start here: background, maturity, topics, points to verify
├── customer-requirements/business-needs.md
├── business-agreements/boundaries-and-open-rules.md
└── communication-records/fde-discussion.md
```

Empty categories get no files. One line is added to `AGENTS.md`.

## What you decide

On delivery you are always asked to review three points: are roles and process right, do pain points and proposed support match, do boundaries and expectations fit your idea. Boards and solution design wait until you have reviewed.

When data may go to an external model, two questions go to the customer separately: **is external transfer allowed**, and **how is personal data handled before it**.

## Scripts

```bash
# check whether quotations really are on the cited lines
python3 <skill folder>/scripts/check_citations.py --source <original> <document or folder>

# calculate the checksum of a source file
python3 <skill folder>/scripts/sha256.py <file>
```

Results of `check_citations.py`: `ok` correct; `wrong_line` wrong line number (it shows the actual line); `not_found` the original does not contain this sentence; `out_of_range` the line number does not exist. Do not put words from the conversation and line numbers of an original on the same line, or they will be misjudged.

Table statistics come from `profile_table.py` in `prepare-business-data`.

## How it connects to other skills

- After: `review-project-requirements` or `playground` to check yourself, `build-frontend-prototype` to check with the customer, `product-prd` for formal requirements.

## Limits and trial results

- Trial "vague requirement": passed on Claude Code with 8 wrong line numbers, after which the check script was added. Partly passed on Codex (an earlier version).
- Trial "assess material": passed on Claude Code after revision; it reports empty values, spelling variants and rows with personal data.
- All trials were headless with scripted answers; there is no record of a session with a real person.

## Folder contents

| File | Content |
|---|---|
| `references/questioning.md` | questioning method and branches |
| `references/output-contract.md` | structure, fields and status wording of the material |
| `references/method-sources.md` | sources of the method |
| `scripts/` | the two scripts above, tests in `scripts/tests/` |
