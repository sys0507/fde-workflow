# Agent Technology Decision and Implementation Record

> Extend the project's existing decision document when there is one; do not create a second spec. Replace content in parentheses, cut sections that do not apply and remove this note. Everything below needs an actual basis; keep recommendations and run results apart.

## Business Goal and Scope

- Workload, users and result: (real source)
- This request: (selection / plan / sample verification / build)
- Existing model, retrieval, framework and entries: (what is reused and must not change)
- Actions and responsibility: (read-only, write, human decision; who is finally responsible)

## Selection by Layer

| Business mechanism | Layer needed | Main choice and basis | Alternative and why not chosen | What overturns it / minimal verification |
| --- | --- | --- | --- | --- |
| (actual task) | (orchestration / runtime / application integration) | (target version and observation) | (when meaningful) | (checkable condition) |

State which parts are official capability, finding in the environment, project suggestion and real test. Make differences of preview interfaces, language SDKs and transports clear. A framework choice does not replace a chosen model.

## State, Tools and Data Flow

| Object/node/tool | Input/output and source version | Permission/human condition | Source of state and side effects | Failure/repeat/recovery/cancel |
| --- | --- | --- | --- | --- |
| (actual boundary) | (contract) | (real subject and scope) | (source of facts and operation identity) | (documented exit) |

Describe business state, checkpoint, model memory and responsibility records separately. Record where data for external models/tools/tracing goes by actual configuration; "local CLI" does not answer the data domain question.

## Implementation and Acceptance

| Result / Feature | Technical points and planned locations | Precondition | Verification | Actual evidence and status |
| --- | --- | --- | --- | --- |
| (independent result) | (path or module) | (met / missing) | (normal path and key failure window) | (not run / passed / failed / blocked) |

## Handover and Open Points

Record the real entry, dependency/protocol/graph versions, recovery and migration, location/size/rebuild/cleanup of artifacts, and impact and verification time of every open point. When only a plan was requested, do not fill in fake commands or pass records.
