# deliver-project: a delivery somebody else can take over

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Turns a finished project into a set of documents, so that whoever takes over knows without the chat what was delivered, how to run and use it, how far acceptance went and what is left.

It assembles facts. Complete material is not customer acceptance, let alone sign-off.

## When to use it

| Situation | Use |
|---|---|
| Development or an iteration is finished and has to be delivered or handed over | this skill |
| Delivery material exists and the version changed | this skill, update only what is affected |
| Nothing was accepted yet | `project-evals` first |
| A defect is found during delivery | `maintain-project` |
| A quote or proposal before development | outside its scope |

## Before you start

- Scope and version of this delivery and who receives it.
- Real acceptance records (`docs/verification/`). Without them they are listed as missing.

## How to call it

Codex: `$deliver-project`. Claude Code: `/deliver-project`. For example:

- "F001 is done, prepare the delivery material for the customer's operations team."
- "Tell me what a delivery would need, don't touch any files."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Prepare delivery material**

```text
Use `deliver-project` to prepare the delivery material for <scope and version>. The recipient is <customer / operations / next developer>.
Include delivery overview, acceptance results, how to run it, how to use it and handover items, in docs/delivery/.
State honestly what failed, was not verified or is missing, and do not describe complete material as accepted by the customer.
Work locally only. Do not send or deploy anything.
```

**Update existing delivery material**

```text
Use `deliver-project`. This time we updated <changes>, so synchronize the affected delivery documents and the file manifest.
Check whether the earlier acceptance results still apply to the current code and mark outdated ones.
```

## What it does

1. Matches item by item: scope -> spec -> code -> acceptance result -> delivery material.
2. Checks whether acceptance results refer to the current code. Outdated, failed and not-run results are shown as they are.
3. Assembles the material. Usable documents are referenced, not rewritten. Commands and referenced files in every packaged document are checked and outdated ones corrected.
4. Creates the file manifest with checksums for version checks.
5. Tells you **separately** how far material, business acceptance, takeover verification and customer sign-off have come.

## What you get

```text
docs/delivery/
├── README.md                  delivery entry, start here
├── acceptance-report.md
├── operations-manual.md
├── usage-and-training.md
├── handover-record.md
└── delivery-manifest.json     file manifest and checksums
```

This is the default location. Existing project documents are referenced, so not all five are always created. The output is Markdown; ask for Word, PDF or an archive if you need one.

## Scripts

```bash
# remember the current checksum of every file
python3 <skill folder>/scripts/delivery_manifest.py snapshot --project <application root> --manifest docs/delivery/delivery-manifest.json

# check later whether files changed
python3 <skill folder>/scripts/delivery_manifest.py check --project <application root> --manifest docs/delivery/delivery-manifest.json
```

It checks only files listed in the manifest and neither runs the project nor judges business acceptance. After code changes, a new `snapshot` alone does not keep old test conclusions valid.

## What you decide

- When a code defect is found: fix it before delivery, or keep it and state it in the material. Code is not changed without your consent.
- Sending, deployment, release and sign-off: you are asked separately before each.
- Which material may go to the customer and which stays internal. The manifest marks them `recipient` and `internal`, but this is only a label and does not stop anybody from opening a file.

## How it connects to other skills

- Before: combined acceptance with `project-evals`.
- After: customer feedback goes to `maintain-project`; come back to update the delivery material.

## Limits and trial results

- Trials: failed the first time on Claude Code (it did not enter the delivery procedure) and passed after the revision of 2026-12-16; partly passed on Codex, not re-tested after the revision.
- The manifest script has unit tests and also checks whether customer material mentions names of internal files.
- The workflow currently ends at delivery. Usage and business results after launch only have a place in the acceptance report; there is no tool for continuous tracking.

## Folder contents

| File | Content |
|---|---|
| `references/delivery-documents.md` | what goes into each of the five documents |
| `references/workflow-and-evidence.md` | how acceptance evidence maps to the delivery |
| `references/manifest.md` | manifest fields and example |
| `scripts/delivery_manifest.py` | manifest script |
