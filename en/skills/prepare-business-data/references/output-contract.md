# Output and Verification

Choose output by purpose; not every run creates a complete folder tree. A selection report is usually given in the conversation. When saved, maintain one document with input, environment, constraints, route, dependencies/cost, output and verification.

## Data and Sources

- Originals stay where they are and are the evidence; parsed and cleaned results are derivatives that can be regenerated.
- For PDF/Office keep structure JSON, reading Markdown, tables and images as needed. Complex merged cells need more than a flattened CSV; images stay linked to page and caption.
- For CSV/TSV/JSON keep record positions and original values and record normalized fields and conversion rules separately; do not force everything into Markdown.
- For Markdown/TXT keep headings, paragraphs, and line numbers or offset mappings. After cleaning changes character positions, old offsets cannot locate new text.
- Candidate facts link source text and position and separate extracted value, normalized value, suggested interpretation and confirmed fact. List extractions without a position separately; neither drop them silently nor count them as proven.

Keep applicable metadata by format: source file ID/path and content hash, page/bounding box, worksheet/cell, logical record number/field, line or character range, parser/model version and configuration, cleaning rules and error marks. Mark missing coordinates or confidence as missing, do not invent them, and do not rank confidence of different tools directly.

## Semantic Boundaries

- Keep IDs as text to avoid losing leading zeros and long-integer precision. Convert amounts, units and times by explicit rules and keep the original; do not guess unknown time zones.
- Handle blank, zero, no, unknown and not applicable separately; whether `NA` is empty depends on the field.
- Hashes can point out duplicate files; different formats of the same data are only related candidates and are not deduplicated, overwritten or merged automatically.
- Similar names create only alias or same-entity candidates. Equal field names in different systems, different numbers or customers with the same name are not automatically the same.
- Record evidence and impact of contradictions, missing values and failed recognition. Outliers are not deleted by default, and cleaning does not rewrite facts.

## Verification and Storage

Choose representative samples that test this problem; no fixed page count is required. Check key IDs, quantities and amounts; headers, rows/columns, merged cells and continuation across pages; image/caption relations; reading order and source positions. Record actual time, hardware/model and number of calls, and separate measured, estimated and unknown cost.

Pass conditions depend on the purpose. Table conversion is checked for record coverage and rule violations. Without ground truth no accuracy is reported, and a passing sample does not mean everything passes. Keep reason and next step for failed files and do not mix them into success statistics.

Before execution state source, output location, expected lifetime and how to rebuild, so output does not enter the input scan again. Large models, images, caches and report snapshots do not go into normal Git. Reuse the existing environment instead of copying a runtime for each selection. On delivery report new large files and when they can be cleaned up.
