# evolve-ontology: improve an ontology with real tasks

> This page is for people and was written for this workflow package. The Agent follows [SKILL.md](SKILL.md), which mainly keeps the upstream text.

After an ontology has been in use for a while, this skill finds problems from successful and failed real tasks, makes a new version and compares it with the old one. **The old version is replaced only when the new one is proven better without a clear regression.**

## When to use it

| Situation | Use |
|---|---|
| The ontology is in use and some questions keep getting bad answers | this skill |
| There is no ontology yet | `build-ontology` |
| You only want to look | `explore-ontology` |
| You know exactly which definition is wrong | this skill as well; just say what is wrong |

## Before you start

- A published ontology and the `evo-semantic` service (see `vendor/evoontology/INSTALL.md`).
- Records of real tasks. Without them it collects questions and runs a batch on the current version first.
- A way to evaluate: against standard answers when they exist, otherwise with a model as judge.
- A **budget**: quick (2 rounds) or full (8 rounds, default). Every round runs tasks and evaluation, takes time and may cost model fees. Agree on a limit first.

## How to call it

Codex: `$evolve-ontology`. Claude Code: `/evolve-ontology`. For example:

- "Improve the order ontology with last month's analysis tasks, quick mode first."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Improve one round**

```text
Use `evolve-ontology` to improve the current ontology based on <location or time range of task records>,
focusing on <kind of question that works badly>.
Use quick mode first, 2 rounds at most. Explain the evaluation method and possible cost before the start and wait for my confirmation.
Replace the old version only when the new one is proven better without a clear regression.
```

**Only find problems first**

```text
Use `evolve-ontology` to analyze recent task records first and find the main problems of the current ontology and their causes.
Sort them by impact and explain how you would verify each one.
Do not create a new version or start an evaluation yet.
```

## What it does

1. **Fix the conditions**: old version, tasks, acceptance criteria and budget are fixed and not changed midway.
2. **Find problems**: compares successful and failed tasks and also looks for places where an analysis should have happened but did not.
3. **Find causes**: wrong content, awkward tools or a structure that does not support it.
4. **Change one thing**: each round tests one main cause; the old version stays and can be restored.
5. **Compare**: old and new version are evaluated under the same conditions. Better is accepted; otherwise the reason is recorded and the next idea is tried.

Changing questions, answers, scoring rules or the data split to raise the score is not allowed.

## What you get

- Accepted: the new version `ontology_vN` becomes active and the old one is kept.
- Not accepted: the old version stays, with a record of what was tried, why it failed and where to continue.
- The result page opens automatically with the conclusion of each round and a before/after comparison.

## What you decide

- The budget limit; costs beyond it are asked first.
- Which regressions are unacceptable.

## How it connects to other skills

- Before: `build-ontology` and a period of real use.
- After: `explore-ontology` to see the differences; write conclusions back into the architecture or Feature Plan.

## Source, license and trial results

- Upstream: ruc-datalab/EvoOntology, MIT license, see `UPSTREAM-LICENSE`.
- No round has been run in a real session yet.
- With few validation samples one improvement may be luck; it asks for another run.

## Folder contents

| File | Content |
|---|---|
| `references/exploration-guide.md` | how to change the approach when progress stalls |
| `references/workload-experience.md` | collecting tasks and recording runs |
| `references/ontology-layer-data-boundary.md` | keeping analysis data and validation data apart |
| `references/project-context.md`, `ontology-schema.md`, `ontology-interaction-protocol.md` | project configuration, content format, query protocol |
