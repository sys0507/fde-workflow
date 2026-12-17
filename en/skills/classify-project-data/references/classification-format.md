# Format of Classification Plan and Result

Maintain only what this classification needs. Use the folder given by the user or the default in `SKILL.md`. A source ID refers to exactly one file or interface entry and does not replace original business numbers.

## Classification Plan: classification-plan.md

Develop it in one file. The status follows real progress: "in discussion / waiting for review / confirmed / built". A recorded status does not replace the user's actual confirmation.

```markdown
# Data Classification Plan

Status: in discussion

## Scope of This Round

- Source locations and range:
- Business background or requirement used:
- Result and target location:

## Data Forms

| Form | Number | Reading method and limits |
| --- | --- | --- |

## Business Categories

| Category | What belongs to it | Boundary or exception | Confirmation |
| --- | --- | --- | --- |

## Item List

| ID | Source location | Form | Range read and status | Suggested category | Evidence or question | Confirmation | Planned action and output location |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Decisions and Open Points

- Decisions and necessary reasons:
- To be discussed:
- Postponed by the user:
```

Write "not decided" where there is no fact yet; do not fill in guesses. The number of categories comes from the material and the user, not from a fixed tree for an industry.

### Maintaining the List

- Each file or interface entry is one item with its original path. Nested attachments or fragments can be described in the item; extraction does not silently change the number of sources.
- Keep form and business category apart. Knowing that a file is a `.pdf` does not tell its business category, and PDF, CSV and e-mail in one category stay separate.
- Reading status distinguishes read completely, sampled, not read yet and limited. State the range of samples and do not mark a guessed category as confirmed.
- A suggested category needs evidence in the content, such as headers, sections or the meaning of records. State when only the description of an interface was read and no response was available.
- When a file has several business topics, discuss one category, several labels or splitting. Until confirmed it stays open; do not copy it into several folders automatically.
- List actions before the review: index only, parsed results per file, classified copies, or another operation the user named. When paths change, give old location, new location and impact. Approval of categories is not authorization to move originals.
- After the user revises the plan, keep unaffected decisions; only parts with a real change need confirmation again.

## Default Result: index.md

Group by confirmed business category with one sentence on its meaning and the sources. The table has source ID, name, form, reading coverage, original location and output. Without parsed output write "index only"; create no empty files.

One category may contain several forms. A file confirmed for several categories can be referenced in several groups at the same original location without physical copies. List unresolved or postponed items separately; do not force a category to empty the list.

Add folders for parsed output or copies only when the user approved them. Do not create an HTML board, database, entity graph, uniform business schema or aggregated results just to look complete.

## Completion

- The list and the result match; every item has a result or a stated reason.
- The result follows the confirmed definitions, links work, and originals are in the agreed state.
- Parsed output matches its source one to one with visible coverage and limits; copies are identical.
- Only work that was really done counts as done; unconfirmed categories and reading problems stay visible.
