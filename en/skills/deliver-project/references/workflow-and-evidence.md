# Workflow and Evidence

## Using Existing Results

| Existing result | Use in the delivery | What must not be concluded |
|---|---|---|
| PRD, Product Spec, Feature Spec or equivalent | scope, business conditions, AC / PSC, explicit exclusions | being in a spec means being implemented |
| Plan, Tasks, change records | locating code, open work, past decisions and related checks | ticked means accepted |
| Code, build configuration, lockfile, interfaces and migrations | confirming entry, dependencies, operation and version | source code can be deployed in any environment |
| evals, native tests and verification records | reusing case IDs, expectations, actual results and evidence | coverage or a structure check means the behavior passed |
| Maintenance records | locating changed files and real run results of a round | one closed maintenance round means the whole system was accepted |
| User feedback, training and pilot records | adoption, open items, takeover by role and real effect | sent material means training, sign-off or benefits |

A standard project uses `docs/verification/` as the formal entry for verification conclusions, which may refer to maintenance receipts, native test logs and screenshots. Runtime folders may be cleaned: store unique evidence still needed in the project's agreed evidence storage and update the reference. A temporary absolute path is not the only entry for a recipient.

`maintain-project` synchronizes code and valid documents, `project-evals` handles cases, execution and acceptance records. This skill collects their results; it does not rebuild the maintenance state, replace the cases or install hooks. Other projects reuse their own procedure for the same roles and do not need these two skills.

## Keep Acceptance Status and Validity

| Original result | In the delivery report |
|---|---|
| `pass` | cite real evidence and version; report a pass only for covered items |
| `fail` | keep the unmet expectation, actual result, impact and where it is fixed |
| `not_run` | state that it was not run and the next step; not "passed, screenshot pending" |
| `blocked` | name the missing environment, material or authorization and what removes the block |
| `error` | record the runtime or infrastructure problem; neither a business pass nor a normal failure |
| `stale` | state which inputs changed; verify only affected items again |

When reusing evidence, compare code version, fingerprints of uncommitted changes, spec, test data, check implementation and necessary configuration with the record. Without version information and without a way to establish the relation, mark the validity as unconfirmed; a newer file is not automatically the current result. New hashes in the manifest prove only the content of files now, not the version used in an earlier run.

Derive the delivery scope from the user's request and the valid contract, then check every scope item; do not pick the scope backwards from "cases that pass". A partial delivery can be complete within the user's scope; gaps in overall acceptance are disclosed separately.

When you find a failure, outdated evidence or a conflict between documents and code:

1. A factual error that only needs a corrected document: correct it and update the reference.
2. Acceptance must be completed and is authorized: run the necessary check once in the project's native way and update the original record.
3. Code or a business agreement must change: follow the existing development/maintenance authorization; without it, record the problem and where it is handled, and continue with the rest of the material.

Never cover past failures with a new report or write suggestions from the delivery notes as approved product rules.

## Confirm Material, Takeover and Sign-Off Separately

- **Material status**: required files exist, content is usable, links and versions can be checked; missing items are stated.
- **Business acceptance**: whether functions and cross-function behavior required by the contract have applicable passing evidence.
- **Takeover verification**: whether the target role completed operation, usage or recovery in the target environment; when only the manual was read, call it a document review.
- **User sign-off**: who confirmed what, when, for which version and scope. Without a record write "not signed off"; do not fill in names, dates or assumed acceptance of open items.

Pilot and business effects depend on real observation. Reported metrics need baseline, period, sample range, definition, actual result and limits; with only estimates or demo data, state that there is no evidence of real effect. Training material can be prepared in advance, but attendance, operation results and formal handover only record what has happened.
