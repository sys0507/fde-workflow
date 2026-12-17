# Delivery Documents

Organize the content around what recipients have to do. These are five roles, not five files that must be created; reference suitable existing documents. Without an equivalent, use these default locations:

```text
docs/delivery/
  README.md                  single delivery entry, version and scope
  acceptance-report.md       scope, results, evidence and items that did not pass
  operations-manual.md       installation, start, maintenance and recovery
  usage-and-training.md      tasks by role, instructions and training status
  handover-record.md         assets, responsibilities, open items and sign-off status
  delivery-manifest.json     file index and version fingerprints
```

Relative links are resolved from the file they are in. A delivery inside the project may link to source code and documents. For a separate package, check links, necessary assets and recipient permissions again with the package as boundary. Absolute workspace paths, personal folders and chat messages are not runtime dependencies.

## Delivery Overview

State project and version, what is included and excluded, recipient roles, the separate status of material/acceptance/takeover/sign-off, suggested reading order, and the source and run entries. When a Git commit does not cover uncommitted changes, add fingerprints of the inputs behind the conclusions or an exact version note.

Deliverables can be organized as follows. Locate the software project as a whole and documents separately; do not list every function:

| ID | Deliverable and purpose | Location and version | Scope covered | Recipient | Status or limits |
|---|---|---|---|---|---|

The project README keeps its role and only gets one link to the delivery; do not copy the delivery report into it. The customer version contains no internal cost, unrelated material or internal debug logs. The machine manifest lists real files only; items not provided go into the list of missing items, without placeholder paths.

## Acceptance Report

State where the scope comes from, code/spec version, test data and environment, time, method and criteria. Link each actual result to its existing acceptance ID:

| Scope or AC / PSC | Implementation entry and acceptance operation | Source of the pass condition | Actual result | Evidence and version | Problem and handling |
|---|---|---|---|---|---|

Expectations come from the valid contract, actual results from run records. When a detailed report exists, this table is a summary with links. Keep `pass / fail / not_run / blocked / error / stale` and do not count items that were not run as passed. Include acceptance across functions, verification in the deployment environment, permissions and recovery according to this project's contract; do not borrow metrics or sample sizes from other cases.

When a real pilot or business effect is in scope, add observation range, time, baseline, uniform definition, actual metrics and adoption feedback. Without operating data, say that the effect cannot be judged yet.

## Deployment and Operations Manual

Let a qualified successor know what to do, what success looks like and where to turn after a failure. Organize what applies to the architecture:

- **Getting and installing**: source version, necessary assets, system and runtime requirements, lockfile, dependency installation and build commands.
- **Configuration and connections**: name, purpose, example value and origin of configuration items; interface addresses and access requirements, data sources and field contracts. Describe the controlled way to obtain credentials, never real values.
- **Start and check**: working directory, command, port/entry, start and stop, dependency order, health check and a minimal business operation. Name verified environments; do not assume others work.
- **Data and version changes**: existing database structure/migrations, seed or import method, storage location; upgrade preconditions and available rollback.
- **Daily operation and recovery**: logs, monitoring, common failures, retry or manual takeover, backup and recovery, upgrade contact. Distinguish "recovery steps are written" from "a drill really passed".

State that an item does not apply when there is no database or production deployment. Operational capabilities that do not exist are listed as missing or limited; do not add an operations system, invent commands or promise RPO/RTO to fill the manual. When existing operation records are used, state version and environment. When something cannot be verified now, keep reproducible steps and the unverified status.

## Usage and Training

Describe entry, input, operation, result, next step and exception feedback by real role and task. Use screenshots only when they help and really come from the matching version; do not recreate screenshots of every page by default.

| Role and task | Precondition and input | Operation path | Successful result and next step | Common problems / feedback |
|---|---|---|---|---|

When training is part of the task, provide exercises on the actual system, explanation material and a check whether each role can work alone. Record planned, material sent, actual participation and passed operation separately. Without a training session there is no attendance list, satisfaction score or "training completed".

## Handover Record

The record covers applicable assets, known problems and maintenance responsibility, and keeps the actual sign-off status.

| Asset | Source and version | Purpose/dependencies | Where or how to take over | Receiving role | Returned / still missing |
|---|---|---|---|---|---|

Besides code and normal configuration, AI projects register assets that exist: model identifier and configuration, prompts and tools, runtime skills, knowledge sources and index rebuilding, ontology/graph schema and instances, connectors, workflows and evaluation samples. Skills that only helped development are not runtime dependencies. For model weights, customer data and third-party content, record only the approved way to obtain them; do not copy them by default.

Describe reuse boundaries by "general code/methods, customer rules and customization, original customer data, third-party dependencies". Mark unknown rights as to be determined; do not decide on licensing or invent permission. Credentials are handed over through the agreed channel; the package contains only sample configuration.

| Problem or missing item | Affected scope and current state | Basis | Next step and responsible role | Confirmed date/condition |
|---|---|---|---|---|

Write "not decided" when responsibility or date was not agreed. When the customer accepted open items, cite version, scope and conditions of that record; without a record nothing was accepted. The sign-off area records the actual recipient, time, version, scope and open items; when it has not happened, state "not signed off".

When on-call duty, support or a launch decision is part of the project, cite confirmed owners, escalation channel, support scope and period, and the evidence and decision to launch, reduce scope, postpone or stop. A delivery report may make recommendations but cannot approve on behalf of the people in charge.
