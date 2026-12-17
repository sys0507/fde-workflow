# select-rag-architecture: choose a route for knowledge retrieval

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when a system has to look things up, find evidence or answer business questions: is a database query enough, or do you need full-text search, vector search, a document tree, a knowledge graph or a combination? It starts from your real questions and picks the simplest solution that meets the requirement.

## When to use it

| Situation | Use |
|---|---|
| You don't know which retrieval to use, or the current one works badly | this skill |
| You only need to parse PDFs or spreadsheets | `prepare-business-data` |
| The tool is chosen and you call it once | that tool directly |
| The question is who executes, where state is stored and how failures recover | `select-agent-architecture` |

## Before you start

- A few representative real questions and what a good answer looks like.
- A description of the data: which material, how often it changes, who may see it.
- Limits: external services, latency and cost, existing frameworks.

When representative questions are missing, it adds a few from the requirements and marks them.

## How to call it

Codex: `$select-rag-architecture`. Claude Code: `/select-rag-architecture`. For example:

- "Support staff must answer questions from product manuals. Which retrieval should we use? Selection only, install nothing."
- "Our vector search keeps missing part numbers. Compare ways to fix it."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Selection only**

```text
Use `select-rag-architecture`. The system must <questions to answer or content to look up>,
the material is in <location or description>, and the limits are <external transfer, latency, cost and so on>.
Give the recommended solution, the reasons, why others were not chosen and what would change the conclusion.
Start from the simplest solution that meets the requirement. Do not install anything or build an index yet.
```

**Improve existing retrieval**

```text
Use `select-rag-architecture`. The current retrieval works badly for <kind of question>.
First find out whether the problem is in parsing, retrieval or answering,
then compare the current solution with one improved solution on <a few representative questions> and record the actual results.
Do not enter scores for anything that was not run. Do not replace the index in use.
```

## Some rules of thumb

| Kind of question | Consider first |
|---|---|
| Known ID, fixed field | a direct query |
| Counts, groups, complete lists | structured queries such as SQL, not inference from similar fragments |
| An answer inside a piece of text | full-text or basic vector search |
| IDs and everyday words mixed | hybrid keyword and vector search |
| Long manuals, several chapters | retrieval that keeps the heading hierarchy |
| Same name with different meaning, different definitions | term mapping first, an ontology only when necessary |

Different kinds of questions can take different routes.

## Three levels

1. **Selection**: recommendation, reasons, why not others and what would overturn it. Nothing is installed or indexed.
2. **Verification**: within the samples and budget you allow, compares the simplest solution with one candidate on representative questions. No scores for anything that was not run.
3. **Building**: only when you ask for it, builds the minimal runnable version in the project.

When you don't say which level, it treats the request as selection.

## What you get

A decision in the existing architecture document or Feature Plan, or in the built-in template when there is no place for it. The reply distinguishes recommended, compared, built and verified.

## What you decide

- Whether external services may be used and how much may be spent.
- Business definitions, such as what counts as "in transit".

## How it connects to other skills

- Before: the Map of `feature-spec-planning` is confirmed and there is a retrieval need.
- Data is not parsed yet: `prepare-business-data`. Concepts must be unified: `build-ontology`.
- Agent orchestration is needed too: settle retrieval first, then `select-agent-architecture`.

## Limits and trial results

- It includes no database, model service or one-click deployment.
- Technical material was checked on 2026-10-13; read the official documentation before adopting something.
- There is no script and no separate trial record yet.

## Folder contents

| File | Content |
|---|---|
| `references/strategy-selection.md` | how to choose a route by task |
| `references/evaluation.md` | how to compare and when to stop |
| `references/build-handoff.md` | building and handover |
| `assets/decision.template.md` | decision template |
