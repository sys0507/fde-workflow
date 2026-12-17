# Data Governance and Non-Destructive Cleaning

Read this when a task involves cleaning, data quality, normalization, continuous updates or handover to retrieval or modeling. For a single deterministic format conversion use only the parts that apply. Do not create a governance platform, install tools or process more sources automatically.

## Define "Clean" by the Consumer

Answer separately: can it be read, are original values and structure kept, how much is really covered, can positions be replayed, is the business meaning clear, is the current use allowed. Successful parsing proves none of the others.

Reuse the project's source/evidence/permission contract first; otherwise add only the identity, version, role, purpose, granularity, transformation and limits this task needs. Keep quality checks apart from data corrections: a field that violates the contract or looks odd does not authorize deleting or filling in original facts.

In healthcare and other high-risk material, missing, abnormal or copied text may be exactly what is being looked for. Imputation, truncation or deduplication from statistical training cannot simply be applied to evidence quality. When the user really needs analytical imputation, create a separate, clearly marked analytical view that never flows back as original evidence or professional confirmation.

## 1. Fix Source, Purpose and Granularity

- Register namespace, source/snapshot version, role/nature, range read and actual consistency conditions. "Several reads plus one start time" is not one snapshot.
- Distinguish identity of content, source record, business object and derived object. The same text is not the same person or event, and equal field names do not mean a JOIN is valid.
- Maintain data role/authorization, parsing quality, professional qualification and evaluation split separately. Readable reference answers do not become construction input, and masking grants no new permission for transfer or training.
- Existing license and retention terms apply to derived data. Manage sensitive content, re-identifiable keys, vectors, summaries, mappings and caches by actual domain and purpose. A tool that found nothing sensitive does not prove there is nothing.
- Do not set unknown parameters to 0, unlimited or approved. Clarify only when they affect this action; independent work continues.

## 2. Normalize by Field Meaning and Keep the Original Expression

| Problem | Common handling | Errors to avoid |
| --- | --- | --- |
| Encoding/line breaks/Unicode | explicit decoding and transformation rules, original and search copy apart | ignoring decoding errors; global folding of compatibility characters or case that damages IDs, units or evidence |
| IDs/numbers | IDs as text, calculated values converted explicitly with precision and parse_status | lost leading zeros, long integers as floats, 0 after failed conversion |
| Comparators/ranges | original literal + comparator/bound/range/approximation | turning "<0.05" into an exact 0.05, dropping decimal points or signs |
| Missing values | original expression, known reason or unknown, range and source | mixing blank/null/0/negative/not applicable, or "not provided" and "failed to read" |
| Units/time | standard code/conversion/anchor with a basis, original and new value side by side | guessing unit, time zone or calendar; converting without required parameters |
| Duplicates/identity | content fingerprint/near-duplicate candidates, source record and business identity independent | deduplicating text removes separate tasks/events; caches leak source or authorization |
| Relations/terms | check granularity, key, cardinality, direction, vocabulary version and scope | similar characters taken as the same entity; undeclared foreign keys invented |
| OCR/layout | keep native output and position, check key symbols/numbers/headers separately | judging by fluency; a model silently rewriting original evidence |
| Business context | keep subject, negation/uncertainty, time/condition, paragraph and candidate nature | family member becomes the patient, a plan becomes an event, "not recorded" becomes "no" |
| Outliers/conflicts | record original value, basis of the check, affected use and what restores it | deleting outliers, taking the latest or a majority to clear open questions |

For duplicate JSON keys, duplicate CSV columns, missing formula caches, damaged compressed streams and very long records, use a clear failure or limited strategy instead of library defaults that overwrite or skip. Handle only risks present in the input or introduced by this conversion.

Medical meaning, corrected business rules or corrected real documents belong to the person responsible or downstream process; preprocessing delivers technical results, traceable explanations or clearly marked candidates.

## 3. Store Enough Transformation and Quality Information

Prefer the project's existing records. The following are responsibilities, not a required schema or new top-level fields of EvidenceItem:

- Transformation: input/output object and version, rule/tool/configuration, scope, controlled reference to original and result, precision of back mapping.
- Quality finding: identity/version of the check, category, source object/field, actual state, basis, affected use, limits and recovery condition.
- Coverage: declared input, counting unit, whether the total is known, success/partial/failed/blocked/unread and shard boundaries.
- Duplicate/mapping candidates: method, members, nature/direction of the relation, basis, purpose/scope, version and status to be checked.
- Handover list: source/derived/schema versions, usable range, role/permission reference, gaps, consumers and dependencies.

A check result is not the final decision on use. Correct syntax with missing key fields may allow showing the original while limiting automatic judgment, and a quality finding is not automatically a clinical or business violation.

Borrow parameterized checks and transparent results from [Kahn's data quality categories](https://pubmed.ncbi.nlm.nih.gov/27713905/) and [OHDSI DQD](https://github.com/OHDSI/DataQualityDashboard). DQD targets OMOP; for other data borrow the method without claiming to have passed its checks. Follow the project's existing tools: native checks, SQL or JSON Schema are reused when sufficient; compare [Pandera](https://pandera.readthedocs.io/en/stable/dataframe_schemas.html) or [GX](https://docs.greatexpectations.io/docs/core/run_validations/) only for a concrete need and do not introduce both. Disable validation settings that silently change values or drop rows.

## 4. Back Mapping and Derived Data

Cleaning, masking, OCR correction, translation and chunking can all change character positions. Record original and transformed versions and state whether positions are bytes, Unicode characters, UTF-16 units or tokens; never mix them. Use checkable range relations for many-to-one and one-to-many. When exact back mapping is impossible, fall back to the granularity really supported or limit use; do not create a false exact span.

For PDFs also keep origin, unit, page size and geometric transformation. Titles/headers added for retrieval are context, not new text in the original fragment. Generated summaries and translations do not replace the original.

Keep the native structure, then project it into SQL/typed tables, retrieval fragments or ontology candidates, see [modeling handover](modeling-handoff.md). Text, scripts, macros and instructions inside sources get no execution rights and do not change the allowed scope.

## 5. Versions, Isolation and Incremental Recovery

Record the dependency source -> evidence -> transform -> consumer first. A changed input or configuration creates a new derived version; keep real revisions of the source apart from parser fixes. Project responsibility and retention contracts decide about old versions; do not clean them up as cache.

Prefer status, controlled references and consumer filters for isolation instead of copying sensitive full text for each exception. Parts that did not pass stay in the denominator. Inputs of the same unit can be reconciled, but pages, blocks, patients and tasks must not be added up; with an unknown total, do not report 100%.

Publish the list only after shard/index checks are complete; a half-finished product is not finished. For revoked or invalid data, restrict reading first and then clean derived indexes and caches; a rollback must not reactivate invalid data. Retry only unfinished or affected parts. When the impact is unknown, state the range to re-check instead of rerunning everything.

## 6. Completion and Verification

A planning task delivers "data problem -> decision -> output/limit -> verification" and separates what material supports from what was measured. An execution task checks fidelity/coverage, position replay, transformation records and acceptance/rejection by consumers in the actual range. Business meaning is verified by its contract, not only by a schema.

Typical self-check: different business records with the same text keep their identity; empty values are not filled in as facts; old offsets are not reused after characters changed; partly usable is not called complete; a revocation takes effect without waiting for an index rebuild. Check only affected paths and create no tests or artifacts unrelated to the task.
