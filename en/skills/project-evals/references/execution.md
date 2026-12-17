# Execution and Maintenance

## Validation and Execution Are Separate

```sh
python3 <SKILL_DIR>/scripts/validate_evals.py <project root> --suite evals/F001.json --require-bound
```

`checks` in the output contains check IDs, linked cases and `effective_inputs`, which combines suite, sources and explicit inputs. The command only reads files, calls no model and runs no command of the suite. `ok: true` means the definitions are valid; `behavior: not_evaluated` is a constant reminder that acceptance has not run.

Before execution, review whether the command verifies the linked assertions, which side effects it has and whether they are authorized. A declared argv is no additional authorization for paid calls, deployment or remote writes.

## Within a Maintenance Change

When `maintain-project` is handling a change, use its active record and list the check IDs of this round in the `checks` of `begin`. Settle the expected paths of cases, data and test files before creating the record and make sure they exist before execution. Run every command check once; do not run it bare first and repeat it for the record:

```sh
python3 <MAINTAIN_SKILL_DIR>/scripts/maintenance.py run-check \
  --project <project root> --id <change ID> --name F001-export-behavior \
  --input evals/F001.json \
  --input docs/PRD.md \
  --input docs/specs/product-spec.md \
  --input docs/specs/F001-export/spec.md \
  --input backend/tests/check_export.py \
  --input backend/tests/fixtures/orders.json \
  -- python3 backend/tests/check_export.py
```

Replace the sample paths. Pass every entry of `effective_inputs` as `--input`; code files already in the `sources` of the maintenance record can be left out. Changes to cases, tests, input or specs then invalidate the matching receipts. The maintenance procedure completes `check`, the review of business meaning and `finish`; its closing rules stay the same.

When an active record forgot a check, do not work around the allow-list or overwrite the baseline. The script has no command to add required checks: run a newly found check as described under "Separate Acceptance" below, write it into the formal record and note that it is outside the automatic gate of that maintenance record; the original checks and closing continue as usual. Declare it completely at the next `begin`. Actual operation and conclusion of manual checks also go into the formal record; a meaningless successful command is not a machine check.

## New Projects and Separate Acceptance

Run the project's native check directly from the project root with the bound argv and record the real exit status and assertion output. Manual or browser operations follow their manual definition. Without a maintenance change, do not invent source changes for acceptance and do not create a maintenance record that requires "the source must change".

Put native test reports and necessary logs into the existing artifact folder; without a convention use `.fde/project-evals/` (projects already using the old path `.codex/project-evals/` keep it) and add it to the project `.gitignore` before files are written. The formal verification record is the source of acceptance conclusions; the runtime folder holds only artifacts that can be rebuilt. When a record still refers to unique evidence there, move it to the agreed delivery storage before cleaning. Create only logs you need and copy neither the project nor its dependencies.

A formal record contains at least:

| Item | Content |
|---|---|
| Scope | suite, eval ID, source AC / PSC |
| Conditions | code version; fingerprints of related inputs when there are uncommitted changes; sample and scoring version; actual environment |
| Method | actual argv or manual operation, run time, necessary repetitions |
| Result | whether each expectation is met; pass / fail / not_run / blocked / error |
| Evidence | location of native report, log or necessary screenshot; "tests passed" alone is not enough |
| Limits | items not run and why, which overall acceptance is still not covered |

One real observation can serve as manual evidence. It must not be presented as an automated test or reused unconditionally for another implementation or environment. Commands, input and output of manual verification go into the formal record; mentioning them in the conversation and deleting the artifacts is not enough. A case said to "fail before the fix" must really have run on the old implementation; otherwise write "inferred, not run separately" with equivalent evidence.

## Report Results Correctly

- Missing dependencies or authorization before the run: `blocked`. Not attempted: `not_run`. Problems with command or infrastructure: `error`.
- An assertion that does not meet the expectation: `fail`. `pass` only when all necessary assertions of this round really ran and were met.
- Exit code 0 is necessary evidence for a command check, but test counts and skipped items still have to be checked; it does not prove that the tests cover all business meaning.
- When the maintenance script finds outdated inputs, it reports a failure and "Check evidence is out of date"; mark the old evidence `stale` in the formal record and run the affected items again. Separate acceptance compares the recorded versions/fingerprints in the same way.
- With model scoring, scores come from real scoring output and business thresholds from the contract. Never fill in simulated scores when running was not authorized or only the scoring script exists.
