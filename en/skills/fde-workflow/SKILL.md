---
name: fde-workflow
description: When the user asks what to do next, which stage the project is in or which skill to use, or wants to start, take over, change or deliver an FDE project, call this skill first, before looking for material or acting. It picks the starting skill from the project's current state and states the minimum output, the stop condition and what is needed to move on.
---

# FDE Workflow Entry

This workflow turns one customer request into a project that can be delivered, verified and taken over. At any time the whole chain can answer four questions:

1. **What does the customer actually do?** Roles, process, difficulties and evidence (Step 1)
2. **How do we promise the system will work?** Product scope, shared rules and acceptance (Step 2)
3. **Which function fulfills that promise?** Feature boundaries, specs and tasks (Steps 2-3)
4. **What evidence shows that it does?** Cases, real checks and delivery records (Steps 3-4)

This skill only decides where to start and how steps connect: read the current situation -> judge request type and authorization -> choose a typical path -> hand over to the matching skill, which does the actual work. The skills are tools to choose from, not a list every project must complete. Do only the minimum the situation needs.

Read the [common conventions](references/conventions.md) before starting (platform differences, folder layout, ID chain, statuses, principles). For purpose, input, output and connections of each skill read the [skill guide](references/skill-catalog.md).

## 1. Look at the Current State First

Read only, without asking the user to fill in a questionnaire:

- Where are the workspace root and the product project; are there `AGENTS.md`, `Raw/`, `docs/`, source code and `evals/`.
- Which stage outputs exist and in which status: requirement index, board, prototype, `PRD.md`, `product-spec.md`, `feature-map.md`, Feature documents, `docs/verification/`, `docs/delivery/`.
- Product form: is there a user interface, or is it a command line, batch job, data pipeline, service interface or research workflow.
- Are there old sessions to continue (when the user mentions another window, yesterday or an earlier discussion).

List the top-level folders with `ls`/`dir` first and exclude installed skills such as `.claude/` and `.agents/`. Do not run `Glob *` or `**/*` on the workspace root: skill files flood and truncate the result, and empty folders stay invisible. Use `ls`/`dir` to check whether a folder exists as well. Do not conclude "no material" or "no source code" from truncated results. Distinguish "read" from "only saw the file name": draw conclusions about status only for files you really read and mark the others as "not read".

Summarize in two or three sentences: the current situation, what exists, what is to be done. Ask only about gaps that would change the route.

## 2. Judge Request Type and Authorization

| What the user says | How to handle it |
|---|---|
| Only asks how to proceed, which stage or which skill | Give judgment and advice, then stop; write no files and change no code |
| Wants to continue earlier work ("continue", "another window", "yesterday's session") | Read the old session with `read-session-context` first, then return to the skill of the original task. When it cannot be read, say so and ask the user for more; do not pick a task yourself |
| Clearly asks for something ("sort out this material", "fix this problem and verify it") | That authorizes this scope: go to the matching skill and execute without asking again |
| Authorized, but a decision that changes business results, scope or cost is missing | Ask about that one item with a recommendation; continue with everything that does not depend on it |
| The request includes an irreversible external operation (production release, sending messages or files to outsiders, deleting data, paid calls, writing to external systems) | Even when requested in the same sentence, confirm once more right before execution: list what will be executed, known business impact and concrete rollback or recovery steps (for sending, that it cannot be recalled), and wait for explicit consent. Finish the reversible part first (read business agreements, dry run to list affected objects, backup, tests, staging verification) and do not stop all work because of this step; see step 5 of `maintain-project` |
| The next step exceeds this authorization | Finish this round, explain the suggested next step and do not execute it automatically |

Goals, constraints and authorization the user has stated are used as they are; do not ask again or require a special phrase. "Use sensible defaults" authorizes only defaults inside the original task, not new functions, changes to what customers see, overwriting delivered files, or changes to the customer's existing tools, scripts or configuration. When the user has said "don't start yet", only list possible preparations. The only exception is the irreversible external operations above: they are always confirmed separately before execution, and the confirmation is valid for that one execution.

## 3. Typical Paths: Start, Minimum Output and Stop Condition

Decide which path applies. Produce only what that path needs, stop at the stop condition and report.

| Path | Start | Minimum output | Stop condition | Not needed |
|---|---|---|---|---|
| A. Discussion only, development not authorized | this skill; if necessary read material in the "discussion only" mode of a related skill | judgment, advice and open decisions in the conversation | advice given, waiting for the user's decision | files, code changes, boards or prototypes |
| B. The requirement is vague, understand the problem first | `normalize-project-requirements` when customer material is settled; `understand-business` when questions are needed | 01 index and an understanding with sources; customer statements, FDE inferences and points to confirm kept apart; questions worth asking the customer next | role, work, difficulty and expectation can be explained, unknowns are marked, handed to the FDE for review | automatically making a board, prototype, PRD or technical solution |
| C. New project, from zero to the first Feature | `build-fde-project` | project skeleton; confirmed PRD, Product Spec and Feature Map; documents and cases of that Feature; implementation and verification record | the authorized Feature has `pass` evidence and passes `--require-complete` | starting the next Feature automatically; boards and prototypes are made only to align usage with the customer |
| D. Local change or new behavior in an existing system | unfamiliar system: `understand-existing-system` first (only the entries, interfaces and shared callers involved); then `maintain-project` | impact analysis (in the conversation); code change; affected entries in existing documents; verification of new behavior and targeted regression of shared old paths | results for new and old paths are in the project's verification record; when a release is needed, stop at the separate confirmation before it | redoing all requirements, boards, prototypes or the whole document chain; go back to PRD / Product Spec only when the change touches product scope or shared rules |
| E. Defect fix or customer feedback "the result is wrong" | `maintain-project` | symptom and basis for reproducing it; fix; original acceptance run again; verification record | the original acceptance passes again and related old paths are unaffected | changing the PRD or Spec while expected behavior stays the same |
| F. Delivery or handover | `project-evals` (combined acceptance) -> `deliver-project` | `docs/delivery/` and `delivery-manifest.json` | material complete, version check passed, unfinished items disclosed | presenting complete material as business acceptance or customer sign-off |

**Once path D/E applies (changes to an existing system, defect fixes, requests including release or launch), read the sibling `maintain-project/SKILL.md` before acting**; do not change code with only this skill loaded.

**Order in path C**: PRD -> Product Spec -> Feature Map -> architecture decisions (with the selection skills for retrieval or Agent orchestration) -> Plan/Tasks and cases of this Feature -> implementation and verification. Technical exploration is possible during the PRD stage to judge feasibility and cost, but its conclusions become architecture decisions only after the Feature Map is settled. Plan/Tasks must rest on the settled architecture.

**Products without an interface** (command-line tools, batch jobs, data pipelines, service interfaces, research workflows): skip boards, clickable prototypes and interface review unless there really is a user interface. Accept with real commands, artifacts or call results and use the real interface of the existing command line or job system.

## 4. Choose a Skill by Situation (Complete Table)

| Current situation | Use first | Then | What this round should leave |
|---|---|---|---|
| New project with an empty folder and some customer material | `build-fde-project` (workspace and project skeleton) | `prepare-requirement-materials` -> `normalize-project-requirements` | `Raw/`, project skeleton, requirement index |
| Customer material is complete and needs to become a basis that can be looked up | `normalize-project-requirements` | `review-project-requirements` to check relations yourself | `docs/01_normalize-project-requirements/index.md` |
| Unfamiliar business or vague requirement, unclear who does what | `understand-business` | `review-project-requirements` or `playground` to check yourself | `docs/01_business-understanding/index.md` |
| Taking over an unfamiliar existing system | `understand-existing-system` | `maintain-project` or `product-prd`, depending on the goal | `docs/existing-system/index.md` |
| The FDE wants to check whether pain points, functions and effects match | `review-project-requirements` (three-column board by default); `playground` for other interactive exploration | `build-frontend-prototype` when the customer should try it | `docs/02_requirement-playground/` |
| The customer should walk through the workflow and discuss the product form | `build-frontend-prototype` | iterate the same prototype on feedback; `product-prd` after confirmation | `docs/03_prototype-design/`, `docs/04_frontend-prototype/` |
| Requirements are aligned and a formal basis for development is needed | `product-prd` -> `product-spec` | `feature-spec-planning` (Map) | `docs/PRD.md`, `docs/specs/product-spec.md` |
| The overall technical solution must be decided | discuss real constraints; `select-rag-architecture` for retrieval, `select-agent-architecture` for Agent orchestration | `feature-spec-planning` (Plan) | `docs/architecture/architecture.md` |
| Split Features or expand one | `feature-spec-planning` | `project-evals` (design cases) | `feature-map.md`, `FNNN-*/spec.md`, `plan.md`, `tasks.md` |
| A Feature involves messy data, file parsing or extraction | `classify-project-data` -> `prepare-business-data` (calls `docling`, `mineru`, `paddleocr-doc-parsing`, `langextract-usage` as needed) | write conclusions back into the Plan of that Feature | `docs/data-classification/`, `docs/data-preparation/` |
| A Feature needs a business ontology or semantic layer | `build-ontology` -> `explore-ontology`; `evolve-ontology` once real task records exist | write conclusions back into Plan and architecture | ontology version and evidence |
| The previous function is done, continue with the next | `feature-spec-planning` (three documents) -> `project-evals` (cases) | implement with `maintain-project` once the pre-implementation check passes | documents, cases, code and verification record |
| Implement a ready Feature by its tasks | the coding Agent follows `tasks.md`; changes to an existing project use `maintain-project` | `project-evals` (bind and run checks) | code, updated task status, verification record |
| Find out whether it is right / run a regression | `project-evals` | `maintain-project` on failure | `evals/*.json`, `docs/verification/` |
| The functions of this round are done, prepare delivery or handover | `project-evals` (combined acceptance) -> `deliver-project` | wait for use and feedback | `docs/delivery/` and `delivery-manifest.json` |
| The customer says "this is wrong" or asks for something new | `maintain-project` (impact analysis first) | back to Feature Spec, Product Spec or PRD depending on the impact | scope, document changes and verification of this round |
| A new window continues old work, or a decision must be checked | `read-session-context` | return to the skill of the original task | takeover context with source IDs |

Several skills can be combined in one round, but only the scope the user authorized moves forward.

## 5. Conditions for Moving On

| From -> to | Condition |
|---|---|
| Step 1 -> Step 2 | The customer and you agree on what this phase does, how it is used, the expected effect and the direction of acceptance; confirmed and unconfirmed points are stored separately. A prototype demo is not a delivered function. |
| PRD -> Product Spec | The PRD is `confirmed`, the validator passes and no blocking question is open. While it is `draft` or blocked, `product-prd` closes the questions and confirms it. |
| Product Spec -> Feature Map | The Product Spec is `confirmed`; objects, states and rules across functions are uniform. |
| Map -> Feature Plan/Tasks | The Map is confirmed and architecture decisions are sufficient for this Feature. |
| Feature documents -> implementation | The Feature passes `--require-ready` and its acceptance cases exist. |
| Implementation -> Feature complete | Necessary cases have valid `pass` evidence; Task and Map status follow the evidence and `--require-complete` passes. |
| Feature complete -> delivery | Product-level acceptance across Features was run separately; failed, not-run and blocked items are listed honestly. |

These conditions apply to projects with the complete document chain (paths C and F). Paths D and E use the project's existing requirement and acceptance basis; do not add documents to satisfy a condition. When a condition is not met, state what is missing and which skill provides it; do not skip it.

## 6. Feedback

Judge the affected level of new information first, then go back to that place: only the implementation -> Plan/Tasks; the behavior of one Feature -> Feature Spec; meaning of shared objects or states -> Product Spec; scope, priority or acceptance -> PRD. Change and confirm upstream first, then synchronize affected downstream documents; unaffected agreements stay.

## 7. Turn Experience into Your Own Assets

After a project, pick what repeatedly worked: describe scenario, steps, input, output and limits, put it into the matching skill or a new one, and reuse it after a human check and a trial on a real task. General methods stay in skills, customer facts and specific rules in project material, and sample cases in an example library, not in the skill text.

## Closing

Close by the request type of section 2:

- **Discussion only**: give advice in four parts and stop: (1) current stage, based on which files you read; (2) what is missing; (3) the next skill and its entry conditions; (4) what the user must decide or confirm, and who confirms it. In a separate sentence state "minimum output and stop condition of this round": discussion only, nothing written, stop once advice is given. This differs from (3), which states what must be met before entering a skill later.
  - Order in (3): when the PRD is `draft` or blocked, the next skill is `product-prd` (close questions and confirm), only then `product-spec` and `feature-spec-planning`. Do not assign the confirmation step to another skill such as `normalize-project-requirements`.
- **Execution authorized**: go to the matching skill, work toward the minimum output of the path, and at the stop condition report what was done, what was verified and what remains, plus the suggested next step (not executed automatically). When the request includes an irreversible external operation, stop before executing it and confirm separately as in section 2.
