# Checks and Hooks

## Roles of Skill, Check Script and Hook

- **Skill**: guides the Agent in understanding the request, determining impact, changing code and documents, and judging whether the content meets the requirement.
- **Check script**: reads the file scope declared by the Agent and the actual check results, and finds missed changes, unintended changes, missing verification and expired evidence. It does not understand the business or propose changes.
- **Hook**: connects the script call to a point defined by the host. This adapter receives the `Stop` event when the host is about to end a reply; Codex and Claude Code use the same entry. It runs automatically only after it is configured, loaded and trusted, not because the skill was copied.

The same `scripts/maintenance.py` offers the manual commands and the `hook` event entry. The project supplies business files and check commands. The event adapter covers the `Stop` protocol of Codex and Claude Code (standard input JSON with `hook_event_name`, `session_id`, `cwd`, `stop_hook_active`; output `decision: block` + `reason`, or `systemMessage`). Other hosts need their own integration.

## Run Records

The script resolves the paths below relative to `--project`, which is the workspace root and not necessarily the source folder of an application. Read the actual files and settle the scope first, then pass the JSON of this round to `begin` through standard input. The following only shows the structure:

```sh
python3 <SKILL_DIR>/scripts/maintenance.py begin --project <workspace root> <<'JSON'
{
  "id": "change-existing-behavior",
  "request": "Adjust the existing function according to the confirmed requirement",
  "sources": ["src/feature.py"],
  "documents": [
    {"path": "docs/behavior.md", "action": "update", "reason": "the behavior agreement changes with this round"},
    {"path": "README.md", "action": "keep", "reason": "start and usage are not affected"},
    {"path": "docs/verification.md", "action": "update", "reason": "records the real verification of this round"}
  ],
  "protected": ["inputs/original"],
  "checks": ["behavior-check"],
  "callers": [
    {"direction": "references", "search": "rg -n \"FeatureWidget\" src"},
    {"direction": "targets", "search": "rg -n \"/search\\?q=|api\\.search\\(\" src"}
  ]
}
JSON
```

The same JSON can be saved as a UTF-8 file and passed with `begin --project <root> --file <file>`. On Windows PowerShell `--file` is mandatory: pipes in PowerShell 5.1 re-encode with the local code page and garble non-ASCII text, and the script refuses garbled input with a hint. Run `begin` before the first edit; only then is the baseline the state before the change.

Replace the files, folders, language and check names of the example with the actual scope of the project; do not create these files to match the example. `documents.action` is `update` or `keep`, and both need a reason. `protected` lists only existing paths that clearly must not change this round. Source files may include new files that do not exist yet.

`callers` is required. `references` are the users of the changed files (who uses the component, function or interface); `targets` are all entry points of whatever the change jumps to, calls or depends on (a new jump or call adds an entry to the target, so its other entries matter too). Each item has the actual search command. `record` puts them into "Shared callers" of the verification record; after running them, paste commands and matching lines verbatim. When only one direction applies, or there is truly no shared entry point (`"callers": []`), `callers_note` must give the reason.

`begin` refuses a scope that forgets acceptance cases: when the project (or its product project) has `evals/*.json`, `documents` lists at least one related suite with update or keep. It also remembers content and write time of data files in `data/`, `exports/`, `exchange/`, `outbox/`, `uploads/` and `db/`. `check` fails when data outside the scope was changed, and warns, also in the record, when it was changed and changed back.

There are three more reminders that do not block execution. When a declared source file was modified within 15 minutes before `begin` (a freshly copied or checked-out project does not count), it says that the baseline may not be the original state, and "no changes" from `check` and "unchanged" from `record` are marked as unreliable. When a `run-check` command contains a script outside the project or inside the runtime folder, it says that others cannot re-run it and marks this in the record. When `pause` finds required checks that were neither run nor registered as blocked, it asks for `block-check` before `pause`.

The script creates `.fde/maintenance/runs/<id>.json` and the check output, and makes sure the project `.gitignore` ignores `/.fde/maintenance/`. When an older `.codex/maintenance/` exists and `.fde/maintenance/` does not, the old path stays in use. These files are the execution state of this round; source code and the formal verification record are the lasting delivery. Clean them up only when no change is active and the formal record no longer depends on unique evidence in them; move evidence still needed to the place the project has agreed on first. An existing ID is never overwritten.

Session binding prefers an explicit `--session-id`, then `CODEX_THREAD_ID` (Codex) or `CLAUDE_CODE_SESSION_ID` (Claude Code) from the environment. Native integration is proven only after the environment value was confirmed to equal the `session_id` of hook events on the target host. Without a binding, checks can still be run by hand, and the hook does not guess the current task.

## Running and Finishing

```sh
python3 <SKILL_DIR>/scripts/maintenance.py run-check --project <root> --id <change ID> --name <check> -- <actual command and arguments>
python3 <SKILL_DIR>/scripts/maintenance.py run-check --extra --project <root> --id <change ID> --name <manual check> -- <actual command>
python3 <SKILL_DIR>/scripts/maintenance.py block-check --project <root> --id <change ID> --name <check> --reason '<environment reason>'
python3 <SKILL_DIR>/scripts/maintenance.py check --project <root> --id <change ID>
python3 <SKILL_DIR>/scripts/maintenance.py record --project <root> --id <change ID> --out docs/verification/<topic>.md
python3 <SKILL_DIR>/scripts/maintenance.py record --refresh --project <root> --id <change ID>
python3 <SKILL_DIR>/scripts/maintenance.py finish --project <root> --id <change ID> --review 'which behavior was compared with requirement and design'
```

Commands run as argument arrays without a shell. Checks run in the project root and store exit status, output and the fingerprints of declared sources and extra `--input <relative path>` files. When test scripts, related configuration or data are not in `sources`, include them with `--input`. Updating only the verification record does not invalidate completed code checks.

Directory links inside a directory input that point inside the project are followed. Links that leave the project or form a cycle raise an error and produce no valid receipt.

`check` and `finish` also verify that every command in the "To Fill In" part of the record (python, node, npm, pytest and so on) has a receipt, except where the text says "not run", "inferred", "re-check" or "to run later", and that a `tasks.md` marked completed in this round has a passing receipt of `validate_feature_specs.py --require-complete`. `--extra` is for manual verification not declared at `begin`; it does not affect required checks.

Backup and restore do not need `begin`:

```sh
python3 <SKILL_DIR>/scripts/maintenance.py backup --project <root> --name before-delete --path EquipLoan/backend/data
python3 <SKILL_DIR>/scripts/maintenance.py restore --project <root> --name before-delete
```

Backups go to `.fde/backups/<backup name>/`, which is added to `.gitignore`; an existing name is not overwritten. Restoring checks the checksums first and restores nothing when a file is damaged. The output of `backup` contains a `restore_command` that can be run as it is.

`record` generates the evidence part of the verification record from stored receipts; `--refresh` updates only that part and keeps what people wrote, see [verification records and delivery evidence](verification-record.md). `block-check` runs nothing; it records that a required check is blocked by the environment and why. Once the environment is available, `run-check` replaces it. `check` reads current files and stored results without running tests again. It verifies that files to be updated changed, files to be kept or protected did not, checks really ran and succeeded, and check inputs are still valid. A different content hash only proves a change, not correct meaning; the executing Agent writes `finish --review` after an actual review.

With project evals, `checks` uses the check IDs of the suite, and `--input` includes suite, source specs, tests, data and configuration (`effective_inputs` from the `project-evals` validator). Several cases may share one check with sufficient assertions; link eval ID -> check ID -> evidence in the formal record. Here too only process results and fingerprints are stored; business assertions are not interpreted, and a manual check that was not performed does not count as passed. For pure acceptance without code changes use the project's native checks and verification record; do not invent a maintenance change.

While waiting for a user decision, mark the change with `pause --reason <reason>` and continue with `resume`. They only change the run state, not product specs or acceptance status. A finished record does not take over the next request; each round uses a new ID.

## Hooks

`hook --project <root>` receives the host's JSON on standard input and currently handles only `Stop`:

- It looks only at changes bound to the current `session_id` that are neither paused nor finished. Without a match it exits silently, so a pure discussion is never drawn into a maintenance task.
- When several active changes cannot be told apart, the input is damaged or the check fails to run, it reports `error`; it neither guesses nor passes.
- A known `fail` can return files and reasons and ask the Agent to continue once. This continues the current work and does not edit files for the Agent. With the same problem fingerprint, or when `stop_hook_active` is set, it only reports, to avoid endless loops.
- `not_run` names the unfinished checks and is never presented as `pass`. Pause the change when waiting for information.
- `blocked` means a check cannot run because of the environment (recorded by `block-check`). It is only reported and kept apart from a behavior `fail`. Priority: `error` > `fail` > `blocked` > `not_run` > `pass`.
- `pass` only means the deterministic conditions are met; business meaning and page review remain the skill's work.

The hook reads business files only and may write the check cache of this round. It does not run test commands, rewrite business documents, inject generic prompts, force planning or guess requirements from the chat. The workflow can run with the check commands first and connect the hook later.

The protocol follows the official Codex Hooks documentation (https://learn.chatgpt.com/docs/hooks) and the description of the `Stop` event in the official Claude Code Hooks documentation; input and output fields depend on the version in use. A passing stdin protocol test does not mean that the target client loaded, trusted and triggered the hook. Native events, session binding and trust must be verified and reported separately.
