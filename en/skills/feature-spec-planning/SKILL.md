---
name: feature-spec-planning
description: Use a PRD, Product Spec and architecture to discuss how to split Features by business function, processing stage or capability module so each can be verified and iterated on its own; after confirmation write the Feature Map and expand spec.md, plan.md and tasks.md within the authorized scope, with PRD -> PSC -> Feature -> AC -> Task -> evidence traceability. Use before development to discuss boundaries and dependencies, split Features, add a local spec, or make an implementation plan or task list. Not for writing the PRD or the product-wide spec, documenting existing code, or implementing functions.
---

# Feature Specs and Task Planning

Turn the confirmed PRD and product specification into Feature documents with clear responsibilities that can be verified and iterated independently. A result may serve business users or a specific downstream module. Choose the main splitting line from the current goal and the user's intent; neither business journeys nor technical modules are the fixed choice.
It depends only on Markdown templates and a Python standard-library validator, not on external spec frameworks, command plug-ins or technical layer packs.

## Scope of This Run

- Discussion only: read the material and present recommended boundaries, evidence and trade-offs; do not create or change the Map, Feature documents or acceptance files.
- Create or adjust the Map: write and confirm the Map as authorized; do not expand Features automatically when it is done.
- Expand a Feature: keep the confirmed Map and write the three documents and acceptance cases only for the Features selected this time.
- When the user explicitly asks for complete planning, the stages above may follow each other within the authorization. Planning never includes code.

## Preconditions

1. Fix the target project root and read the applicable `AGENTS.md`, `docs/PRD.md`, `docs/specs/product-spec.md`, architecture documents and existing specs.
   When AGENTS points to an existing-system index, or `docs/existing-system/index.md` exists, read the topics relevant to this Feature. Without an index continue from existing material and source code; do not start a new documentation process automatically.
2. Before formally confirming the Map or expanding a Feature, run the `product-prd` validator and make sure `docs/PRD.md` has `status: confirmed`.
3. At the same point run the `product-spec` validator and make sure the product specification has `status: confirmed`. In a discussion, candidates may be based on drafts, but mark assumptions and gaps that affect boundaries. Do not invent source IDs or present candidates as confirmed decisions.
4. Go back to `product-prd` when the PRD lacks scope or acceptance, and to `product-spec` when cross-Feature objects, states, invariants or shared behavior are unclear. Never silently invent an upstream contract inside a Feature document.
5. With an existing Feature Map or Feature folders, keep stable IDs, history and user content and merge incrementally; never renumber everything.
6. `plan.md` must rest on real code context and settled architecture decisions. When the technical boundary of a new project is still open, confirm the Map and Feature Specs first and complete Plan/Tasks after the Architecture is clear. Do not guess a technical route for the user in a Feature Plan.
   When front-end, back-end or business module locations are involved, check the real source paths and correct defaults such as `frontend/` and `backend/` in the documents that do not apply. Keep the document structure, and do not move or rebuild source folders because of it.

## Incremental Changes to Existing Features

The user can simply describe the change; they do not have to decide between updating and creating. Using the existing Map, related Specs, architecture and code, first explain current behavior, affected functions and confirmed rules, and what still has to be chosen. Reuse conclusions already reached in earlier maintenance or discussion. Ask only questions that would really change scope, behavior or approach and that existing evidence and authorization cannot resolve; do not redo the full interview for a routine adjustment. Explain the impact analysis in the conversation first and write decisions worth keeping into the matching existing document.

When an existing Feature can carry the responsibility and result, keep its ID and adjust only what is affected. When one change spans several Features, explain the connection and update each in its original place; do not copy requirements. Propose a Map change with reason and dependencies only when a new responsibility or a boundary change is really needed, and follow the confirmation rules below. A longer file, more tasks or another development round is not a reason for a new Feature.

When the approach is clear, plan directly within the authorization. When there is a real trade-off, compare the necessary candidates, then write confirmed behavior into the Spec, technical decisions into Architecture/Plan, and implementation and verification into Tasks. Prefer revising the existing approach; only an independent design problem gets a short separate note with a link.
Keep undecided and unimplemented states as they are; finishing the document does not make them ready or completed.

## Standard File Structure

```text
docs/
├── PRD.md
└── specs/
    ├── product-spec.md
    ├── feature-map.md
    ├── F001-<kebab-slug>/
    │   ├── spec.md
    │   ├── plan.md
    │   └── tasks.md
    └── F002-<kebab-slug>/
        ├── spec.md
        ├── plan.md
        └── tasks.md
```

`docs/PRD.md` is the source of product requirements, `product-spec.md` the source of cross-Feature behavior, and `feature-map.md` the source of Feature boundaries and dependencies. A Feature folder must not change upstream contracts or quietly reorganize the Map.

## 1. Split the Feature Map

When adding or adjusting a split, read the [splitting rules](references/feature-decomposition.md) first and form one recommended proposal from the actual material: main line, results, scope, requirement coverage and dependencies. Stage or module Features also state input, output, consumer, independent verification and what can be optimized alone. When expanding a Feature from a confirmed Map, no new split is needed.

When writing is authorized, create or update `docs/specs/feature-map.md` from `assets/feature-map.template.md`, with stable three-digit IDs from `F001` and folders named `F001-kebab-slug`. Keep the eight-column Map table; reasons, input/output, exact scope and dependency basis go into the text, not into an extra report. Add evidence to an existing Map as needed; do not rearrange history to fit a new template.

The Map stays `draft` until the split is confirmed. By default the Agent recommends and the user confirms as a whole. When the authorization has already approved the same split, or explicitly lets the Agent decide this Map, complete the judgment within the authorization and record the basis without asking again. Confirmed upstream documents do not mean the current split is approved. Set `status: confirmed` only when upstream conditions, coverage and boundary checks are met and nothing blocks the split.
When changing a confirmed Map, explain the changes in boundaries, coverage and dependencies and confirm by the same rule; do not change boundaries inside sub-folders.

## 2. Write the Three Documents per Feature

Create the files from their templates and keep the same Feature ID.

### `spec.md`: What and Boundaries

Use `assets/spec.template.md` and state: source REQ/NFR, source `PSC-NNN`, matching PRD `AC-NNN`, user or consumer, result, meaning of input and output, main flow, object states, success/empty/failure/recovery, scope boundaries and Given/When/Then in the form `AC-F001-001`.
No technology choices, and no plans disguised as requirements. The part of each requirement and PSC that the Map assigns to this Feature must be covered by Feature AC. When one PRD AC needs several Features, state the conditions or outputs each contributes; combined acceptance stays at product level and an intermediate stage does not have to complete the whole journey.

Describe the entry, preconditions, observable result, exit and necessary recovery path for users or consumers in the real scenario. Stage or module results can be verified through artifacts, queries or calls and need no user page of their own. Say when a state does not apply; do not invent business rules. Reference global contracts by PSC and describe only how this Feature applies them. Use an OQ table for open questions with impact, blocking, verification method and timing, status and closing evidence, with the same status values as the PRD. A Feature with an implementation blocker cannot be ready. Until the real interface, state values and data format of an existing or external system are verified, the related open question is blocking and cannot be treated as a "non-blocking assumption".

Once new or revised Feature AC are clear, use the sibling skill `project-evals` to design `evals/FNNN.json` and turn the conditions into concrete input, operation and expectation. Checks may be unbound at this time and no implementation or ready Plan is needed, but the suite must exist before the implementation: `--require-ready` checks that it exists and covers every AC. For output affected by an unanswered question, write one AC and case that states how it is marked separately. For gates in the Product Spec that only a combination of Features can prove, plan a product suite and when it runs. A finished Feature does not mean that product acceptance passed.

### `plan.md`: How and in Which Order

Use `assets/plan.template.md` and write, from the current code and architecture: affected files, reuse, state/data flow, order, dependencies, risks, rollback and the verification of each AC. State how input and output connect upstream and downstream, which part of this module can be adjusted alone and which consumers are directly affected. A Feature boundary does not require a separate service, process, repository or deployment unit. The Plan implements the Spec and cannot add product behavior.

The acceptance mapping links the eval ID, the check to be reused or added, and the evidence. One check may cover several cases; do not run equivalent checks twice. Bindings are completed by `project-evals` once the entry point exists. While planning only its structure check is run; an unbound command is not a runnable one. Keep the table structure of an existing Plan and add references; do not rearrange history to fit the template.

The "Acceptance Mapping" table keeps at least AC, implementation result, narrowest verification and expected evidence, plus the Eval reference once evals are used.
Mentioning an AC elsewhere in the text does not complete the mapping. Write expected evidence while planning; after the Task is done, cite the actual result and the version it applies to.

### `tasks.md`: Independently Verifiable Results

Use `assets/tasks.template.md`. Every Task must:

- use a three-digit ID from `T001` that is unique within this Feature;
- match one result that can be completed, verified and evidenced on its own;
- reference at least one REQ/NFR and one AC of this Feature;
- state dependencies, expected places to change, completion evidence and the single narrowest verification method;
- when the project uses evals, link the eval ID and actual check in the verification field and cite real results as completion evidence;
- be free to span front end, back end, data, models and tests for the same result;
- not use `[FE]`, `[BE]`, `[INT]`, Pack or other lane labels;
- not be split by a fixed time such as "2-5 minutes".

A Feature usually has 6-18 Tasks. 18 is a review line, not a hard limit: above it, first check whether the Feature contains several independent results; when it really cannot be split, give the reason under "Task Count Review". Fewer than 6 can be right, but make sure that several results were not squeezed into one Task.

## 3. Validate and Move to Implementation

Locate `<SKILL_DIR>` from the `SKILL.md` that was actually loaded and run (on Windows replace `python3` with `py -3` or `python`):

```bash
python3 "<SKILL_DIR>/scripts/validate_feature_specs.py" \
  "<project root>" --feature F001 --require-ready
```

Replace the example with the authorized Feature ID and repeat `--feature` for several Features; leave it out only when the whole batch is ready. Do not mark draft or deferred Features as ready just to start one of them.

Before implementation, review against the sources: does the AC express the same business meaning, does the Plan have real reuse and verification, does each Task deliver an independent result. A passing check only proves that structure, IDs, coverage, dependencies, open questions and task format are consistent, not that expectations are reasonable or evidence is real.
When writing exposes a new product decision, go back to the PRD, Product Spec or Map for confirmation.
Run the structure check of `project-evals` on eval suites created or updated this time; it does not replace the document check above or behavior acceptance.
A Feature may be implemented only after `spec.md` and `plan.md` are `ready` and `tasks.md` is `planned`.

## 4. Maintenance During Execution

- When a Feature starts, set its Map row and `tasks.md` to `in-progress`.
- Tick a Task only when its result and verification evidence really exist; never tick in advance or in bulk.
- For Features with evals, bind and run the necessary checks with `project-evals`. Failed, not run, blocked or outdated evidence cannot prove completion. For older Features without evals keep the valid existing acceptance; do not add suites in bulk by default.
- When all Tasks are done, set `tasks.md` and the Map row to `completed` and run:

```bash
python3 "<SKILL_DIR>/scripts/validate_feature_specs.py" \
  "<project root>" --feature F001 --require-complete
```

- Product scope or PRD acceptance changes: update the PRD and confirm it within the authorization first, then synchronize the Product Spec, Map and documents that are really affected. Do not rewrite unchanged agreements for the sake of uniformity.
- Cross-Feature contract changes: update and confirm the Product Spec first, then the directly affected Features; adjust the Map only when boundaries, coverage or dependencies change.
- Local behavior changes that the upstream contract still covers: update the Feature Spec, Plan/Tasks and affected acceptance. When you find an upstream conflict, resolve it first instead of silently changing the rule locally.
- Only an architecture decision or implementation method changes: update the affected Architecture, Plan/Tasks and verification, not the Feature Spec, Product Spec or PRD that are still valid. A defect fix that keeps the expected behavior keeps the acceptance requirements.
- Later work gets new Task IDs; completed tasks and their evidence stay. Update the status from the real progress of this round and do not apply last round's completed status to new tasks. The review for too many tasks still applies; do not delete old tasks to get around the check.
- Implement only the Feature that the user authorized or the current plan clearly selected; do not extend to the next one.

## Completion Criteria

- Discussion only: main line, recommended boundaries, sources, reasons and dependencies were presented; input/output, consumer and independent verification of stages/modules are clear; key trade-offs can be reviewed by the user; no further files were written.
- Map only: written as authorized, requirements and PSC fully covered, ownership of results and iteration boundaries clear, no dependency cycles; kept as draft while pending. When formally confirmed, PRD, Product Spec and Map are all confirmed and the basis for the split is recorded.
- Feature expanded: each authorized Feature has one folder with all three documents; others may stay in the Map. No PRD requirement/AC or PSC assigned to it is missing; all Feature AC appear in the Plan and are covered by Tasks; Task dependencies are valid and acyclic and required fields are complete; no FE/BE/INT labels, fixed time rules or unexplained task overruns.
  From a Task one can get back to the Feature AC, PSC, Feature and PRD requirement, and find the expected or actual verification evidence.
