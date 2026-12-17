# PRD Content Quality Review

Use this when a draft is about to be confirmed. When updating an existing PRD, review only the change and the evidence, goals, journeys and acceptance it directly affects.
Judge from the current conversation and the material provided; go back to the original only when a missing or conflicting source affects the conclusion.

## Review Points

| Dimension | What to judge | Gaps worth reporting |
|---|---|---|
| Requirement evidence | Key problems, requirements and rules can be located in a material entry or user instruction; confirmation status and conditions are kept | Assumptions written as facts, unexplained conflicts, evidence used outside its scope |
| Goals and trade-offs | Important requirements explain their contribution to a GOAL/Journey; global constraints can be traced separately; priorities reflect the trade-offs of this round | Isolated functions, everything at top priority without a reason, scope cuts without explanation |
| Judging success | Metrics can actually be judged; quantitative goals have a baseline or a plan to measure it, a definition, data source and period | "Improve efficiency" without a way to judge it, invented baselines, functional acceptance used instead of business results |
| Behavior and acceptance | One requirement expresses one recognizable business capability; AC have real preconditions, actions and observable results | "Friendly/fast/reasonable" without limits, acceptance that only repeats the function name, contradicting rules or journeys |
| Assumptions and risks | Assumptions are marked and linked to an OQ; impact, verification and timing are clear; important open points are not hidden | Unconfirmed rules inside the confirmed scope, closed questions without conclusion, non-blocking assumptions without a verification plan |
| Depth and connection | Enough detail for product decisions; global and local specs keep their own roles; linked designs show their status | The complete state machine repeated in the PRD, designs taken as approved by default, invented content in irrelevant sections |

Check that GOAL/Journey references lead to real entries and that REQ/NFR and AC express the same business meaning. A script can only check structure and non-empty content, not that sources are real, relations sensible or the user approved.

Example for business results: "shorten processing time" alone cannot be judged. State where timing starts and ends, what is counted, the data source, the observation period and the target. Without a baseline, plan how to measure it instead of inventing a percentage. A qualitative goal can also be sufficient, for example that the target role completes a given task alone during an agreed trial period and it is recorded whether help was needed; task and period still need a basis from the user.

## Handling Findings

- Report only substantial gaps with exact location and evidence, as "location -> problem and impact -> suggested revision / point to confirm".
- Keep draft until questions that block core scope, business rules or acceptance are resolved. Confirmation does not require zero unknowns.
- Keep the OQ and verification plan for non-blocking assumptions. Whether source, goal and entry are related needs judgment; the presence of an ID is not enough.
- Reuse the PRD's open questions, decisions and the current reply; do not produce a score sheet or review report unless the user asks for one.
- Review comments support a judgment, while product decisions follow the user's authorization. Do not ask again when there is no new decision.

## Design References

The following were used to maintain this review method. They need not be opened or adopted in full while writing a PRD:

- [Atlassian PRD practice](https://www.atlassian.com/agile/product-management/requirements/): sources, assumptions and design links.
- [Aha! PRD guide](https://www.aha.io/roadmapping/guide/requirements-management/what-is-a-good-product-requirements-document-template): goals, measurement and depth adapted to the project.
- [GitHub Spec Kit template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md): priority reasons and observable acceptance; only its Feature Spec practice was borrowed.
- [BMAD PRD quality review](https://github.com/bmad-code-org/BMAD-METHOD/blob/bda3c5929f672019b90f39a3ea27259d35d00974/skills/bmad-prd/assets/prd-validation-checklist.md): sufficiency of decisions, substance, scope and fit.
