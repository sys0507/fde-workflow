# product-spec: rules shared by several functions

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Turns the confirmed PRD into one product specification, `docs/specs/product-spec.md`, so that all functions share the same objects, states and rules.

An example: "plan approved" does not mean "executed", and "issue closed" does not mean "contract fulfilled". When every function defines such meanings on its own, pages, reports and the Agent give different answers.

## When to use it

| Situation | Use |
|---|---|
| The PRD is confirmed and functions are about to be split | this skill |
| A shared state or rule changed | update with this skill |
| Product scope or acceptance changed | back to `product-prd` first |
| Only the behavior of one function is affected | change that function's Spec with `feature-spec-planning` |
| Choosing technology or defining architecture | the architecture document, not here |

## Before you start

- `docs/PRD.md` with status `confirmed`. Without it the skill stops.

## How to call it

Codex: `$product-spec`. Claude Code: `/product-spec`. For example:

- "The PRD is confirmed, write the product specification."
- "Orders get a new status 'partly shipped'. Update the product spec and tell me which functions are affected."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Write the product specification**

```text
Use `product-spec` to turn the confirmed docs/PRD.md into docs/specs/product-spec.md.
Define the objects, states, rules and failure handling that several functions share, and link each one to the requirements and acceptance in the PRD.
Do not write technology choices. If you find a new requirement the PRD does not cover, tell me first instead of adding it.
List the meanings I need to confirm in one place.
```

**A shared rule changed**

```text
Use `product-spec` to update the product specification: <describe which object, state or rule changes>.
Tell me which functions are affected first, and make the change after I confirm. Keep the IDs unchanged.
```

## What it does

1. Runs the PRD check first.
2. Defines shared objects, how states change, rules no single function may rewrite, failure recovery, and security and privacy boundaries.
3. Gives each rule an ID such as `PSC-001` and links it to the requirement and acceptance in the PRD.
4. Checks whether the same object is defined in contradicting ways in different sections.
5. Presents the decisions that affect several functions together, then sets the status to `confirmed` and validates.

## What you get

One `docs/specs/product-spec.md`. Very large topics may move to `docs/specs/shared/`, while the main document keeps summary, ID and link.

## What you decide

- The exact meaning of objects and states, and which transitions are allowed.
- Overall acceptance gates that only several functions together can prove.

When it finds a new requirement while writing, it goes back to the PRD instead of quietly adding it here.

## Scripts

```bash
python3 <skill folder>/scripts/validate_product_spec.py <project root> --require-confirmed
```

Checks that the PRD is confirmed, IDs are unique, every requirement and acceptance item of the PRD has a matching rule and every rule has text. It does not judge whether the solution is good.

## How it connects to other skills

- Before: `product-prd`.
- After: `feature-spec-planning`.

## Limits and trial results

- The validator has unit tests. The skill was used in trials and its output passed validation.

## Folder contents

| File | Content |
|---|---|
| `assets/product-spec.template.md` | product spec template |
| `scripts/validate_product_spec.py` | validator |
