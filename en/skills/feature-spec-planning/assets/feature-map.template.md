---
document: feature-map
status: draft
prd: docs/PRD.md
product_spec: docs/specs/product-spec.md
updated: "{{DATE}}"
---

# {{PRODUCT_NAME}} Feature Map

## Splitting Principles

- Choose business tasks, processing stages or capability modules according to the current goal, and split by responsibility, verifiable result and iteration boundary.
- A stage or module states its input, output and consumer. A Feature does not have to match a separate page, service or deployment unit.
- Once confirmed, this table is the only source of Feature boundaries, REQ/PSC ownership and dependencies.
- Before changing a boundary, or adding, removing or reordering Features, explain the impact and update this table, confirm within the current authorization and record the basis.

## Feature Map

| Feature ID | Directory | Feature | Verifiable Result and Output | Source Contracts | Dependencies | Priority | Status |
|---|---|---|---|---|---|:---:|---|
| F001 | F001-example-feature | [TO FILL] | [TO FILL] | REQ-001, NFR-001, PSC-001 | none | P0 | planned |

## Splitting Basis and Delivery Order

- Main line and reason: [TO FILL: business tasks, processing stages, capability modules, or a combination with clear responsibilities].
- F001: includes [TO FILL]; explicitly excludes [TO FILL; "none" if nothing]; boundary basis [TO FILL: cite the requirement, acceptance or shared contract].
- F001: input and preconditions [TO FILL]; output and consumer [TO FILL]; independent verification [TO FILL]; what can be optimized alone and what needs coordination [TO FILL].
- Delivery order and dependency basis: [TO FILL: the states, data, capabilities or outputs needed; separate hard prerequisites from suggested order].
- First verifiable result and later combined acceptance: [TO FILL: separate "this stage is done" from "the whole business result is done"].
- Key trade-offs that affect boundaries or order: [TO FILL: conclusion and confirmation; "none" if there are none].

## Out of Scope and Deferred

- [TO FILL: separate confirmed out of scope, approved deferral and suggested deferral; "none" if there are none]

## Change Log

| Date | Change | Impact | Confirmation |
|---|---|---|---|
| {{DATE}} | First draft | F001 | [TO FILL: confirmation of the split, or authorization to decide yourself; "pending" if not confirmed] |
