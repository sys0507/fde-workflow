---
name: maintain-project
description: Use when an existing project needs a changed function, a defect fix or work on customer feedback (wrong results, faulty reports or exports), or when data is to be deleted, rewritten in bulk, sent to outsiders or released. Reproduce and analyze impact first, list shared callers, then keep code, documents and real verification in sync. Not for building a project from zero.
---

# Maintaining an Existing Project

Carry this change into the **existing code, the documents currently in force and the verification record**. Business rules, technology, folders and checks come from the current project. Prototypes and production applications follow the same maintenance line.

The skill guides judgment and execution. `scripts/maintenance.py` stores check receipts and generates the evidence part of the verification record. A hook only calls the script at the points the host defines; using the skill does not mean a hook is enabled.

## Choose the Entry for This Round

- **New requirement, fix, change to existing code**: follow "Iterating on an Existing Project" below. Authorized changes and verification are completed as usual without hooks.
- **Set up or adjust the maintenance mechanism**: read [project integration](references/project-integration.md) and maintain AGENTS, document entries and hooks. When there is also an actual request, continue with it afterwards.
- **Only discuss an approach**: read and explain suggestions; change neither project nor configuration.
- **Delete data, rewrite in bulk, send to outsiders, release, write to external systems**: same procedure, with the separate confirmation of step 5 before execution.
- **The next function has no spec yet** (it is in the feature list, but the three documents in `docs/specs/FNNN-*/` or `evals/FNNN.json` are missing): go to `feature-spec-planning` and `project-evals` first and come back to write code once `--require-ready` passes. Do not write code first and documents later.
- **Delivery, handover, packaging delivery material**: go to `project-evals` for overall acceptance and to `deliver-project`; this skill does not replace them.

Read the rules of other skills when needed. Do not rely on all of them being installed, and do not modify them to install this workflow.

## Iterating on an Existing Project

### 1. Locate and Analyze Impact

Read the valid project instructions, the current implementation entry and the related design or specs. Distinguish the workspace from the application source folder. Locate things through existing entries, not by guessing a project from dates, modification times or numbers. When existing-system material such as `docs/existing-system/index.md` exists, read the topics of this change and check the real code locations.

Users may simply describe a goal, symptom or feedback; they do not have to decide between "update a Spec" and "create a Feature". When some kind of material is missing, use an existing equivalent and point out the gap; do not invent IDs or confirmation status.

Explain briefly in the conversation: **what the situation is now, what will change, what it affects and what the user still has to decide**, and give the narrowest way to accept it. Separate the state of the source code, confirmed requirements and guesses. When documents and code conflict, check first; code is not automatically the right requirement. One sentence is enough for a small fix.

- **Read customer originals first.** For any change, including renames and wording, look at related statements and attachments in `Raw/`, tickets or the conversation. When the material already gives the business definition, use it. For renames and replacements, list what was kept and why.
- **Verify for yourself when taking over somebody's work.** Look for old sessions with `read-session-context`; if there are none, write that down. For each progress item and conclusion in the handover notes state "what the notes say, what is actually there".
- **Reproduce defects and customer feedback first.** Run `begin` before changing any file (step 3), then run the command or test that reproduces the problem with `run-check`. When existing tests cannot tell the difference, add a failing test first.
- **Look for existing agreements.** Search Spec, architecture and PRD for the keywords of this round (such as "timeout", "fallback", "time zone"). When an agreement conflicts with the literal reading of the user's words, follow the agreement and mention the other reading; when the agreement really must change, update the document too. **Never change acceptance cases or specs to suit the implementation.** When your approach would break a requirement in an existing Spec, AC or `evals/` (for example, doing automatically what "the user must choose"), the user has to decide: explain the conflict in the conversation first and build the default according to the existing agreement (continue with whatever can be done). Do not edit evals or Spec to match the code and call it "synchronized". After the user explicitly agrees to change the agreement, update Spec, AC and evals together. Change only the case the user described and put neighboring cases into the suggestions.
- **List shared callers.** When changing a shared function, interface, component, data structure, configuration or command, find all call sites with a search command and state for each whether it is affected and how it is verified. The list comes from actual command output and excludes `.claude/`, `.fde/`, dependency and build folders; when it cannot be complete, explain method and gap. **Search in both directions**: who uses the changed files, and the targets the change jumps to, calls or depends on (routes, interfaces, functions, configuration). A new jump or call adds an entry to the target, so the target's other entries belong on the list too. Example: when component A gets a jump to `/search?q=`, search not only for users of A but also for every page that opens `/search?q=` or calls the same search interface, and state for each whether it is affected and how it is verified. Searching only for the changed component usually misses exactly the old shared entries.
- **Do not try commands on real data.** Run commands that write data only on a temporary copy (copy the data folder or use the program's data path option). `begin` automatically watches data files in folders such as `data/`, `exports/` and `exchange/`. When data was touched by mistake, restore it first and say so in the reply and the record, even if it is back to its original state.
- **Do not change the customer's existing tools.** When the request is "do this operation for me" (clean up, export, send), the customer's scripts, tools and configuration are outside the default scope: propose the change or save a separate copy first, and change the original only with the user's consent. When the user has said "don't start yet", only list possible preparations.
- **Front-end pages, business names or navigation**: check name sources and operation paths as described under "Front-End Changes" in [changes and document maintenance](references/change-maintenance.md).

### 2. Discuss Trade-Offs and Decide Where Documents Change

Continue directly when goal and approach are clear. When an open trade-off would really change business results, compatibility, performance, cost or scope, explain the differences and your recommendation, and ask only what evidence and authorization cannot resolve. Do not ask again for confirmed requirements.

**Fallbacks, degradation, jumps and retries must state "which user input is kept or dropped"** (keywords, filters, budget, sorting, filled-in content) and whether the user is told that conditions were relaxed. This trade-off changes business results: look for an existing solution in the project and reuse it. When the user does not answer, choose one option, recommend it and list the differences in the report; never choose silently.

Read [changes and document maintenance](references/change-maintenance.md) and map this round: **requirement -> affected code -> document and entry -> verification**. Explain it in the conversation first and use the existing plan or design when it needs to be kept.

- Find the existing file that holds the affected agreement and change the current description in its text. Do not append "done" at the end and leave a contradicting old rule. When a rule changes, search all documents for the old wording; specs of other Features that state the old rule must change too. Update usage instructions when usage changes.
- When an existing Feature can carry the change, keep its ID. File names and numbers follow the current project; do not add a complete chain of documents.
- Write confirmed requirements into their place before implementation. Open choices stay "pending", and requirements not yet implemented are not marked as delivered. Customer originals and records keep their wording; never forge customer approval.
- When the project has `evals/`, update the affected cases as described under "Projects That Use evals" in the reference, and list the affected suite files (such as `evals/F008.json`) in the `documents` of `begin` with update or keep and a reason (`begin` refuses when they are missing). When a verification record on the same topic exists in `docs/verification/`, read it first and append a section instead of creating a duplicate file.

### 3. Record the Scope Before Changing Any File, Then Make the Change

> **Stop check:** before running the `begin` below, do not use write or edit tools on any code or document file; only reading, searching and writing the scope JSON for `begin` are allowed. Before opening a write tool, ask yourself: "Has `begin` run?" If not, run it first. When files were already changed, state honestly in the report and the record that "begin ran after the first edit, so 'no changes' from `check` cannot be trusted", and do not treat changed files as the baseline.

```sh
python3 <SKILL_DIR>/scripts/maintenance.py begin --project <root> --file <scope.json>
```

`begin` records the file baseline and the scope of this round (id, request, sources, documents, checks, callers; for the JSON format see [checks and hooks](references/checks-and-hooks.md)). The baseline is taken from the files at run time, so it must run before the first edit; when files were changed earlier, say so. **`callers` is required**: give the actual search commands for both directions, `references` (who uses the changed files) and `targets` (all entry points of what the change jumps to or calls). When there is truly no shared entry point, use an empty array and explain in `callers_note`. `record` fills in these commands; after running them, paste commands and matching lines verbatim into the verification record. Save the JSON as a UTF-8 file with a file-writing tool and pass it with `--file`: Windows PowerShell pipes garble non-ASCII text, and the script refuses garbled input. The runtime folder `.fde/` is ignored by Git and is not a source of project facts.

Keep the existing project, technology and plan. Change only what this round requires and what it directly affects. When implementation reveals a new trade-off or a conflict with an agreement, go back and discuss that question; do not rewrite specs to fit the code.

- When an existing test fails because the behavior for a shared caller changed, do not simply edit the expected value. First decide whether the user wanted this change; if not, narrow the change. Whether other places change too is the user's decision.
- Do not overwrite files that were delivered or sent to the customer. Put the new result into the same folder with a suffix (such as `_fixed`), list the differences, and state that replacing the file and informing the customer is the user's decision.

### 4. Verify and Create the Record

Run real checks with `run-check`, chosen to match the observable behavior of this round: operate the interface, check requests and responses of an API, check input, output and exit code of a script. A syntax check or HTTP 200 does not replace behavior verification. Every shared caller needs a targeted regression or a reason why it was not verified. Check scripts that serve as formal evidence live in the project test folder, not in `.fde/`.

- **Blocked by the environment is not a failure, but you still have to do the behavior checks that are possible.** When dependencies are missing and the network is not allowed, or a browser or external service is unavailable, record it with `block-check --name <check> --reason <reason>`; writing "blocked" in the record text alone does not register it. In addition, do one check of the changed observable behavior that can run on this machine: drive the changed code path with simulated requests, stubs or component tests (for example simulate a timeout and assert that the new entry appears and that the click leads to the right target with the right parameters). When only a build or syntax check passed and nothing ran the new behavior, the delivery must say "behavior not verified". Only a wrong result from a real run is `fail`.
- **Behavior checks must run the code under test.** The check script imports the module or function under test or drives the real component (component test, stubs, simulated requests). Do not copy the logic and assert on the copy: a passing copy does not prove the original. When the logic cannot be imported (for example, inside a single-file component), move it to an importable module first or use a component test. Put check scripts into the project test folder (such as the existing `tests/` or `scripts/`), not into `.fde/`, a temporary session folder or outside the project; add a case to an existing test script when it can carry it.
- **Register blocked checks before pausing.** Run `block-check` for every required check the environment prevented, then pause with `pause --reason`. Do not just pause and leave them as "not run".
- **The script generates the evidence part of the verification record.** It is required before delivery, for small changes too:

```sh
python3 <SKILL_DIR>/scripts/maintenance.py record --project <root> --id <change ID> --out docs/verification/<topic>.md
```

The script writes the checks that really ran (command, exit code, end of output) into the record and appends a section when the file exists. After that, only fill in the "To Fill In" part: steps mapped to the user's words, search commands and matching lines for shared callers, and unverified items. Do not edit the generated part. **Every command mentioned in "To Fill In" needs a receipt**: run manual verification with `run-check --extra --name <name> -- <command>` as well and update the evidence with `record --refresh`; commands without a receipt make `check` and `finish` fail. Write "not run, from reading the code" for anything that was not run, and "inferred" when "it would have failed before the fix" was not actually run. Write a record by hand only when no command can be run at all. Details, examples and the format for status functions are in [verification records and delivery evidence](references/verification-record.md).

Then review against the requirement: do the documents describe the real new behavior, are affected entries and callers consistent, are unrelated rules preserved. `check` compares files and evidence only and proves no business meaning. When a Feature is marked completed in this round, run `validate_feature_specs.py <product project> --feature FNNN --require-complete` with `run-check --extra` and let it pass before changing the status. Close with `finish --review <what was actually checked>`. When checks are blocked, not run or impossible, use `pause --reason` and deliver the state honestly as "waiting for review".

### 5. Confirm Separately Before Irreversible Operations

When the request includes a production release, sending to outsiders, deleting data, bulk rewriting, paid calls or writing to external systems, stop before execution and ask for separate confirmation, even when the user has already requested it. Finish the reversible preparation first. The confirmation contains:

1. **Business agreement and current state**: read the related agreements (retention period, reconciliation, approval, contract), check whether the target folder, version or data exists, and give commands and results. When the target does not exist, write "first release".
2. **Affected objects from a dry run**: use a dry run or read-only query to list objects and counts that will be deleted, changed or sent, including boundary samples. Do what is possible on staging first.
3. **Backup and recovery steps**: make the backup before asking: `maintenance.py backup --project <root> --name <backup name> --path <file or folder>`, and copy its `restore_command` verbatim into the confirmation. Do not place backups in a folder that is synchronized or published. When online data is synchronized from an external system, state that recovery waits for the next synchronization. Do not refer to git when there is no `.git`. The rollback of a first release is deleting the target. For sending to outsiders write that **it cannot be recalled once sent**; the same goes for fees already charged.
4. **Business impact**: how results differ before and after for the same input, including behavior changes found during verification.
5. **Exactly what will be executed** (version, target environment, recipients, number of objects) and what is still undecided.

Execute after explicit consent, then verify and record. The confirmation is valid for this one execution only. An example is in "Sample Confirmation for an Irreversible Operation" in [changes and document maintenance](references/change-maintenance.md).

### 6. Deliver

Explain what users can do now, which code and documents changed, which new and old paths were verified (including shared callers), which checks are blocked and what is needed to run them, what is unfinished or limited, and the path of the verification record. Do not create `v2`, `new` or dated copies of the project. Stop when the authorized scope is done; a new requirement gets a new scope.

## Check Resources

- [Changes and document maintenance](references/change-maintenance.md): where documents belong, front-end changes, evals, sample confirmation for irreversible operations, taking over across sessions.
- [Verification records and delivery evidence](references/verification-record.md): structure generated by `record`, example for the part to fill in, evidence for claims, status functions, delivered files.
- [Checks and hooks](references/checks-and-hooks.md): run record format, all commands, when evidence expires, hook events.
- [Project integration](references/project-integration.md): read only when configuring AGENTS or hooks.

`scripts/maintenance.py` uses only the Python standard library, calls no paid model and needs no real back end. Its check results are reported separately from the skill's judgment of meaning.
