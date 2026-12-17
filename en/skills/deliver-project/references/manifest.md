# Manifest and Checks

`scripts/delivery_manifest.py` uses only the Python 3 standard library. It reads explicitly listed project files and stores/compares SHA-256. It does not scan the project, read environment variables, call external services, run project tests, or compress or publish files.

## One Maintainable Manifest

The default path is `docs/delivery/delivery-manifest.json`. The Agent fills in the following structure from the actual delivery scope; replace sample names and paths. `inputs` are the basis for this version check, `artifacts` the files actually delivered, `omissions` the known missing items.

```json
{
  "schema_version": 1,
  "project": "Order Desk",
  "release": "v1.0-review",
  "scope": "local order query function and takeover material",
  "inputs": [
    {"path": "docs/specs/F001-query/spec.md", "role": "basis of the scope"},
    {"path": "backend/query.py", "role": "current implementation"},
    {"path": "docs/verification/F001.md", "role": "formal acceptance record"}
  ],
  "artifacts": [
    {"id": "D-001", "title": "Delivery overview", "path": "docs/delivery/README.md", "audience": "recipient"},
    {"id": "D-002", "title": "Operations manual", "path": "docs/operations.md", "audience": "recipient"}
  ],
  "omissions": [
    {"id": "D-003", "title": "Takeover record in the target environment", "reason": "target environment not provided yet", "next_step": "operations provides the environment, then run the takeover check in the manual"}
  ]
}
```

Fields:

- `schema_version` is `1`; `project`, `release` and `scope` are non-empty text that states the actual version and scope.
- `inputs` has at least one item with `path` and `role`. Choose valid specs, code, configuration and evidence behind the delivery conclusions. When test results are reused, check the inputs involved, not only the report. It does not claim to record the whole project.
- `artifacts` has at least one item with unique `id`, `title`, `path` and `audience`. `recipient` is for the recipient of this delivery, `internal` for internal material. This is a distribution label, not access control or automatic authorization.
- `omissions` is an array, `[]` when nothing is missing. Each item has unique `id`, `title`, `reason` and `next_step`. Responsibility and time can go into the handover record and must not be invented. A missing item and a delivered file cannot share an ID.
- Paths are relative to the application root with `/`. Folders, absolute paths, `..` and symbolic links that leave the root are not allowed. The manifest cannot list itself as input or artifact. When source code is delivered as a folder, the overview points to the project or exact source package; the hash of a README does not prove complete source code.
- `snapshot` adds `sha256` and `bytes` per file and updates `prepared_at`. `check` only compares and reports files that changed.

Source data, internal cost, raw logs and authentication files do not automatically become deliverables. Check whether each listed file suits its recipients first; the script does not recognize secrets in the text or prove that permissions and licenses are right.

`snapshot` and `check` also verify that files marked `recipient` are not internal (inside an `internal/` folder, a file name ending in `internal`, `.env`, `local_settings*`, `secrets.*`) and that their text does not mention the names of such files.

## Commands

Create the snapshot after delivery documents and the validity of evidence were checked. `<SKILL_DIR>` is the folder where this skill is installed:

```sh
python3 <SKILL_DIR>/scripts/delivery_manifest.py snapshot \
  --project <application root> --manifest docs/delivery/delivery-manifest.json

python3 <SKILL_DIR>/scripts/delivery_manifest.py check \
  --project <application root> --manifest docs/delivery/delivery-manifest.json
```

`snapshot` updates the fingerprints in the given manifest and changes nothing else; on failure the original manifest stays. `check` exits with 0 on success and with 1 for missing files, changed versions or structural errors, with details; wrong arguments exit with 2.

After a file changes, handle the real effect first: a code/spec change may invalidate old acceptance evidence, so verify again or keep `stale`; a change of delivery text needs its description checked. Then update the delivery version and the manifest. A new `snapshot` alone does not make old tests valid for a new implementation.

The output always shows `behavior: not_evaluated` and `recipient_signoff: not_evaluated`. The file check may pass while items are missing, and the output keeps their number: the existing files can be verified, but the delivery is not complete. The Agent checks meaning, suitability of link targets, acceptance coverage and actual takeover against the evidence.

No copy, ZIP or runtime folder is created by default. When the user wants a package, settle source, scope and location first; relative paths are then based on the root of the package. Run the same check on the package and check the takeover entry. Deliver only necessary assets; dependency trees, caches, login state, internal material and unrelated originals must not slip in through copying a whole folder.
