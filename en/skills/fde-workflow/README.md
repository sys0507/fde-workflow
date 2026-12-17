# fde-workflow: start here when you don't know where to start

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

The entry to the whole set of FDE skills. It looks at the project, listens to what you want, and tells you which step you are at, which skill to use and where to stop.

It only judges and hands over; the actual work is done by the matching skill.

## When to use it

- You don't know what to do next or which skill to use.
- You have just joined a project and want to know its stage.
- You want advice without any files being touched.

When you already know the skill, use it directly.

## How to call it

Codex: `$fde-workflow`. Claude Code: `/fde-workflow`. For example:

- "What should this order project do next? Don't change anything yet, just advise me."
- "I have interview notes. Where do I start?"

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Advice first, no files touched**

```text
Use `fde-workflow` to look at the current state of this project. Tell me which stage it is in,
what is missing, which skill comes next and which conditions it needs.
Distinguish files you have read from files whose names you only saw.
Only give advice for now. Do not write files or change code.
```

**State the goal, let it choose the path and start**

```text
Use `fde-workflow`. This time I want to: <goal in one sentence>.
First decide which path this is, what the minimum output is and where to stop,
then switch to the matching skill and start.
Ask me separately before operations such as releasing, sending to outsiders or deleting data.
```

## Six paths

| Path | Your situation | Starting skill | Where it stops |
|---|---|---|---|
| A | discussion only | this skill | advice given |
| B | the requirement is unclear | `understand-business` or `normalize-project-requirements` | the understanding is handed to you for review |
| C | new project | `build-fde-project` | the authorized function passes acceptance |
| D | change an existing system | `understand-existing-system` for an unfamiliar system, then `maintain-project` | new and old functions verified and recorded |
| E | fix a defect, handle customer feedback | `maintain-project` | the original acceptance passes again |
| F | delivery or handover | `project-evals`, then `deliver-project` | material complete, missing items stated |

Each path does only what it needs; you never have to go through all 27 skills. Flowcharts and the complete order are under "Order of Use" in the [skill guide](references/skill-catalog.md).

## What you get

In a discussion you always get four things:

1. The current stage and the files this is based on.
2. What is missing.
3. The next skill and the conditions for entering it.
4. What you or others have to decide.

A discussion writes no files and changes no code. When you have clearly asked for work, it goes straight to the matching skill without asking again.

## What you decide

Releasing, sending to outsiders, deleting data, paid calls and writing to external systems are always confirmed separately before execution.

## Keep it working reliably

With many skills installed, the platform may show only names without descriptions, and automatic matching stops working. The installer writes "Which skill to use when" into the workspace `AGENTS.md`. In trials this section made the main difference, so do not delete it.

## Limits and trial results

- Trial "discuss only, don't act": passed on Claude Code; partly passed on Codex, which forgot to mention that functions still had to be split.
- Known small problem: it occasionally describes unread files by their names.
- There is no script for choosing the path; it relies on the Agent reading the current state.

## Folder contents

| File | Content |
|---|---|
| `references/skill-catalog.md` | guide: order charts, purpose of each skill, connections, choices that are easy to confuse |
| `references/conventions.md` | shared conventions: platform differences, folder layout, IDs, statuses |
