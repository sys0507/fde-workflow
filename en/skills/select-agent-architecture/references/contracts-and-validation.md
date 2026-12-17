# Implementation Contract, Verification and Handover

## Technical Contract to Fix in the Project

| Content | At least state |
| --- | --- |
| Node / tool | input/output, read-only/write, authorization scope, evidence, timeout/error, idempotency key, whether it can be replayed |
| State and version | version of the business object, run/attempt/thread/checkpoint, graph/configuration version, and who maintains each |
| Human handover | required role/person, action, scope, current version, exits for expiry/rejection/addition/dispute |
| Persistence | responsibilities of model context, checkpoint, business state, audit and events to be delivered; how failures across stores are coordinated |
| Recovery / cancellation | what is read after a restart, which nodes run again, how external side effects are checked; cancelling a run differs from cancelling a business task |
| Memory / collaboration | isolation of user/case/customer context, source/lifetime of memory, results and failure meaning of members |
| Run result | valid business artifact, references and coverage, failed/not run, resource use and actual version |

With long human steps, business state and responsibility records must not live only in the conversation or checkpoint. The business service verifies subject, object, action, expected version and idempotency key of resume input first; only a stored valid decision moves the process forward. Event delivery may be retried, so consumers must recognize the same decision. A checkpoint provides no atomic transaction across external systems.

The gap between "commit" and "notify/resume" needs a recoverable record, and a failed business commit must not look like a successful decision. When different components store business state and audit, define a consistency protocol and failure feedback; two independent writes are not atomic.

A lost response after a write is an unknown result: look up the operation identity and existing records before deciding to retry. Decide separately whether model calls, tool side effects and notifications may be retried; automatic SDK retries do not prove that a business call may be repeated.

## Minimal Order of Implementation

1. Reuse the current model, retrieval and services; fix the business path and upstream/downstream contract of this round and do not rebuild working modules.
2. Build minimal nodes/tools and allowed state transitions for the chosen version. Use dynamic choice only where needed. Do not enable cloud tracing, external memory or extra shell tools by default.
3. Implement domain permissions, object versions, idempotency and the source of business state first, then pause/resume and UI events. The model holds no identity with approval rights.
4. Verify the real path and failure windows in a small range and prepare a dependency only when it is needed. Installation, cost and external transfer follow existing authorization and credential rules.
5. Check state/protocol compatibility and directly affected old entries, and record real start/recovery steps and artifacts. Runtime folders, dependencies and caches do not go into normal Git; responsibility evidence is kept as the business requires.

When the user wants only a selection or plan, deliver the design and conditions to verify. When implementation is requested, continue to actual results; a diagram does not replace delivery.

## Verify the Difference the Choice Makes

| Scenario | What to observe |
| --- | --- |
| Fixed read-only task with two steps | plain code or the existing loop stays; the system does not grow for a framework |
| Long review, process restart | right object and version are restored; the real to-do still exists; a timeout is no consent |
| Side effect happened but checkpoint/response was not stored | no duplicate valid business result; the unknown state can be reconciled |
| Duplicate/out-of-order/late human callback | identity and current version are checked; late ones are rejected, duplicates return the same decision |
| Cancelled run attempt | stops computation that may be cancelled; committed business records are not undone; the final business state has its own rules |
| Tool/model error or exhausted budget | clear failure/unfinished state and usable range; no endless retries, no silent switch to an external service |
| A member reaches the maximum rounds or partly fails | check real output and coverage; framework SUCCESS is not a reached goal |
| Memory/tools of several users | no mixing of users/cases/tenants; legitimate refusals are recorded; logs copy no unnecessary text |
| Protocol/graph version update | new code does not misread old sessions/checkpoints; explicit migration or controlled stop |

Compare solutions with the same business problem, tools and, as far as possible, comparable model/budget. Confirm recovery, permission and result requirements first, then compare development, maintenance and latency. Claim no reliability without runs, and no failure rate, throughput or accuracy without evidence.

To maintain the skill, try independent read-only scenarios such as repeated expense approval, tickets with pauses, a read-only CLI, an assistant across sessions or an engineering batch. Give only actual background and goal, not the expected framework. Review consulting scope, implementation scope and subjective advice separately.

## Connect to the Existing Project

An existing RAG selection is the retrieval input contract. Data preparation remains responsible for original values and sources; Agent orchestration makes up no business facts. Maintain the project's Architecture / Feature / Evals, and do not add a second state machine or acceptance system to a mature project.

The delivery states at least: which layer and why, version/deployment constraints, actual changes, evidence for normal/recovery/rejection paths and unmet items. Format checks of the skill, scenario walkthroughs by an Agent and real failure tests are different kinds of evidence and cannot replace each other.
