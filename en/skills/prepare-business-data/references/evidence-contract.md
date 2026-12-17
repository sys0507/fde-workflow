# EvidenceItem and the Common Delivery Contract

## Purpose

This is the default technical envelope of this skill. It carries the project's existing meaning of identity, source, position, content type, original value, parsing process and quality status. Map an existing project contract first; this file does not change product scope, medical rules or modeling mode.

The machine structure is in [evidence-item.schema.json](evidence-item.schema.json) (JSON Schema 2020-12). [evidence-examples.jsonl](evidence-examples.jsonl) contains synthetic contract examples, not results of real parsing. Structural examples do not replace verification against real sources.

## Objects and Fields

| Field | Convention |
| --- | --- |
| schema_version | currently 1.0; incompatible changes of meaning are explicit; old objects are not migrated by changing the version number |
| id / kind | stable object identity; six content types: schema, record, table, text, image, waveform |
| source | source identity, URI, version, format, data_role, data_kind and authorized use; SHA-256 for files, snapshot/consistency conditions for databases |
| locator | position by original format; not every format is "page n"; see below |
| content | `text` for text; `value` for records with the original JSON value; `columns` for structure; `rows` or `payload_ref` for tables; `metadata` for images/waveforms. Native fields may stay, normalized values go into `normalized` with an explanation |
| native_refs | relation to original or native parser results; required for image/waveform; WFDB must lead to both header and signal |
| provenance | tool, version, run identity, necessary configuration and actual transformations; configuration without credentials |
| quality | success / partial / failed / blocked, issue codes, modeling access; partial states usable_scope |

Success only means that the declared parsing/reading range holds, not clinical correctness. A rule file that was read is not a rule that passed professional review. A waveform object with only header metadata explicitly records values_decoded=false; metadata success is not signal decoding.

## Positions

| locator.type | Required |
| --- | --- |
| database | table; records/fields with the declared non-null row_key + declared_key, or row_ordinal + query_id + snapshot inside a snapshot. Ordinals of different snapshots must not be used to merge identities |
| csv | record_number from 1 for logical records of the source file (first row included); header identity is stated separately. Physical line numbers cannot replace it when fields contain line breaks |
| json | RFC 6901 pointer; JSONL/GZ also keep the logical record_number after decompression without losing the compressed source version |
| xml | XPath with positions and necessary namespace mapping; keep mixed content and paragraph attributes |
| text | inclusive line range from 1; optional half-open character range from 0, bound to this version of the text |
| pdf | pages from 1; bbox, if any, as [x_min,y_min,x_max,y_max] with unit, origin and page size. Convert native coordinates of different parsers explicitly; do not guess |
| spreadsheet | worksheet name and A1 range; formulas, caches, merges and original cell types stay available |
| image | frame number of the original from 0; size/bit depth/color in metadata; keep the back projection after rotation or scaling |
| waveform | record, channels, sampling rate and half-open sample range; unit, gain/baseline and digital/physical mode in metadata |
| unavailable | state the reason when no reliable position exists; must not be success or go directly into usable modeling input |

The y axis and first page number differ between PDF tools. Fill bbox only when coordinates were really obtained. Page-level positions are fine but must not pass as line-level precision. Offsets in cleaned text and in the original need a mapping.

## Source Role and Modeling Access

source.data_role distinguishes business_evidence, schema_reference, rule_reference, terminology, reference_label, validation and heldout. source.data_kind distinguishes public, public de-identified, literature, synthetic, production and unknown; standardization does not change it.

quality.modeling_access is allowed, evaluator_only or restricted:
- Reference labels and validation/held-out data are only evaluator_only or restricted and never construction input.
- failed, blocked and unavailable positions are restricted.
- partial states the reason and which parts are usable; even with allowed, only the declared range may be consumed.
- allowed is a handover mark under existing authorization and data split. It grants no new access, transfer, clinical use or linking across patients.

## Files and Large Data

For actual processing, a run delivery can be kept outside the sources:
- Source list: versions/purpose/authorization, input range, success/failed/unread coverage and how to rebuild.
- evidence.jsonl, or shards by source: common envelope. Large tables and numeric arrays refer to typed artifacts through payload_ref instead of turning each row into prose.
- native/ and assets/: parser structure and derived resources that are really needed. Reference originals instead of copying a large library again.
- Items that did not pass and route evaluations: never mixed unmarked into usable results.
- Modeling handover: see [modeling-handoff.md](modeling-handoff.md).

These are responsibilities; a selection task need not create all folders. Add large derived files, models, caches and snapshots to the ignore rules first, and confirm sources, versions and rebuild path before cleaning. Keep references across files and shard ranges; success of some shards is not success of the whole library.

## Validation and Quality

validate_evidence.py checks object structure, position meaning per item, evaluation isolation and duplicate IDs within the limited batch. It needs `jsonschema` (`pip install jsonschema` in the selected Python) and stops with an error when it is missing; it installs nothing. It does not read references, prove that source.version matches the content or check whether keywords, figures or channels were recognized correctly. For several shards, check identities across shards and manifest coverage separately. Replaying positions and comparing content is a separate responsibility in [quality-gates.md](quality-gates.md).
