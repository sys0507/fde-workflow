# Parsing Quality, Route Comparison and Stop Conditions

## Determine the Consumer First

Distinguish read-only preview, keeping structure, evidence with positions, table analysis, candidate facts and modeling input. Define key fields, structure and position requirements by what users really need. Without a confirmed goal offer conditional routes; do not define medical accuracy or a production SLA yourself.

Source permission, where models run, budget and target environment are filters. A failed route does not authorize external transfer, paid calls or another service.

## Representative Samples and Minimal Comparison

Sample by characteristics, not the first files in alphabetical order:
- Database: declared/undeclared keys, composite keys, source type different from business type, original/empty values.
- CSV/JSON/GZ: leading zeros, long IDs, line breaks inside quotes, nesting/arrays, missing/null, long records and compression boundaries.
- XML/XLSX/Markdown: paragraph attributes/namespaces, formulas and empty caches, merged/hidden cells, nested lists/code blocks and positions.
- PDF: text/scan/mixed, several columns, tables across pages, captions, poor or rotated pages; only when they really occur.
- Image/waveform: actual use of images, decoding/bit depth, pairing of header and data, channels/units/sample range; a metadata check is not a diagnostic validation.

Deterministic native reading is sufficient when it meets the contract; do not run several LLMs on a CSV for a ranking. For documents with uncertain quality choose two candidates with a real difference; not every framework has to be installed and run.

## Separate Quality Gates

| Item | How to observe | On failure |
| --- | --- | --- |
| Input and coverage | compare with the declared range, quantity/pages/records/channels and unknown totals; record unread, failed and partial | output the exact range and isolate what did not pass; do not delete failed objects and report complete success |
| Original values and structure | check IDs, empty values, numeric precision, heading levels, header/cell spans, XML attributes, waveform units | correct type/layout reading, keep the original unchanged, keep native results for review |
| Position replay | go from the output pointer to page/record/cell/sample range of the same version and check that it supports the text or value | mark missing or wrong positions, invent no offsets or coordinates, and block use as exact evidence |
| Common contract | run JSON Schema and per-item checks, evaluation isolation and batch identity | fix the adapter or handover data, do not change the source to suit the schema |
| Business meaning | check candidate entities/relations against original, negation, time and conditions; professional questions go to the person responsible | keep as candidate/disputed; not written into the ontology as confirmed fact |
| Running cost | record time, peak resources, output size, model/cost and configuration for the same samples and range | compare only candidates that reach the quality; mark unmeasured values as not measured |

Keep only original value, scale and meaning of confidence; scores of different models or layouts cannot decide what is "best". Lossless JSON serialization does not mean the OCR or extraction before it was right.

For governance/cleaning also check whether a transformation changed original values, identity, missing values or context and whether text/coordinates lead back to the same original; see [governance](data-governance.md). Keep quality findings apart from a consumer's acceptance, limit or rejection. With unknown totals or missing checks do not report a pass, and do not mix denominators of pages, records and objects. The project decides whether professional review is needed; not every format read becomes a complete business acceptance.

## Route Decision and Fallback

Write for each kind of input: characteristics -> main choice and reason -> when to switch -> output/positions -> verified/not verified -> limits for consumers. The winner meets the constraints and quality gates, then has lower cost/complexity. When no difference is visible, keep the main choice as to be verified; do not invent a ranking.

After a failure retry only affected parts. For text PDFs native characters can be checked, complex layouts can use a structure parser, scans an approved OCR pipeline. Record tool/version/configuration and new transfer or cost conditions for each change. Unknown is not a pass, and difficult samples do not disappear from the denominator.

## Isolation from Modeling and Formal Evaluation

Develop parsing routes with allowed construction/debugging samples. When the project defines validation or held-out sets, their answers must not be used to tune or adapt the route, and extracting reference label fields is not extraction of business facts. A modeler who has seen a result cannot use it as blind-test evidence.

Stop when current input, output contract and direct consumer passed the necessary checks. Re-check parts only when input, configuration or rules change or a concrete failure affects the result. Repeating a passed check does not replace real downstream acceptance.
