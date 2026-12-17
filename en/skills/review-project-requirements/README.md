# review-project-requirements: a board of pain point, feature and effect

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Reads requirement material and creates one light page where each row shows **customer pain point -> matching feature -> expected effect**. Use it to check whether the requirements match up and to discuss them with colleagues.

It is for the FDE, not a product for the customer to try, and it does not decide menus and pages of the system.

## When to use it

| Situation | Use |
|---|---|
| Check whether every feature really answers a pain point | this skill |
| Let the customer click through and discuss future use | `build-frontend-prototype` |
| Explore another question with visual controls | `playground` |
| The subject is business data, not requirement documents | `classify-project-data` |

## Before you start

- Requirement material. It reads `docs/01_normalize-project-requirements/index.md` by default; without it, just name a few documents.

## How to call it

Codex: `$review-project-requirements`. Claude Code: `/review-project-requirements`. For example:

- "Create a requirement board from these documents."
- "Work out the customer's pain points and the features we need."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Create a requirement board**

```text
Use `review-project-requirements` to work out customer pain points, matching features and expected effects
from <location of requirement material, for example docs/01_normalize-project-requirements/>
and create the board in docs/02_requirement-playground/.
Every row must be traceable to the source text. Leave out metrics without a basis and mark what is still to be confirmed.
```

**Check and update an existing board**

```text
Use `review-project-requirements`. The requirement material was updated, so check which parts of the existing board are affected
and update it in place without creating another one.
Tell me which pain points have no feature yet and which features have no pain point.
```

## What it does

1. Lists pain points first, each with evidence in a document.
2. Adds a feature (what the system does) and an effect (what the customer can do because of it) to each pain point.
3. Writes the content with the source position of each row into `board-data.json`.
4. Runs the script to fill the fixed template and create the page.

It does not invent accuracy, response time or savings the source does not state.

## What you get

```text
docs/02_requirement-playground/
├── board-data.json    content and sources; make changes here
└── index.html         the board, works offline
```

The page has controls for font size, line spacing and whitespace. On narrow screens each group of pain point, feature and effect is stacked.

## Scripts

```bash
python3 <skill folder>/scripts/build_board.py --input docs/02_requirement-playground/board-data.json --output docs/02_requirement-playground/index.html
```

- When a source document changed, the script stops because the checksum differs. Review the content first, then update the checksum; do not just refresh it.
- Do not edit `index.html`; the next run overwrites it.
- `scripts/build_panel.py` creates a detailed review page with source tracing and comments. It is used only when you clearly need it.

## What you decide

- Whether all features on the board are done and which come first. The board does not mean the customer agreed.
- The look stays as it is by default. When the project has visual rules, put them into the project `AGENTS.md` and it will follow them.

## How it connects to other skills

- Before: `normalize-project-requirements` or `understand-business`.
- After: `build-frontend-prototype`, or directly `product-prd`.

## Limits and trial results

- The script checks only files and format. Whether pain point and feature really match needs a person.
- There is no separate trial record yet, and the two generators have no unit tests.

## Folder contents

| File | Content |
|---|---|
| `assets/board.html`, `board-row.html`, `reading-controls.html` | board template, row template, reading controls |
| `assets/illustrations/` | general illustrations without brands |
| `assets/panel.html`, `references/review-data.md` | template and data format of the detailed review page |
| `references/board-data.md` | fields of `board-data.json` |
