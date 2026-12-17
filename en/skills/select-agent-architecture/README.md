# select-agent-architecture: choose how an Agent runs

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it when a system has several tools, waits for people or may be interrupted and resumed. It first finds out who does what, where state is stored and what happens on failure, then compares plain code, LangGraph, AgentScope, Pi, DeepSeek Harness, Hermes, Codex, the Claude Agent SDK and others.

Often the conclusion is that plain code is enough.

## When to use it

| Situation | Use |
|---|---|
| A task involves several tools, persistent state, human confirmation or failure recovery | this skill |
| An existing Agent architecture has problems | this skill; it changes only the concrete gap |
| The question is how to look things up | `select-rag-architecture` |
| You want to compare which model is better | outside its scope |

## Before you start

Think about five things; it asks about what is unclear:

1. Are the steps fixed, or must a model decide as it goes?
2. Are actions read-only, reversible, or do they change business data? Who approves?
3. Which state must be restored after a restart?
4. Do you really need several independent roles?
5. Do you want to extend an application, embed a ready-made Agent or get help writing code?

## How to call it

Codex: `$select-agent-architecture`. Claude Code: `/select-agent-architecture`. For example:

- "The review has to wait for a manager, maybe a whole day. How should we design it?"
- "We plan to use LangGraph. Is it a good fit?"

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Selection only**

```text
Use `select-agent-architecture`. The business process is <short description of steps>,
where <which steps> need human confirmation and possible interruptions are <how long it waits, whether it restarts>.
First explain who does what, where state is stored and how to recover after a failure, then compare suitable solutions.
If plain code is enough, say so. Do not install any framework yet.
```

**Check an existing choice**

```text
Use `select-agent-architecture`. We plan to use <framework> for <task>.
Check whether it fits, especially pause and recovery, repeated execution, permissions and human confirmation.
Do not switch frameworks on your own. If there is a conflict, explain the concrete problem and the smallest change.
```

## Some rules of thumb

| Situation | Consider first |
|---|---|
| Few fixed steps | plain code or a task queue |
| Pauses, recovery after restart, people continue the work | state orchestration such as LangGraph |
| Real independent analysis subtasks that are combined | several roles, such as AgentScope |
| The application controls tools and sessions itself | Pi, DeepSeek Harness |
| Long-term personal assistant with memory across sessions | Hermes |
| Changing code, running tests or embedding a coding Agent | Codex, Claude Code, Claude Agent SDK |

## What it checks in particular

- Resuming from a checkpoint does not mean a write happens only once.
- "Allow this tool" is no business approval.
- Agreement among several Agents is not a separate review by several people.

## What you get

A decision plus concrete agreements on state, tool permissions, human confirmation, recovery and cancellation, written into the architecture document or Feature Plan. It continues with a minimal version when you ask for verification or implementation.

## What you decide

- Which actions people must approve.
- Whether new services may be connected, and the budget.

It does not replace a framework or model you have already chosen.

## How it connects to other skills

- Before: the Feature Map is confirmed; with retrieval needs use `select-rag-architecture` first.
- After: `feature-spec-planning` assigns tasks and `project-evals` accepts.

## Limits and trial results

- It provides no models or runtime. Frameworks change quickly; check the official documentation before adopting one.
- There is no script and no separate trial record yet.

## Folder contents

| File | Content |
|---|---|
| `references/selection.md` | how to choose by business situation |
| `references/providers.md` | official capabilities and version limits of the candidates |
| `references/contracts-and-validation.md` | agreements on state, tools and recovery, and their verification |
| `assets/decision.template.md` | decision template |
