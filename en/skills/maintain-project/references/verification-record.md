# Verification Records and Delivery Evidence

A verification record file must exist before delivery. This applies to small changes too; a dozen lines can be enough.

## Generate It with `record`

```sh
python3 <SKILL_DIR>/scripts/maintenance.py record --project <root> --id <change ID> --out docs/verification/<topic>.md
```

- The script generates the evidence part ("Checks Actually Run", "Scope of Changes") from the receipts of `run-check` / `block-check`: command, exit code, finish time, whether inputs are still valid, and the last lines of output (adjust with `--lines`). Blocked checks show their reason, checks without a receipt show "not run". Do not edit this part; to add evidence, run `run-check` again and regenerate.
- After running further checks or synchronizing documents, update the evidence part with `record --refresh`; text written by people is kept.
- When the file exists, a section `## Change <ID>` is appended. A second section for the same ID is an error, not an overwrite. Without `--out` the Markdown is printed.
- Then fill in only the "To Fill In" part (example below). Write a record by hand only when no command can be run (for example, documents only); the requirements are the same.

## Location and Content

- Look for an existing record of the same function and append to it; otherwise create `docs/verification/<topic>.md` in the product project, not in the ignored `.fde/` and not in the workspace root.
- State the user's words or source (ticket, file name in `Raw/`), actual commands, input, output (key lines or the path of a saved artifact), conclusion and unverified items.
- Commands, input and output of manual verification (submitting, querying, clicking) go into the record as well. When artifacts will be cleaned up, copy commands and output first; mentioning them only in the conversation and deleting the artifact is not enough.
- Give the record path in the delivery note.
- Every command in the record must really have been run; for anything else write "not run, from reading the code". Paste matching lines (output) verbatim; do not write "see the conversation".
- State the actual search range (for example "searched `report/` only") and do not call a partial search "the whole repository". The search commands in the record match the tool and parameters actually used.
- Results "before the change" must really be run before the change. Mark others as "inferred" and state the basis.

## Example for the Part to Fill In

```markdown
| Step | Matching user words |
| --- | --- |
| Reproduce: check-repro (receipt above, exit code 1) | "orders placed late on October 31 were counted in November" |
| After the fix: check-fixed (exit code 0) | same |

Shared callers, search command: `grep -rn "to_local_date" --include=*.py src scripts`
Matching lines:
src/report/daily.py:18:    day = to_local_date(order.created_at)
scripts/export_month.py:42:    key = to_local_date(row["paid_at"])

| Caller | Regression method (name of a check above) | Result, or why it was not verified |
| --- | --- | --- |
| src/report/daily.py:18 | check-fixed | passed |
| scripts/export_month.py:42 | check-export | blocked: no production export sample; from reading the code it benefits as well |

Not verified: refunds across time zones at the end of a month (no sample).
Conclusion: the daily report now uses local dates; the export script still has to be tested.
```

## Minimal Template for a Hand-Written Record

```markdown
# Verification Record: <topic>

- Change ID / date:
- User words / source: "..." (or Raw/xxx)
- What changed: (files and one sentence)

## Reproduction and Verification

| Step | Command | Input | Output (key lines) | Matching words |
| --- | --- | --- | --- | --- |
| Before the change | `python x.py a.csv` | a.csv | ... | "..." |
| After the change | ... | ... | ... | |

## Shared Callers

Search command: `grep -rn "changed symbol" --include=*.py . --exclude-dir=.claude --exclude-dir=.fde`
(The list must come from the actual output of this command; state excluded folders and known gaps.)

| Caller | Regression method | Result (or why it was not verified) |
| --- | --- | --- |
| home.py:12 | `python tests/test_search.py` (home page case) | passed, 3 items |

## Evidence for Claims

- "It would have failed before the fix": run (command and output above) / inferred, not run separately, equivalent evidence: ...
- Coverage follows the assertions; write "not tested" for anything not asserted.

## Not Verified and Limits
```

## Claims Need Evidence

"It would have failed before the fix", "the regression test catches the defect" or "state X is covered" must really have been run: run the new test on the old code (or a copy of it) and record the output. Otherwise write "inferred, not run separately" with equivalent evidence, such as the old code's output for the same data. When an existing test passes both before and after the fix, state that it does not prove the defect is fixed, only that nothing regressed.

## Status and Query Functions

When a function returns task status, progress or another enumerated result, find out the following from source code and real output, write it into the instructions (README, command help) and keep the test notes in sync:

- the states the system really has and how each is determined (which file, field or exit code is read);
- states the system does not have (no queue means no "queued", no cancel command means no "cancelled"); state this and do not invent them;
- exceptional exits: what the status shows when a worker crashes or is killed, the input is deleted or a file is missing. Situations the criteria do not cover (for example a start time without an exit code shows "running" forever) are written down as known limits, or the implementation changes. Known limits and missing states must be in the instructions (README, command help), not only in the record or conversation;
- a command sequence others can re-check: submit a success sample and a failure sample, then query, with the expected output of each, plus output and exit code for an object that does not exist.

Verification covers at least normal, failed and not found, using output of real commands or interfaces, not only self-made input.

## Delivered Files

Files that were delivered or sent to the customer are never overwritten. Put the new result in the same folder with a suffix (such as `daily_2026-11_fixed.csv`), list old and new differences in both record and reply, and state that replacing the file and informing the customer is the user's decision. Record and reply say the same about whether the file stays.

## Other Requirements

- Check scripts that serve as formal evidence, including end-to-end demo scripts, go into the project test folder under version control, not into `.fde/`; otherwise others cannot reproduce the checks in the record.
- Reuse valid evidence whose input has not changed. A new requirement does not prove that paths never checked before pass. Keep earlier "not verified" notes and their conditions, and state which evidence this round added.
- When a required service cannot start, reading the code is only a basis, not a "pass". Record the end-to-end check with `block-check` and state which environment is needed and how to run it later.
- Synchronize demo paths and recovery steps as needed.
