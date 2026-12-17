---
document: product-spec
status: draft
prd: docs/PRD.md
updated: "{{DATE}}"
---

# {{PRODUCT_NAME}} Product Specification

## 1. Document Role and Sources

- Source of product requirements: `docs/PRD.md`
- Role of this document: define the product objects, states, invariants and shared behavior that every Feature follows.
- Not its job: repeating the PRD background, detailing a single Feature, choosing technology or splitting development tasks.

## 2. Global Contract Index

Each PSC needs a clear summary and scope, and its detail section points to the actual behavior text below. Explain why a dimension does not apply; do not invent global contracts to satisfy the template. Source requirements keep their confirmation status and conditions from the PRD.

| ID | Type | Source requirements | PRD acceptance | Contract summary | Detail section | Applies to |
|---|---|---|---|---|---|---|
| PSC-001 | object/state/invariant/interaction/security/compatibility/language | REQ-001, NFR-001 | AC-001 | [TO FILL] | Sections 3-8 | whole product |

## 3. Product Objects and Responsibilities

| Object | Meaning for users | Identity and relations | Responsible for | Not responsible for | Related PSC |
|---|---|---|---|---|---|
| [TO FILL] | | | | | PSC-001 |

## 4. Global States and Lifecycle

### State Model

```text
[TO FILL: cross-Feature states and allowed transitions]
```

- [PSC-001] [TO FILL: rules for entering, leaving, final states, unknown states or recovery]

## 5. Cross-Feature Invariants and Shared Behavior

- [PSC-001] [TO FILL: business invariants, ordering, consistency or idempotency that no Feature may break]

## 6. Shared Interactions, Events and Evidence

| Trigger/event | Shared meaning | Feedback users see | Observable evidence | Failure and recovery | Related PSC |
|---|---|---|---|---|---|
| [TO FILL] | | | | | PSC-001 |

## 7. Security, Permissions, Failure and Recovery

- [PSC-001] [TO FILL: contract for permissions, credentials, privacy, failure isolation, retry or recovery]

## 8. Compatibility, Capabilities and Product Language

- [PSC-001] [TO FILL: capability detection, compatibility, degradation, naming or promises users can see]

## 9. Overall Acceptance and Feature Extraction Constraints

### Product-Level Gates

| Gate | Related PSC | Observable pass condition | Verification / expected evidence |
|---|---|---|---|
| [TO FILL] | PSC-001 | | |

Name the Features or journeys that must be combined. Write the verification method while planning; after implementation the product eval suite records the actual evidence.

### Feature Extraction Constraints

- Split Features by results users can observe, and reference both the source REQ/NFR and the PSC in the Feature Map.
- A single Feature must not copy shared states or invariants and then change them on its own.

## 10. Open Questions, Decisions and Changes

### Open Questions

Status is one of "pending / in progress / resolved / closed" (open is accepted too). Closing requires a conclusion and its evidence.
When there are no open questions, write "none" and delete the sample table.

| ID | Question/assumption and impact | Blocking | Owner / how and when to verify | Status | Conclusion and evidence |
|---|---|:---:|---|---|---|
| OQ-001 | [TO FILL] | yes/no | | pending | |

### Decisions

| ID | Decision | Affected PSC/requirements | Conclusion and reason | Confirmation |
|---|---|---|---|---|
| PSD-001 | [TO FILL] | PSC-001 / REQ-001 | | |

### Changes

| Date | Change | Affected PSC/Feature | Confirmation |
|---|---|---|---|
| {{DATE}} | First draft | PSC-001 | Current PRD |
