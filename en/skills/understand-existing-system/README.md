# understand-existing-system: understand a system that already exists

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when you take over an unfamiliar system. It compares source code, documents and what you tell it, describes how the system works now and records the matching code locations for later changes.

It only describes the current state. It writes no new requirements, chooses no solution and changes no code.

## When to use it

| Situation | Use |
|---|---|
| You take over an unfamiliar project and want to understand it before changing it | this skill |
| You know the system and want to change it directly | `maintain-project` |
| You want to understand the business itself, and there is no system | `understand-business` |

## Before you start

- The source folder and existing design documents, interface descriptions and operations material.
- The business area you care about. The more specific, the deeper it reads. Without a scope it gives an overview of functions and modules first and lets you choose.

## How to call it

Codex: `$understand-existing-system`. Claude Code: `/understand-existing-system`. For example:

- "Help me understand how the search of this shop works, don't change code."
- "Next month we change stock deduction. Map the current flow and code locations first."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Understand one business area**

```text
Use `understand-existing-system` to find out from source code and existing documents how <function or business>
works now: where it starts, how it is processed, how data changes and what happens on failure.
Write it to docs/existing-system/ with code locations and evidence, and register the entry in the project AGENTS.md.
List both sides where documents and code disagree. Only map the current state. Do not change code.
```

**Overview first**

```text
Use `understand-existing-system`. I have just taken over this project, so give me an overview of its functions and modules first,
and say which parts you have looked at and which you have not.
Go into detail after I choose the focus. Do not change any code or configuration yet.
```

## What it does

1. Finds the actual source project and separates it from the outer workspace.
2. Follows one business chain: who triggers it -> function entry -> processing -> data and state -> result or failure.
3. When documents and code disagree, records both without choosing for you.
4. Looks up what the code can answer and asks you only about things it cannot, such as historical reasons.
5. Writes the material and registers the entry and real source paths in the project `AGENTS.md`.

## What you get

```text
docs/existing-system/
├── index.md            business covered, version looked at, what is not verified
└── <topic>.md          functions, flow, agreements, code locations, differences and unknowns
```

Every judgment states its basis: reading code, actually running it, documents, people's statements or inference.

## What you decide

- Which side is right for the business when documents and code contradict each other.
- New change ideas are recorded separately and passed on; they are not mixed into the current state.

## How it connects to other skills

- After: `maintain-project` to change code, `product-prd` to write new requirements.
- `product-prd`, `product-spec`, `feature-spec-planning` and `maintain-project` read this material as needed.

## Limits and trial results

- It needs `vendor/existing-system-methods/` from the workflow package. The installer in the package root installs it as well; when you copy this skill alone, take it along.
- It does not use the network, start services or access production systems.
- There is no dedicated trial case. It was used together with `maintain-project` in some trial sessions.

## Folder contents

| File | Content |
|---|---|
| `references/output-contract.md` | structure of the material and registration in `AGENTS.md` |
| `references/method-sources.md` | index of the local method material |
