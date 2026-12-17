# product-prd: write the product requirements document

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Writes the requirements you have discussed into the project's single `docs/PRD.md`: why, for whom, what is done, what is not done, and what counts as done. Only "why" and "what", no technical solution.

## When to use it

| Situation | Use |
|---|---|
| Requirements are mostly aligned and need a formal basis | this skill |
| Product scope or acceptance criteria changed | update with this skill; change it here before anything downstream |
| The requirement is still unclear | `understand-business` first |
| Rules shared by several functions | `product-spec` |
| Splitting functions and planning tasks | `feature-spec-planning` |
| Only adding documents for existing code | not this skill; follow the project's own conventions |

## Before you start

- Requirement material, conclusions from prototype discussions, decisions from conversations.
- You do not need answers to everything; open points are recorded as open questions.

## How to call it

Codex: `$product-prd`. Claude Code: `/product-prd`. For example:

- "Write the PRD from our discussion and list what is uncertain as questions."
- "The customer extended the export to all stores, update the PRD."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Write the PRD**

```text
Use `product-prd` to turn <location of requirement material> and our discussion so far into docs/PRD.md.
State why we do it, for whom, what we do and do not do, and what counts as done, with a source for every requirement.
List uncertain points as open questions. Do not invent goals or metrics.
Keep it as a draft for now and list everything I have to decide in one place.
```

**Update an existing PRD**

```text
Use `product-prd` to update docs/PRD.md: <describe what changed in scope or acceptance>.
Keep the existing IDs and do not rewrite the whole document.
Tell me which entries changed and which later documents are affected.
```

## What it does

1. Reads existing material and decisions and writes a draft (status `draft`).
2. Gives every requirement an ID, a source, a reason and a priority.
3. Adds at least one acceptance item per requirement, written as Given / When / Then.
4. Reviews the content: is the evidence sufficient, can goals be judged, do rules contradict each other.
5. Lists the points you have to decide. For a new project you see the key points at least once, and only after you agree does the status become `confirmed` and the validator run. Defaults it chose are marked "to be confirmed", never as agreed by you.

## IDs

| ID | Meaning |
|---|---|
| `REQ-001` | functional requirement |
| `NFR-001` | performance, security, privacy, availability and similar requirements |
| `AC-001` | acceptance criterion, linked to its requirement |

IDs are never reordered or reused; specs, tasks and acceptance refer to them.

## What you get

One `docs/PRD.md` with status `draft` or `confirmed`. There is only one per project.

## What you decide

- Target users, core flow, what is and is not done, priorities, quality floors.
- Which open questions block later work. A PRD with a blocking question cannot be `confirmed`.

Passing functional acceptance does not mean the business goal was reached. Business results are judged after real use, in the way the PRD defines.

## Scripts

```bash
python3 <skill folder>/scripts/validate_prd.py <project root> --require-confirmed
```

Checks sections, unique IDs, acceptance for every requirement and leftover template text. Leave out `--require-confirmed` while drafting. A passing script means the structure is complete, not that the requirements make sense, and it does not replace your confirmation.

## How it connects to other skills

- Before: requirement normalization or a prototype.
- After: `product-spec`, which only accepts a `confirmed` PRD.

## Limits and trial results

- The validator has unit tests. The skill was used in trials: after revision it asks you to confirm the key points before it continues.
- The trial "what should I do next" only tested the judgment "when the PRD is not confirmed, come back to this skill first".

## Folder contents

| File | Content |
|---|---|
| `assets/PRD.template.md` | PRD template |
| `references/quality-review.md` | content review points before confirmation |
| `scripts/validate_prd.py` | validator |
