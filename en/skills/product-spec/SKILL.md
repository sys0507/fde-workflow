---
name: product-spec
description: Turn the confirmed project-level docs/PRD.md into the single docs/specs/product-spec.md that defines cross-Feature product objects, the global state machine, invariants, shared interactions and events, safe recovery, compatibility and overall acceptance, with REQ/NFR/AC -> PSC traceability. Use to write or update the product-wide spec, freeze behavior shared by several functions, or settle shared meaning before splitting Features. Not for writing the PRD, detailing one Feature, choosing architecture, splitting Plan/Tasks or documenting existing source code.
---

# Product Specification

Turn the confirmed PRD into the product behavior contract that every Feature must follow. It relies only on a Markdown template and a Python standard-library validator, not on Spec Kit, Superpowers or external spec frameworks.

## Input and Responsibilities

1. Fix the project root and read the applicable `AGENTS.md`, `docs/PRD.md`, the existing product spec, shared specs and architecture documents.
   When AGENTS points to an existing-system index, or `docs/existing-system/index.md` exists, read the topics relevant to the shared behavior. A missing index does not block this work and is not created automatically. The current state helps to understand existing behavior; the target contract still comes from the confirmed PRD, and source folder details stay in Architecture/Plan.
2. Run the validator of the sibling skill `product-prd` and make sure the PRD has `status: confirmed`; stop when it does not.
3. One project keeps exactly one `docs/specs/product-spec.md`. When it exists, keep stable PSC IDs, valid contracts and the confirmation history and merge incrementally; do not overwrite the whole file.
4. Keep the documents apart as follows:

| Document | Its one job |
|---|---|
| `docs/PRD.md` | why, for whom, scope, REQ/NFR and product acceptance |
| `docs/specs/product-spec.md` | uniform product behavior and invariants across Features |
| `docs/specs/feature-map.md` | Feature boundaries, REQ/PSC ownership, dependencies and status |
| `docs/specs/FNNN-*/spec.md` | flow, states, boundaries and local acceptance of one Feature |
| `docs/architecture/` | frameworks, dependencies, data, services, protocol implementation and deployment choices |

The Product Spec does not repeat the PRD background, collect all Feature details or choose frameworks, databases, classes, files or deployment topology.

## Write the Product Spec

Create or update `docs/specs/product-spec.md` from `assets/product-spec.template.md`, starting with status `draft`.

### 1. Build the Global Model

Based on the PRD, define:

- product objects shared by all Features, with identity, relations and responsibilities;
- state machines and lifecycles across pages or capabilities, with allowed transitions and definite final states;
- business invariants, ordering, idempotency and consistency that no single Feature may rewrite;
- contracts for shared interactions, events, capability detection, observable evidence and failure recovery;
- product-level boundaries for security, permissions, credentials, privacy, compatibility, degradation and product language;
- overall acceptance gates that only a combination of Features can prove.

A large cross-cutting topic may move to `docs/specs/shared/<topic>-spec.md`, but the Product Spec keeps its authoritative summary, PSC ID and link. A shared file must not become a second, conflicting product spec.

Fill these sections from the actual product and explain when one does not apply; do not invent objects, events or recovery mechanisms for the template. Keep the sources, assumptions and conditions of the PRD and reference existing requirements instead of copying background.

### 2. Establish Stable PSC Traceability

- Global contracts use stable three-digit IDs from `PSC-001`.
- Each PSC is defined exactly once in the "Global Contract Index" and references at least one REQ/NFR and one PRD `AC-NNN`.
- Each REQ/NFR and PRD AC is covered by at least one PSC.
- Reference the PSC ID again in the detail sections for objects, states, invariants, security and so on; an index without contract text is not enough.
- Keep a change record when contracts are removed or replaced; never reuse an old ID for another meaning.

A PSC describes how the product must behave, not how the code implements it. When you find new product scope, behavior or acceptance, go back to `product-prd`, update and confirm the PRD first; never add requirements silently here.

### 3. Confirm the Contract

Before confirming, check: does each PSC really apply across Features; does each state transition have a clear trigger, precondition, result and failure exit; do different sections define the same object or action in conflicting ways; can product-level gates observe a real result. Point out gaps by entry; do not judge the document as too heavy by the number of PSC. Every PSC in the index needs text in the matching behavior section.

Present together the object meanings, state machines, invariants, shared interactions, safe recovery, compatibility and overall gates that affect several Features. Meaning that the current instruction already approved needs no special phrase. Set the frontmatter to `status: confirmed` only when the contract is confirmed, no blocking question remains and no template slots are left.

Open questions use the PRD's "pending / in progress / resolved / closed" (open is accepted too). Closed items state conclusion and evidence; non-blocking assumptions keep verification method and timing. Without a new product decision, follow the existing authorization and do not ask again.

### 4. Validate

Locate `<SKILL_DIR>` from the `SKILL.md` that was actually loaded and run (on Windows replace `python3` with `py -3` or `python`):

```bash
python3 "<SKILL_DIR>/scripts/validate_product_spec.py" \
  "<project root>" --require-confirmed
```

The validator checks the PRD precondition, sections, unique PSC, coverage of REQ/NFR/PRD AC, references in behavior sections, required index content, open questions and leftover template text. A structural pass is not user confirmation, and it does not judge whether the product solution is good.

## Changes and Downstream Rules

- Product goals, scope, requirements or acceptance change: update and confirm the PRD first, then the Product Spec, Feature Map and affected Features.
- Only a cross-Feature behavior contract changes: update and confirm the Product Spec, then the Map and affected Feature Specs.
- Only the behavior of one Feature changes: update that Feature Spec; when it touches a shared invariant, move it up to the Product Spec.
- Only the implementation changes: update Architecture/Plan/Tasks, not the PRD or Product Spec.
- Once the Product Spec is confirmed and the check passes, use `feature-spec-planning` for the Feature Map and the Feature documents.

## Completion Criteria

- `docs/specs/product-spec.md` is the only project-level behavior contract;
- all REQ/NFR/AC of the PRD are traced to PSC;
- global objects, states, invariants, shared interactions, safe recovery, compatibility and overall acceptance are complete;
- the Product Spec repeats no Feature details and contains no technology choices or development tasks;
- the status is `confirmed` and the validator passes.
