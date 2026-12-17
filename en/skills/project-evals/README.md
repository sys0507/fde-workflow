# project-evals: find out whether it is really right

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Turns the acceptance criteria of a requirement into concrete checks: which input, which operation, what should be visible. Once the function is done, it really runs them and records the results.

It evaluates the behavior of your project, not how good a skill is or which coding Agent is stronger.

## When to use it

| Time | What to do |
|---|---|
| Acceptance criteria have just been written | **design cases**, no need to wait for code |
| A function is finished | **bind and run** real checks |
| After a change | rerun only what is affected |
| Before delivery | **combined acceptance** across functions |

When a problem has to be fixed, use `maintain-project`.

## Before you start

- Written acceptance criteria, usually in the PRD and Feature Spec.
- Without these documents, keep the project's tests and acceptance; you do not have to add documents for this skill.

## How to call it

Codex: `$project-evals`. Claude Code: `/project-evals`. For example:

- "Write acceptance cases for F001, don't run them yet."
- "Run the acceptance of F001 and record the results."
- "We are about to deliver, do an overall acceptance."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Design cases**

```text
Use `project-evals` to design cases from the acceptance criteria of <feature ID, for example F001>.
Save them in evals/ with input, operation and expected result.
Cover failures and boundary situations as well as the normal case.
Mark metrics without a basis as to be decided. Only design for now, do not run anything.
```

**Run acceptance**

```text
Use `project-evals` to run the acceptance cases of <feature ID>, preferring the project's existing tests.
Record the actual commands, results and unverified parts in docs/verification/.
Report failures as they are. Do not change cases or lower the standard, and do not change code yet.
```

**Overall acceptance before delivery**

```text
Use `project-evals` for an overall acceptance across functions of everything in this delivery.
List item by item what passed, failed, was not run or is blocked by the environment, and explain the basis.
```

**Rerun affected acceptance after a change**

```text
Use `project-evals`. The change just completed is <change>.
Find the affected cases, keep their IDs, update what needs adjusting and run them again.
Results that are unaffected and whose input did not change can be kept; mark outdated ones.
Expected results may change only because a requirement changed, never to make a check pass.
```

**The project has no requirement documents**

```text
Use `project-evals`. This project has no PRD or specs, so look at the existing tests, instructions and customer requirements first,
then put together repeatable acceptance checks for <function or flow>, preferring existing tests.
Do not write a full set of requirement documents for this, and do not take the current behavior of the code as the right answer.
List expectations without a basis and ask me.
```

**Evaluate the quality of AI answers**

```text
Use `project-evals` to design an evaluation of answer quality for <AI function>.
State which samples are used, how they are scored, how often they are repeated and where the pass threshold comes from, and record model and prompt versions.
Let me score part of the samples by hand first to check whether the scoring method is accurate.
Mark thresholds without a basis as to be decided. Tell me the approximate cost and wait for my confirmation before calling a paid model.
```

## What it does

1. Maps every acceptance criterion to at least one case, with input and expectation concrete enough to tell right from wrong.
2. Looks for existing tests and uses them when they prove the same thing.
3. Adds a minimal check when none exists: a command when it can be automated, otherwise clear steps and the evidence to keep.
4. Runs and records. A failure stays a failure; cases, standards and expectations are not changed to make it pass.

A successful build, a page that opens or an interface that returns 200 is not a passed acceptance.

## What you get

| Location | Content |
|---|---|
| `evals/F001.json` | cases of one function |
| `evals/product.json` | cases that only several functions together can prove |
| `docs/verification/` | run records: version, command, result, unverified parts |

## Result states

| State | Meaning |
|---|---|
| `pass` / `fail` | really run, passed or failed |
| `not_run` | not run yet |
| `blocked` | the environment does not allow it |
| `stale` | was run, but code or data changed afterwards |
| `error` | the command itself went wrong |

## Scripts

```bash
# check whether the cases are written completely
python3 <skill folder>/scripts/validate_evals.py <project root> --suite evals/F001.json

# before running: make sure every case has a real check
python3 <skill folder>/scripts/validate_evals.py <project root> --suite evals/F001.json --require-bound
```

The script **checks the format only and runs no tests**. `behavior: not_evaluated` in the output is a reminder of that.

## What you decide

- Thresholds such as accuracy or response time. Without a basis it writes "to be decided" instead of setting 95% itself.
- Whether paid models or external services may be called.

## How it connects to other skills

- Before: `feature-spec-planning` writes the acceptance criteria.
- On failure: `maintain-project` fixes it, then rerun.
- When everything passes: `deliver-project`.

## Limits and trial results

- The validator has unit tests.
- It was used in trials, including combined acceptance before delivery. In one trial Codex updated the existing acceptance cases while Claude Code missed them in all three runs; a reminder was then added to `maintain-project`, which has not been re-tested.
- Evaluation of AI answers: it only explains how to use the project's scoring script or human scoring; there is no ready-made sample set or scoring template.

## Folder contents

| File | Content |
|---|---|
| `references/eval-format.md` | case format and example |
| `references/execution.md` | how to run and record, and how it works with maintenance |
| `scripts/validate_evals.py` | format validator |
