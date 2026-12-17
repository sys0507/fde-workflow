# feature-spec-planning: split functions, write specs, plan tasks

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Used in two stages: first split the product into functions (Features) and record them in one table; then write three documents for the function you select: what to do, how to do it, and the tasks.

It only plans and never writes code.

## When to use it

| Situation | Use |
|---|---|
| PRD and product spec are confirmed and the product must be split | this skill, Feature Map |
| A function is about to start | this skill, expand the three documents |
| An existing function must be adjusted | this skill, keep the ID and change only what is affected |
| Scope or acceptance is missing | back to `product-prd` |
| Shared objects or states are unclear | back to `product-spec` |

## Before you start

- A `confirmed` PRD and product spec. Drafts are fine for discussing a split, but assumptions will be marked.
- The architecture must be clear before the implementation plan is written.

## How to call it

Codex: `$feature-spec-planning`. Claude Code: `/feature-spec-planning`. For example:

- "Let's discuss how to split this product into functions, don't write files yet."
- "The Map is fine, expand F001."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Discuss the split first**

```text
Use `feature-spec-planning` to recommend how to split the functions, based on the confirmed PRD and product specification.
Explain the result, scope and dependencies of each function, and how it can be verified on its own.
Only discuss for now. Do not write files.
```

**Expand one function**

```text
Use `feature-spec-planning` to expand <feature ID, for example F001>: write spec.md, plan.md and tasks.md,
and design the acceptance cases with `project-evals`.
Base the plan on the real code and the settled architecture, and tell me first where the architecture is still open.
Run the pre-implementation check when you are done. Plan this one function only and do not write code.
```

**Settle the split and write the feature list**

```text
Use `feature-spec-planning` to split the functions from the confirmed PRD and product specification.
Show me the recommended split, dependencies and development order first,
and write docs/specs/feature-map.md after I confirm.
Only do the feature list. Do not expand the spec of each function yet.
```

## What it does

1. **Split**: recommends one split with the result, scope, dependencies and independent verification of each function. After you confirm, it goes into `feature-map.md`.
2. **spec.md (what)**: flow, states, boundaries, failure and recovery, acceptance. No technology choices.
3. **Acceptance cases**: as soon as the acceptance criteria are clear, cases are written with `project-evals`, before implementation.
4. **plan.md (how)**: based on real code and architecture: files to change, order, risks and how each acceptance item is verified.
5. **tasks.md (tasks)**: every task is a result that can be completed and verified alone. Usually 6-18; more than 18 need a reason.

## What you get

```text
docs/specs/
├── feature-map.md              feature list: IDs, scope, dependencies, status
└── F001-<name>/
    ├── spec.md    plan.md    tasks.md
evals/F001.json                 acceptance cases, created by project-evals
```

Tasks are not split by front end and back end or by a fixed time.

## Status

| Document | Status changes |
|---|---|
| Feature Map | `draft` -> `confirmed` |
| `spec.md`, `plan.md` | `draft` -> `ready` |
| `tasks.md`, rows in the Map | `planned` -> `in-progress` -> `completed` |

Work starts only after the three documents pass the ready check. A task is ticked only with real verification evidence.

## Scripts

```bash
# before implementation
python3 <skill folder>/scripts/validate_feature_specs.py <project root> --feature F001 --require-ready

# after completion
python3 <skill folder>/scripts/validate_feature_specs.py <project root> --feature F001 --require-complete
```

`--feature` can be repeated. The script checks IDs, coverage, dependencies and format; before implementation it also requires `evals/FNNN.json` to exist and cover every acceptance criterion. It does not judge whether the plan is sensible.

## What you decide

- Boundaries and order of the functions.
- Which functions to expand this time. Others are not expanded automatically.

## How it connects to other skills

- Before: `product-spec`; when the technical route is unclear, `select-rag-architecture` or `select-agent-architecture` first.
- After: `project-evals` writes the cases, then the tasks are implemented; changes to an existing project use `maintain-project`.

## Limits and trial results

- The validator has unit tests. The skill was used in trials; after revision, specs and cases come before code.

## Folder contents

| File | Content |
|---|---|
| `assets/` | templates for Map, spec, plan and tasks |
| `references/feature-decomposition.md` | how to split functions |
| `scripts/validate_feature_specs.py` | validator |
