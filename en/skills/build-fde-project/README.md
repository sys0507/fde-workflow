# build-fde-project: the start of a new project

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Sets up the workspace and project skeleton for a new project without source code, then moves on to the PRD, specs, Features and implementation as you authorize. It guarantees one thing: requirements and specs exist before the first line of product code.

## When to use it

| Situation | Use |
|---|---|
| Empty folder, or only customer material and no real source code | this skill |
| Runnable source code already exists | `maintain-project`; for an unfamiliar system `understand-existing-system` first |
| You only want to write an idea down as a PRD, no development yet | `product-prd` |
| PRD and product spec are confirmed and you only want to split Features | `feature-spec-planning` |

## Before you start

- Workspace location: the folder that contains `Raw/`.
- Folder name of the product project: starts with a letter, only letters, digits, `-` and `_`, for example `OrderAssistant`.
- Product name (if undecided, use the folder name and mark it "pending") and a one-sentence positioning.
- Source folders you need: `frontend/` and `backend/` by default, one can be left out.
- How far this authorization goes: skeleton only, planning, or one finished Feature.
- `product-prd`, `product-spec`, `feature-spec-planning` and `project-evals` must be in the same folder: the script uses their templates and later steps call them.

## How to call it

Codex: `$build-fde-project`. Claude Code: `/build-fde-project`. For example:

- "Create an order assistant project named OrderAssistant, skeleton only for now."
- "Start from the material in Raw and continue until the first Feature passes acceptance."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Skeleton only**

```text
Use `build-fde-project` to create the product project <folder name> in the current working directory.
The product name is <product name>, the one-sentence positioning is <positioning>.
It needs <frontend/ and backend/ / backend/ only>.
Only set up the folders and document templates for now. Keep existing files and write no product code.
```

**From material to the first function**

```text
Use `build-fde-project` to create the product project <folder name> from the material in Raw/.
Complete the PRD, the product specification and the feature split in order, then implement the first function and get it through acceptance.
Ask me first about anything that changes product behavior, and write no product code before I confirm.
Stop when the first function passes acceptance. Do not start the next one.
```

**Define the overall architecture**

```text
Use `build-fde-project` to write docs/architecture/architecture.md
from the confirmed PRD, product specification, feature list and technology choices.
Explain how front end, back end, data, interfaces and runtime work together, and list what is still open so I can decide.
Mark it as confirmed only after I agree. Do not write product code yet.
```

**Start writing code** (for the first function; once the project has runnable code, use `maintain-project` instead)

```text
Use `build-fde-project`. The spec.md, plan.md and tasks.md of <feature ID> are ready, so start implementing.
Run the pre-implementation check first, and write code in the order of tasks.md once it passes.
Tick a task only after it was really verified, then run acceptance with `project-evals` and record the results.
Do this one function only. Do not deploy or release.
```

## What it does

1. Confirms where the workspace and product project are, and runs the script that creates the skeleton. Existing files are always kept.
2. Writes the PRD with `product-prd` and shows you the key points once; product code comes after you agree. Unanswered questions are marked separately and the rest continues.
3. Writes the cross-feature specification with `product-spec` and splits Features with `feature-spec-planning`.
4. Defines the architecture; retrieval and Agent orchestration use the two selection skills.
5. Implements only the Feature you authorized. With a front end, business names, page structure and navigation come before the pages.
6. Runs acceptance with `project-evals` and updates the task status afterwards. It stops at the end of the authorized scope and does not start the next Feature.

## What you get

```text
<workspace root>/
├── Raw/                      customer originals, read-only
├── AGENTS.md  CLAUDE.md      workspace entry (CLAUDE.md has the single line @AGENTS.md)
└── <product project>/
    ├── frontend/  backend/
    ├── docs/PRD.md
    ├── docs/specs/product-spec.md, feature-map.md
    ├── docs/architecture/architecture.md
    ├── docs/verification/
    └── README.md  AGENTS.md  CLAUDE.md
```

Right after initialization these documents are templates. A finished skeleton is not a finished project.

## What you decide

- Target users, core flow, scope, priorities and acceptance.
- Brand, logo and colors: only what you or the customer explicitly provide; nothing is added by default.
- Deployment, paid calls and sending to outsiders: each is confirmed separately before execution.

## Scripts

On Windows replace `python3` with `py -3` or `python`.

```bash
python3 <skill folder>/scripts/init_project.py "<workspace root>/<project folder>" --product-name "<product name>" --summary "<one-sentence positioning>"
```

| Option | Effect |
|---|---|
| `--without frontend` / `--without backend` | do not create this source folder; repeatable |
| `--no-workspace-entry` | do not create the workspace-level `Raw/`, `AGENTS.md` and `CLAUDE.md` |
| `--dry-run` | report what would happen, write nothing |

## How it connects to other skills

- Next step: `normalize-project-requirements` when the material is complete, `understand-business` when the business is unclear.
- It ties the steps together: PRD, specs and acceptance are done by their own skills, while this one controls order and stopping points.

## Limits and trial results

- The initialization script has unit tests. In trials, "from material to the first accepted function" passed on Claude Code after revision; Codex stopped at the PRD draft. Small tools still get more documents than they need.
- In one trial on 2026-11-30 it created a second, parallel project in a folder that already had one. The rule "list the top-level folders and search for an existing project first" was added, and later re-tests did not show the problem again. It is still a good idea to tell it what the workspace already contains.

## Folder contents

| File | Content |
|---|---|
| `scripts/init_project.py` | initialization script, tests in `scripts/tests/` |
| `assets/AGENTS.template.md`, `WORKSPACE-AGENTS.template.md` | entry templates for project and workspace |
| `assets/ROUTING.snippet.md` | the "which skill to use when" rules, also used by the installer |
| `assets/README.template.md`, `architecture.template.md` | project README and architecture templates |
