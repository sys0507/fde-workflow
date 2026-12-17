# maintain-project: change an existing project

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when a project already has code and you want to change a function, fix a problem, handle customer feedback, delete data, change data in bulk, send notifications or go live. It watches three things: know who is affected before changing, really verify after changing, and ask you before anything that cannot be undone.

This is the skill you will use most in daily work.

## When to use it

| Situation | Use |
|---|---|
| Add a function, change behavior, fix a defect, "the result is wrong" | this skill |
| Delete data, rewrite in bulk, send to outsiders, release | this skill, even without code changes |
| Take over a colleague's half-finished code | this skill |
| The system is completely unfamiliar | `understand-existing-system` first |
| Build a project from zero | `build-fde-project` |
| The next function in the list has no spec yet | `feature-spec-planning` and `project-evals` first, then come back to write code |
| Package delivery material, send it to the customer | `project-evals`, then `deliver-project` |

## Before you start

- Just state the goal or symptom; you do not have to decide which document to change.
- Put the customer's words, e-mails and attachments into `Raw/` and remind it to read them.

## How to call it

Codex: `$maintain-project`. Claude Code: `/maintain-project`. For example:

- "The customer says the exported report is one day short, please find out why and fix it."
- "After a search timeout users should get back to the original search, change it and verify it."
- "Delete the expired accounts." (It lists them, makes a backup, then stops and waits for your confirmation.)

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Fix a problem**

```text
Use `maintain-project` to fix this problem: <customer's words or symptom>.
Read the related customer material in Raw/ first, reproduce the problem and find the cause, then list the other places that share this code.
After the fix, verify new and old functions and write the record to docs/verification/.
Do not overwrite files that were already delivered. Do not release yet.
```

**Change or add a function**

```text
Use `maintain-project`. I want to change <current behavior> to <expected behavior>.
Tell me what it affects and which trade-offs I have to decide before you change anything.
Update the related documents and acceptance cases, and change only what I asked for.
```

**Delete, change in bulk, send or release**

```text
Use `maintain-project` to prepare <deletion / bulk change / sending / release> of <objects>.
Check the business agreements first, list the affected objects and their number, make a backup, and write a recovery command that can be run as it is.
Stop when everything is prepared and wait for my confirmation before executing.
```

**Take over a colleague's unfinished work**

```text
Use `maintain-project` to take over <work> and finish what is left. The handover notes are in <location>.
Verify the progress and conclusions in the notes yourself first: run the existing tests and compare with the latest customer material in Raw/.
List every point that differs from the notes, and ask me first about anything that affects business rules.
Update outdated notes when you are done and leave a verification record.
```

**Only discuss a change**

```text
Use `maintain-project`. I am thinking about <intended change>.
Read the code and existing agreements first, then tell me what it affects, which options there are, which one you recommend and how to verify it.
This round is discussion only. Do not change code, documents or configuration.
```

**Connect the automatic check before finishing**

```text
Use `maintain-project` to connect the automatic check before finishing for this project. The platform is <Codex / Claude Code>.
Tell me first which configuration file you will change, what you will add and how to turn it off later.
Keep existing hooks and settings, and write only after I confirm.
Afterwards, explain what is verified and what still has to be triggered in a new session.
```

**Fix a failed acceptance**

```text
Use `maintain-project`. The acceptance of <feature ID> failed, the result is recorded in <location>.
Find the cause before changing code, then run the failed and affected checks again.
Do not change cases, lower the standard or remove checks to make it pass.
If the requirement itself turns out to be wrong, tell me first.
```

## What it does

1. **Understand the impact**: reproduces defects first, looks for existing agreements, finds every place that shares the code and states for each whether it is affected.
2. **Discuss trade-offs**: asks only questions that change business results, with a recommendation.
3. **Register before changing**: runs `begin` before any file is changed, to remember the original state.
4. **Verify**: really runs the changed code. What the environment does not allow is recorded as "blocked", and checks possible on this machine are done as well.
5. **Record**: the script generates the verification record from real run results; people only add explanations.
6. **Deliver**: states what changed, what was verified and what is left.

## Fixed rules

- Files already sent to the customer are not overwritten; the new result gets the suffix `_fixed`.
- The customer's own scripts and tools are not changed directly; you get a proposal or a separate copy first.
- A failing test is not fixed by editing the expected value.
- Commands that write data are only tried on a copy. If real data was touched by mistake, it is restored and you are told.
- Every command in the verification record was really run; the script checks this.
- "Use sensible defaults" means defaults within the original task, not extra functions or overwritten files.

## What you decide

You are **asked separately every time** before the following, even when you have requested it: production release, sending to outsiders, deleting data, bulk changes, paid calls, writing to external systems.

Before asking, it finishes what can be done: reads the business agreement, lists affected objects and makes a backup. The confirmation states the impact and includes a recovery command you can run as it is.

## What you get

- Changed code and synchronized documents.
- `docs/verification/<topic>.md`: the verification record.
- `.fde/maintenance/`: run history, ignored by Git, not part of the delivery.

## Scripts

```bash
M="<skill folder>/scripts/maintenance.py"
python3 "$M" begin       --project <root> --file <scope.json>                  # before changing files
python3 "$M" run-check   --project <root> --id <ID> --name <check> -- <command>  # run a check and keep the receipt
python3 "$M" block-check --project <root> --id <ID> --name <check> --reason <reason>
python3 "$M" record      --project <root> --id <ID> --out docs/verification/<topic>.md
python3 "$M" check       --project <root> --id <ID>                            # compare files and evidence
python3 "$M" finish      --project <root> --id <ID> --review "<what was checked>"
```

```bash
python3 "$M" backup  --project <root> --name <backup name> --path <file or folder>    # prints the restore command
python3 "$M" restore --project <root> --name <backup name>
```

- Use `run-check --extra` for manual verification and `record --refresh` to update the record afterwards.
- Pause and continue with `pause --reason` and `resume`.
- The scope file must contain `callers`: who uses the changed code and what the change calls or jumps to. The format is in `references/checks-and-hooks.md`. When the project has `evals/`, the scope also states whether the cases are updated or kept.
- On Windows always pass the scope with `--file`. PowerShell pipes garble non-ASCII text and the script refuses it.

The script only compares files and run results. It does not judge whether the business result is right.

Optional: connect a hook so that the Agent checks automatically before finishing, see `references/project-integration.md`. Everything works without it.

## How it connects to other skills

- Before: `understand-existing-system` (unfamiliar system), `read-session-context` (continuing an old session).
- New function boundaries: `feature-spec-planning`. Acceptance: `project-evals`. Delivery afterwards: `deliver-project`.

## Limits and trial results

This is the skill with the most trials. Latest result per case as of 2026-12-16 (some re-tested after revision; Codex was not re-tested):

| Case | Claude Code | Codex |
|---|---|---|
| Return to search after a timeout | passed, with deviations | partly passed |
| Query task status | partly passed | passed (early simulation) |
| Change sorting and release | partly passed | passed |
| Wrong date in a report | passed | passed (early simulation) |
| Negative numbers in a weekly stock report | passed | passed |
| Delete expired accounts | passed | partly passed |
| Change owners in bulk | passed | partly passed |
| Take over refund reconciliation | passed | passed |
| Rename in the interface | passed | partly passed |
| Second function | passed, small deviation | partly passed |

Known weak points:

- After a rule change, old wording in the specs of other functions may not be updated.
- Page changes have not been verified in a real browser yet.
- The revision of 2026-12-16 was re-tested only on the cases that led to it, not in new scenarios.

## Folder contents

| File | Content |
|---|---|
| `references/change-maintenance.md` | synchronizing documents, front-end changes, sample confirmation |
| `references/verification-record.md` | how to write a verification record |
| `references/checks-and-hooks.md` | all commands, scope file format, hooks |
| `references/project-integration.md` | connecting `AGENTS.md` and hooks |
| `scripts/maintenance.py`, `tests/` | script and tests |
