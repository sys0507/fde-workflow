# Handover to Retrieval and Knowledge Modeling

## What Is Handed Over

Preprocessing unifies the carrier of evidence; modeling decides objects, relations, meaning and workload separately.

| Content | Later use | Boundary |
| --- | --- | --- |
| Data structure/dictionary | understand tables, fields, native types, declared keys and value ranges; build queryable mappings | relations the database does not declare stay unknown; equal column names are neither the same concept nor a foreign key |
| Original and structured evidence | get from a business object/property back to source and position | original and normalized values apart; use only allowed ranges with clear coverage |
| Term/rule references | form candidates for terms, rules and applicability | synonym lists and hierarchies are claims of the source, not global equivalence or approved rules |
| Optional candidate facts/relations | reviewed later with the original and business context | keep extraction/inference nature, references and gaps; not written as expert confirmation |
| Image/waveform attachments | documented relation between business objects, native assets and reports | metadata or an attachment relation is not an interpretation of a medical image or signal |
| Source and reading notes | tell modeling tools how to look up, query or fetch fragments in the allowed range | copy no credentials; do not push a whole library into prompts or a graph |
| Source roles/data split | make access to construction, validation, held-out and reference answers clear | model construction input and evaluation input are isolated physically or logically; answers must not enter the knowledge |

State for each source/object kind: access path, selected reader, usable and unusable range, how it is consumed, source role, transformations and unresolved meaning. One actual handover maintains one description, not several "unified knowledge bases".

## A Common Object Is Not the Same Business Entity

The id of an EvidenceItem identifies evidence, source.id/version the source. Business identity of patients, visits, rules or organizations needs original identifiers and checkable relations. Equal numbers in different sources, close dates or similar text are only candidates.

Unified evidence is not yet nodes and edges of a graph database, FHIR resources or the release format of an ontology framework. The next stage decides the mapping from task and business meaning and keeps the link back to evidence id and locator; the whole JSON cannot pass as a final ontology.

## With the Existing Ontology Skills

When the project uses the sibling skills build-ontology / evolve-ontology, check their [data boundary](../../build-ontology/references/ontology-layer-data-boundary.md) and [project context](../../build-ontology/references/project-context.md) for the actual mode before the handover:

- The project or ontology process selects the construction mode; the end of preprocessing does not select fixed_split or rolling_trajectory.
- builder/evolver do not read texts of reference_label, validation or heldout, or hidden feedback, to design the model. The handover list registers only necessary boundary information.
- Labels in the current example can be registered for the Evaluator but are not merged into the builder's business evidence.
- Preprocessing does not create or change .evoontology/project.json, candidate ontologies, split ratios or MCP configuration, and a local conversion does not authorize publishing knowledge.

Without these tools, follow the project's real modeling input; EvoOntology need not be installed. The general evidence contract and source isolation still apply.

## Three Views by Consumer

The same evidence can form different views. Preprocessing does not have to create all of them. When the user wants only a plan, describe structure and acceptance conditions without building indexes or databases or publishing an ontology.

| Consumer | Structure needed | Admission and limits |
| --- | --- | --- |
| Structured query/calculation | original value + explicit type/unit/time interpretation, table/field mapping, real granularity/keys, range and completeness | exact counts and missing checks need a declared set; top-k, unknown JOINs and 0 for missing cannot replace it |
| RAG | chunk/parent/section, original and index text versions, evidence_refs/locator, chunking/tokenizer/model versions, source role/purpose and quality range | current eligibility/authorization first; replay of the original, necessary context and truncation visible; not all parsed material belongs in one knowledge base |
| Ontology/semantic layer | workload, structure/term mapping, relation/constraint candidates, evidence, scope/version and open questions | fits the target schema; candidates are not published directly; neighbors in retrieval are not equivalent; instances and concepts are handled separately |

The shared list follows the project manifest or an equivalent contract: input source/version, objects/shards and digest, transformation/schema version, allowed purpose/range, role/authorization reference, coverage unit/known total, gaps/rejection reason, dependencies and how to look up. Transformation and quality records can be sidecars or linked tables; do not extend EvidenceItem's top level at will or create a second evidence identity.

## Consumers Must Not Look Only at success

| Upstream result | Correct handover |
| --- | --- |
| Parsed, purpose/permission unclear | no automatic access; limit the use and record what is missing |
| Reference rule read, not reviewed by professionals | may be viewed for research or as a candidate, not as a production rule |
| Partly parsed with clear positions/usable range | deliver only that range; judgments that need the complete document or set stay limited |
| Readable, but business identity/unit/relation unknown | the original may be viewed within authorization; aggregation, relation and professional judgment stay unknown |
| reference_label / validation / heldout | text only for the approved evaluator, not as input for an index or ontology |
| Conflict of old and new versions, or revoked/invalid | use the currently approved compatible version; existing history is no permission for current use |

Keep reason for missing, original value, normalized value and model explanation apart. A quality finding is not a business violation by itself. Clinical or other professional qualification belongs to the project's process; preprocessing cannot create expert confirmation.

## Non-Destructive Requirements for the Retrieval View

Chunk by native hierarchy/clause/paragraph/table and split further with the target tokenizer when needed; keep subject, negation, unit, header and condition. Describe added titles/headers separately as retrieval context, with text coordinates pointing to the original evidence. Summaries and translations have their own derived identity and cannot replace the original.

Fragments, parent lookups, vector/lexical indexes, caches and aggregates all inherit the current scope; expanding to a parent must not cross the permission of the fragment. Structured sources need not be vectorized row by row. The same text from several sources may be shown once, but source and business identity stay. Anything not covered or truncated must not become "does not exist".

## Fit with an Ontology and Version Expiry

With build-ontology, its Term / Mapping / Relation / Constraint / Evidence are the target schema. The project's EvidenceItem and the ontology's Evidence are not the same because the names match. Relations use only types the target system allows; similar terms, broader/narrower, equivalence and identity of individuals are kept apart, and SSSOM or arbitrary RDF fields cannot imitate that format.

Review and candidate status can be kept in an attached record. Do not add fields to a fixed target schema or put SQL templates, process steps or hidden answers into semantic free text. Without an explicit choice of RDF there is no need for SHACL/OWL runtimes.

Version source, cleaning, semantic mapping and chunking separately and record dependencies for updates and withdrawal. Restrict use of invalid data first, then clean index/cache; rolling back must not restore revoked material. Manage source content, necessary responsibility history and rebuildable derivatives by the project's lifecycle; "it can be rebuilt" is no reason to delete original business records.

For governance details read [data governance and non-destructive cleaning](data-governance.md) as needed. This file only defines the handover to consumers.
