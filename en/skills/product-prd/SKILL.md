---
name: product-prd
description: Turn product ideas, requirement discussions, research conclusions or a confirmed scope into the project-level docs/PRD.md with stable requirement IDs, scope, user journeys, quality requirements and Given/When/Then acceptance. Use for a new project's PRD, completing a forward-looking PRD or updating product decisions. Not for documenting existing source code, writing the product-wide spec (use product-spec), splitting Features/Plan/Tasks or choosing technology.
---

# Product-Level PRD

Write settled product decisions as a product contract that people and coding Agents (Codex, Claude Code and others) can both use. It relies only on the conversation, project evidence, a Markdown template and the light validator of this skill, not on Spec Kit, Superpowers or other prompt frameworks.

## Input and Boundaries

1. Fix the single target project root and read the applicable `AGENTS.md`, the existing `docs/PRD.md` and the material the user provided.
   When AGENTS points to an existing-system index, or `docs/existing-system/index.md` exists, read the topics relevant to this requirement and keep their source status. Without an index continue with the existing material; do not create current-state documents just to write a PRD. The current implementation is background only and does not automatically become a confirmed requirement.
2. Reuse product decisions already made in the conversation first. Ask only about gaps that really change users, scope, core behavior, quality floors or acceptance.
3. When facts are insufficient, keep `draft` and put unknowns under "Open Questions". Never invent goals, metrics or business rules for the user. Until the real interface, state values and data format of an existing or external system are verified, the related open question is blocking and cannot be treated as a "non-blocking assumption".
4. The PRD contains only Why and What. Technology stack, frameworks, databases, folders, classes, protocols and deployment topology go into Architecture/Plan.
   A technical constraint imposed from outside belongs under "Dependencies, Constraints and Risks" only when it changes product or compliance boundaries.
5. One project keeps exactly one product-level `docs/PRD.md`. Do not create more PRDs inside the Product Spec or Feature folders.
6. Background and requirements cite the path/link and entry of existing material or a user instruction that can be located, and keep the confirmation status and conditions of the original.
   When sources conflict, record the difference and the basis for confirmation. Neither an inference nor a newer record is automatically an approved decision.

## Writing Procedure

### 1. Create or Merge the Draft

Create `docs/PRD.md` from `assets/PRD.template.md`. When the file exists, keep valid content and stable IDs and add only what is missing; do not overwrite the whole file. Start with status `draft`.

Keep the section entries of the template and adapt the depth to the current scope. Explain why business states, risks or other optional content do not apply and remove the sample row; never invent content to fill a table. Link an existing prototype or design with its confirmation status; do not require a new one.

The PRD answers at least:

- why it is done, for whom, and in which scenario it is used;
- product goals, success signals, how they are judged and counter-metrics; for quantities also baseline, target, data source and observation period;
- P0/P1 core journeys and their observable completion;
- In-Scope, Out-of-Scope and priority;
- trigger, input, business behavior, output, boundaries and recovery of each requirement;
- verifiable floors for performance, security, privacy, compliance and availability that matter for the product;
- risks, dependencies, open questions and confirmed decisions.

When a baseline is unknown, state how and when it will be measured. Simple tools may use a concrete qualitative judgment. Passing functional acceptance does not mean the business goal was reached: AC describe product behavior, while business results are judged after real use in the way the goal defines.

The PRD keeps only key rules and state constraints that affect business decisions. The Product Spec details shared objects and the complete cross-Feature state machine; Feature Specs detail local flows. Later specs reference the original requirement instead of copying contracts that could be changed independently.

### 2. Establish Stable Traceability

- Functional requirements use stable three-digit IDs from `REQ-001`.
- Quality requirements use stable three-digit IDs from `NFR-001`.
- Acceptance uses stable three-digit IDs from `AC-001`.
- Every AC names its source REQ/NFR and has its own Given, When and Then.
- Every requirement states source and confirmation, relates to an existing GOAL/Journey and explains its priority. A global NFR may relate to a goal or a clear external constraint; do not invent a journey. Reuse source links directly; the relation to a goal must explain the actual contribution.
- GOAL/Journey IDs stay stable. When updating an old PRD, add relations in the existing table or a nearby note; do not renumber to fit a new template.
- Keep a change record when requirements are removed or replaced; never reuse an old ID for a different meaning.

### 3. Review and Confirm the Product Contract

Read the [content quality review](references/quality-review.md) before confirmation and check evidence, relation to goals, trade-offs, verifiability and depth. Report only substantial gaps with location and evidence. When a review already exists, check only this round's changes and what they directly affect.

Present the decisions that change the product result to the user together: target users, core journeys, scope, priority, quality floors, alternative paths and questions that still block implementation. When the user's current instruction already covers these decisions, it can serve as the confirmation; do not ask for a special phrase.

**A PRD written from zero is shown to the user at least once before it is confirmed.** "Build the project from scratch" or "continue until acceptance passes" authorizes the work, not the content you wrote. Send one message with: target users, what is and is not done, key business rules, acceptance points, defaults you chose and unanswered questions. Change the status to `confirmed` only after the user replies. Once the user has agreed to these points, the product spec and feature list are not confirmed document by document unless a new product decision or trade-off appears.

**State the basis of confirmation truthfully.** Quote the user or cite the material entry. When the user says "you decide", write "chosen by the Agent, pending confirmation by <whom>", not "confirmed by the user" or "agreed by both sides".

**One unanswered question does not hold up the rest.** When the affected part can be marked separately (for example, the output lists the related items as "rule to be confirmed"), record the question as non-blocking and confirm and implement the other rules as usual. Affected results must not be mixed with certain ones. Mark it as blocking only when it cannot be isolated.

Change the frontmatter only when the product contract is confirmed, no blocking open question remains and the document has no template slots:

```yaml
status: confirmed
```

Ordinary assumptions to verify may stay: mark them as assumptions in the text with a reference to the open question, and record impact, blocking, verification method and timing.
Open questions use "pending / in progress / resolved / closed" (open is recognized too); closed items state the conclusion and evidence.
Never bypass a blocking question by changing only the status, and do not treat review comments as user confirmation.

### 4. Validate

Locate `<SKILL_DIR>` from the `SKILL.md` that was actually loaded and run (on Windows replace `python3` with `py -3` or `python`):

```bash
python3 "<SKILL_DIR>/scripts/validate_prd.py" "<project root>" --require-confirmed
```

The validator checks status, sections, unique REQ/NFR/AC, AC sources, non-empty Given/When/Then and requirement coverage. For confirmed documents it also checks required content in requirement tables, status and closing evidence of open questions, blockers and leftover template text. Drafts may keep unfilled tables.
Whether sources are sufficient, relations sensible and rules free of contradictions is judged in the content review; a passing script replaces neither the review nor the user's confirmation.

## Change Rules

- When a Product or Feature Spec discovers new product behavior, scope or acceptance, update and confirm the PRD first, then adjust the Product Spec and Feature Map.
- When implementation details change but product behavior does not, leave the PRD alone.
- When an existing project only needs documents that follow the code, do not use this skill; follow the project's own documentation conventions.
- After the PRD is confirmed, freeze the cross-Feature contract with `product-spec` first; use `feature-spec-planning` once that is confirmed.

## Completion Criteria

- `docs/PRD.md` is the only source of product-level requirements;
- why, users, journeys, scope, requirements, NFR, acceptance, risks and open questions are complete;
- every REQ/NFR is covered by at least one AC;
- evidence, relation to goals and priority reason of important requirements can be traced; success signals can actually be judged;
- the document contains no implementation plan, template slots or invented facts;
- implementation blockers found in the review are resolved and other assumptions have a clear verification plan;
- before moving on to the Product Spec and Feature split, the status is `confirmed` and the check passes.
