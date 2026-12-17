# build-frontend-prototype: a prototype the customer can click through

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Turns requirements into clickable pages with simulated data that show how the system will be used, so the customer can point out directly where it differs from what they expect.

It is a tool for discussion, not the product: there is no real back end, and technology and rules of the prototype do not automatically become the formal solution.

## When to use it

| Situation | Use |
|---|---|
| Align process, pages and presentation with the customer | this skill |
| Only check for yourself whether requirements match up | `review-project-requirements` |
| Change pages of an existing production system | `maintain-project` |
| The product has no interface (command line, batch job, data pipeline, API) | skip this step |

## Before you start

- Requirement material, as much as you have. No PRD, design or technical solution is needed first.
- Ideally three things: what the customer should understand or confirm this time, how you want to present it with any references, and whether there are brand rules.

## How to call it

Codex: `$build-frontend-prototype`. Claude Code: `/build-frontend-prototype`. For example:

- "Make a clickable prototype from the material in Raw, the customer should see how delayed orders are followed up."
- "Only the overall design this time, no page code."

A more complete starting prompt is in section 3 of [INSTALL.md](INSTALL.md).

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Make a clickable prototype**

```text
Use `build-frontend-prototype` to make a clickable prototype from <location of requirement material>
so that the customer understands how <business process to discuss> will work in the future.
Do the overall design first, then the pages, with simulated data and no real back end.
Put the design record in docs/03_prototype-design/ and the pages in docs/04_frontend-prototype/.
Tell me how to open it, in which order to go through it and which assumptions are not confirmed yet.
```

**Design only first**

```text
Use `build-frontend-prototype` for the overall design only this time, without page code.
Explain which pages there are, what each is responsible for, how to move between them and which information is shared.
Write it to docs/03_prototype-design/design.md and list the questions to discuss with the customer.
```

## What it does

1. Settles what to discuss with the customer this round.
2. Designs the whole system first: which functions carry the requirements, how pages divide the work, which states are shared.
3. Designs each page: main work area, how to find things in lists, scrolling, and what is kept after opening something and returning.
4. Implements it in the simplest way. New prototypes are several HTML pages with shared CSS and a little JavaScript, without a framework.
5. Walks through it by core requirement and checks whether work can be done without breaks.
6. After feedback it changes the same prototype instead of starting another.

## What you get

```text
docs/03_prototype-design/
├── design.md           overall design, scenarios, assumptions to discuss, feedback
└── verification.md     what was really looked at and what was not
docs/04_frontend-prototype/
├── README.md           how to open it, in which order, how to reset
├── index.html, <business page>.html
└── assets/             styles, scripts, simulated data
```

Local preview (run in the project root):

```bash
python3 -m http.server 5198 --bind 127.0.0.1 --directory docs/04_frontend-prototype
```

## What you decide

- Whether the proposed process meets the customer's expectation. Until the customer responds, everything stays "to be discussed".
- When to stop: once the core requirements are visible and the main process can be walked through, it is ready for the discussion.

## How it connects to other skills

- Before: `review-project-requirements` (optional) or any requirement material.
- After: usage the customer approves goes into `product-prd`.
- `build-fde-project` and `maintain-project` also use its [product design method](references/product-design.md) for production pages.

## Limits and trial results

- There are no scripts or automatic tests; look at the result in a browser.
- The optional React route was run on macOS only; the Ant Design route was not run.
- There is no separate trial record for this generalized version yet.

## Folder contents

| File | Content |
|---|---|
| `INSTALL.md` | environment, starting prompt, preview, optional frameworks |
| `references/product-design.md` | design method for page space, lists, navigation and names |
| `references/design-template.md` | template for `design.md` |
| `references/output-contract.md` | folders 01-04 |
| `references/stack-selection.md` | when a framework is needed |
| `references/emil-design-eng.md`, `provenance.md` | method for motion and details, with source and license |
| `references/validation.md` | what has been verified so far |
