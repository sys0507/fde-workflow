---
document: product-prd
status: draft
updated: "{{DATE}}"
---

# {{PRODUCT_NAME}} Product Requirements Document

> {{SUMMARY}}

## 1. Document Information

| Item | Content |
|---|---|
| Product name | `{{PRODUCT_NAME}}` |
| Current version | v0.1 |
| Last updated | {{DATE}} |

## 2. Background, Problem and Goals

- Current problem: [TO FILL]
- Why solve it now: [TO FILL]
- Product goals: [TO FILL]
- Non-goals: [TO FILL]
- Evidence and conditions: [TO FILL: source file or link and entry, or a user instruction that can be located; separate confirmed facts from assumptions]

## 3. Target Users and Scenarios

| User/role | Scenario | Current difficulty | Expected result | Explicitly not served |
|---|---|---|---|---|
| [TO FILL] | | | | |

## 4. Product Goals and Success Signals

For quantitative goals state the baseline, definition and period; when the baseline is unknown, state how it will be measured. For qualitative goals give a concrete way to judge them. Do not invent numbers.
Judge functional acceptance and business results after use separately.

| ID | Success signal | Target / how to judge | Counter-metric | Current baseline | Definition and data source | Observation period |
|---|---|---|---|---|---|---|
| GOAL-001 | [TO FILL] | | | | | |

## 5. Core User Journeys

| Journey ID | Priority | Entry | Input/trigger | Key steps | Observable result | Failure and recovery | User/role | Related goals |
|---|:---:|---|---|---|---|---|---|---|
| J-001 | P0 | [TO FILL] | | | | | | GOAL-001 |

When a prototype or design exists, link the exact version here with its confirmation status. When there is none, it does not have to be made.

## 6. Product Scope

### In-Scope

- [TO FILL]

### Out-of-Scope

- [TO FILL, with the reason or an alternative path]

## 7. Functional Requirements

The source cites existing material and its entry, or a user instruction, with the confirmation status. Mark assumptions as "assumption, see OQ-NNN". The priority reason explains why this capability is needed in this round. In a confirmed PRD no listed column may be empty; explain why when something does not apply.

| ID | Priority | User need | Trigger/input | Business behavior and state change | Observable output | Boundaries and recovery | Source and confirmation | Related goal/journey | Priority reason |
|---|:---:|---|---|---|---|---|---|---|---|
| REQ-001 | P0 | [TO FILL] | | | | | | GOAL-001 / J-001 | |

## 8. Business Rules and States

Record only key constraints that affect product decisions and reference the REQ/NFR. The complete global state machine belongs in the Product Spec, local flows in the Feature Spec. When there are no such rules, explain why and delete the sample table.

| Rule/object | Initial state | Allowed action | Resulting state | Forbidden or exceptional paths |
|---|---|---|---|---|
| [TO FILL] | | | | |

## 9. Quality Requirements

Only list quality floors that matter for this product. A global NFR may relate to a goal or external constraint and does not need a journey.

| ID | Dimension | Verifiable requirement | Applies to | Source and confirmation | Related goal/journey or external constraint |
|---|---|---|---|---|---|
| NFR-001 | performance/security/privacy/compliance/availability | [TO FILL: concrete threshold or boundary] | | | |

## 10. Acceptance Criteria

### AC-001 - [TO FILL: acceptance name]

- Source: REQ-001, NFR-001
- Given [TO FILL: real initial state]
- When [TO FILL: user or system action]
- Then [TO FILL: observable result and state/data change]

## 11. Dependencies, Constraints and Risks

| ID | Type | Content | Impact | Response or verification |
|---|---|---|---|---|
| RISK-001 | dependency/constraint/risk | [TO FILL] | | |

## 12. Open Questions and Decisions

### Open Questions

This includes assumptions to verify: the question column states the assumption and its impact, the verification column states method and timing. Assumptions in the text refer to their OQ.
Status is one of "pending / in progress / resolved / closed" (open is accepted too). Closing requires a conclusion and its evidence.
When there are no open questions, write "none" and delete the sample table.

| ID | Question/assumption and impact | Blocking | Owner / how and when to verify | Status | Conclusion and evidence |
|---|---|:---:|---|---|---|
| OQ-001 | [TO FILL] | yes/no | | pending | |

### Decisions

| ID | Decision | Options considered | Conclusion and reason | Confirmation |
|---|---|---|---|---|
| DEC-001 | [TO FILL] | | | |

## 13. Change Log

| Version | Date | Change | Affected requirements/acceptance | Confirmation |
|---|---|---|---|---|
| v0.1 | {{DATE}} | First draft | REQ-001 / AC-001 | Current requirement discussion |
