# General Rules for Splitting Features

Use this when adding to or adjusting a Feature Map. What is general here is the way of judging and checking; the concrete boundaries come from the project's requirements, shared behavior contract, existing capabilities and delivery goal. Do not presuppose a feature list, a number of Features, an industry template or a fixed splitting dimension.

## Choose the Main Line First

Start from what the user wants to deliver, verify and iterate now, and choose the main line from real responsibilities and dependencies. When the user has clearly asked for stage-by-stage or module-by-module verification, base the proposal on that; do not go back to end-user functions because the result is mainly consumed internally.

| Main line | When it fits | Basis of the boundary |
|---|---|---|
| Business task or user journey | The point is to deliver work that users can complete, in batches | One recognizable business result with its complete necessary flow |
| Processing stage | Input is processed in sequence and each step has a checkable, reusable intermediate product | What the stage receives, which conversion it performs, what it hands over |
| Capability module | Responsibilities are stable and internals must be diagnosed, optimized or replaced separately | Clear responsibility, input/output agreement, consumer and local acceptance boundary |

All three are valid. One Map may combine stages, modules and business functions, but each result has exactly one owning Feature, so no work is counted twice. A Feature is a unit of planning and acceptance; it does not have to match a code folder, service or deployment unit.

## Identify Results from the Material

From the user journeys and acceptance conditions of the PRD, identify: who starts it under which conditions, with which input, to get which result, and how objects or states change. Check shared objects, states, invariants and recovery rules against the Product Spec. Reuse existing descriptions; do not build another requirement ledger.

- Express each candidate in one sentence, such as "the user completes an operation and gets a result" or "this module receives a kind of input and outputs a product used by a consumer". Data, models, indexes and converted artifacts can all be results when they have a real use and a decidable completion condition.
- Reference REQ/NFR, AC and PSC that really exist. Separate source facts, the Agent's suggestions and open trade-offs that affect boundaries.
- One requirement may span several Features and one Feature may carry several requirements. Do not turn each requirement or business object into a Feature mechanically.
- Architecture helps to identify responsibilities, input/output and real dependencies. A module boundary may become a Feature boundary, but do not allocate by the number of frameworks, services, databases or models. The Map can come before full architecture details; explain undecided points that affect boundaries and leave implementation choices to Architecture and Plan.
- When scope or global behavior has no basis, say what the PRD or Product Spec must add; do not add product rules while splitting.

## Make Independent Verification and Iteration Boundaries Clear

Stage or module candidates state at least the following, briefly, in the proposal and Map text; no separate report or spec system is needed.

| Content | Questions to answer |
|---|---|
| Responsibility and input | What the stage is responsible for, which input it receives under which known conditions, and which work stays upstream or downstream |
| Output and consumer | Which product or capability is delivered, which information and states must be kept, and who uses it |
| Independent acceptance | Which representative input is used to check the output, and how correct, missing, failed or partial results are judged; not only that the component starts |
| Iteration boundary | Which internal processing can be optimized alone while the agreement stays the same, and which changes affect direct consumers |
| Dependencies and handover | The concrete products or capabilities it depends on, and the business meaning and failure feedback the connection must meet |

Decoupling allows dependencies. Independent verification may use fixed representative samples and need not wait for the complete application; integration still has to verify the real handover and the final business result. When stand-ins are used, state their limits; a local pass is not a pass of the real chain.
Separate names or folders whose internals still read each other's undocumented state are not decoupled.

## Form Candidates and Decide to Split or Merge

Group the steps needed for the same responsibility along the main line, then apply the following judgments to candidates with doubtful boundaries. There is no need to compare every pair or to calculate scores.

| Judgment | Basis and handling |
|---|---|
| Keep as one Feature | The steps together deliver one business result, or complete one stage/module responsibility with a clear consumer; one or several technical layers may be involved. |
| Consider splitting | Different responsibilities, products that can be verified alone and fairly stable handover agreements, so problems can be located and iterated separately; explain the benefit and the new dependencies. |
| Consider merging | No usable deliverable or local acceptance boundary, every change cuts through both sides, or both must take effect together to keep an invariant of one operation. Missing a page or end-user flow alone is no reason to merge. |
| Dependencies are fine | It is enough that it can be accepted alone once the prerequisite input and output are agreed; modules need not run in isolation. Keep combined acceptance where needed. |
| Separate capability module | A real responsibility, input/output and a clear consumer are enough to consider it; it need not be used by several Features. When "shared code" or "future reuse" is the only reason for a platform, actual demand and a completion condition still have to be shown. |
| Adjust granularity | Review by responsibility, result, acceptance and iteration boundary; not because a module has a name, and not by pages, number of files, expected time or a fixed number of tasks. |

Long-lived business rules across Features can be followed through a shared PSC. Judge merging by responsibility, handover and invariants; do not merge every flow into one Feature because they share an object or state. Empty, failure and recovery paths are normally planned with the result they belong to; give them their own Feature only when the handling has its own responsibility, consumer and result.

For example, review inside simple content publishing can belong to the publishing Feature; when review has its own queue, forwarding, returns and acceptance goal, it can be another Feature. Media import, transcoding and distribution can be split by stage when each has a product, a consumer and a verifiable agreement.
These only illustrate the judgment; they are not a feature list other projects must copy.

## Check Coverage, Dependencies and the First Delivery

- Every REQ/NFR and PSC is assigned to at least one Feature, and every Feature references both source requirements and product contracts. Check that the actual business meaning is covered; listing IDs does not prove it. The result of each PRD AC also needs an owner and is later expanded by Feature AC.
  When a stage covers only part of an end-to-end AC, state its contribution and the combined verification; a finished stage does not mean the AC passed.
- Every result has one owning Feature; others may consume its output, and several Features may share a PSC. Do not assign every NFR or PSC to every Feature.
- A dependency names the business state, data, capability or output it needs. Separate hard prerequisites from suggested order; team division or use of the same service is not a Feature dependency. Dependencies must not form a cycle: when one appears, check boundaries, shared contracts or order instead of deleting a real dependency.
  Rework feedback during development is not a cycle; agree on the minimum input/output first and improve each stage with samples.
- Recommend an order from confirmed priorities and necessary dependencies and name the first product, capability or business result that can be verified. Stage verification can run representative samples end to end first; it need not wait for all upstream data or a general platform. Keep the business rules and quality requirements the current result needs.
- Optimization inside a module verifies its own product and direct consumers first. When input/output meaning or shared state changes, synchronize affected contracts and combined acceptance.
  After modules pass separately, still check the complete business result of the PRD, including user entry, follow-up flow and necessary end-to-end verification.
- Keep "out of scope", "approved deferral" and "deferral suggested by the Agent" apart. An unapproved suggestion is no reason to drop a current requirement.

## Present the Proposal and Confirm

Present one recommended proposal by default and first explain why this main line was chosen. For each candidate give name, verifiable result, scope, source contracts, dependencies and priority; for stages/modules add input/output, consumer, local verification and iteration boundary. One or two sentences are enough for the splitting basis; do not argue obvious boundaries at length. Compare alternatives only when a real trade-off changes scope, acceptance or delivery order.

People mainly confirm the main line, the first result, which capability can wait, whether a stage needs separate optimization and which flows must ship together. The Agent does routine grouping, coverage checks and dependency sorting and does not ask the user for each answer. When the material is sufficient, recommend directly. Ask only about questions that sources or authorization cannot resolve and that would really change a boundary.

In a discussion, present it in the conversation and create no files. Once writing is authorized, put the final reasons and order into the Map text; reuse what was discussed and do not generate another report. Authorization limits for confirming and deciding follow SKILL.md: authorization to confirm a PRD, choose an architecture or write documents does not automatically include deciding Feature boundaries.

Check before finishing: every candidate has a clear responsibility and result; stages/modules have input/output, consumer, independent acceptance and iteration boundaries; no requirement or contract is missing; ownership is clear; dependencies can be explained and have no cycle; verification of the first result and the final combined result are kept apart; major trade-offs were handled within the authorization.
The format check can only verify structure and traceability. It cannot prove that boundaries are sensible, modules are decoupled or the implementation passed acceptance.
