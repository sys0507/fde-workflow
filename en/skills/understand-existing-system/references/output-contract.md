# Output Contract for Existing-System Material

## One Entry

Identify the actual source project, the outer workspace and existing business or architecture material first. Keep an existing entry with the same purpose; otherwise create the material in `docs/existing-system/` of the product project. A location given by the user takes precedence, and the folder does not decide the confirmation status.

Minimal structure:

```text
docs/existing-system/
├── index.md
└── <current business topic>.md
```

Topic files are named by content and may contain the functions, flows, terms and implementation of one business. Split when content grows and keep stable entries in the index. Existing architecture, interface, data dictionary and glossary documents can be referenced directly; a new set of files with the same names is not required.

This folder describes the current system. New requirements, future architecture and Feature plans stay in the existing development documents. New intentions from discussions are kept only with source and handover note; goals not yet implemented are not written as the current state.

## Required Content of index.md

- **Project and scope**: which source project, which business topics or modules are covered, and what this round did not cover.
- **How to read**: locate the text by question, then read code or originals as needed; do not require reading the whole library.
- **Topic list**: link, topic, related business/modules, questions it can answer, important unknowns or conflicts.
- **Evidence range**: source version or workspace state actually viewed, versions of material, existing run evidence. State clearly when the deployed version was not verified.
- **Open points**: questions that affect understanding and the text they belong to. The index only leads the way; it does not copy all questions and conclusions.

With Git, record the current commit and uncommitted changes related to the topic; a commit alone does not describe a workspace with uncommitted changes. Without Git, record actual paths, versions and date; do not invent a version or back up the whole source code for documentation.

## Business Topic Texts

Explain these relations according to actual content; sections may be combined:

| Content | What to explain |
|---|---|
| Business and function | who uses it in which situation, what the system helps to complete, entry and result |
| Flow and agreements | main steps, objects and states, key conditions, failure or alternative paths; source and conditions of business agreements |
| Implementation | which modules, interfaces, tasks and data complete the business; real front-end, back-end and module folders involved; where key entries and dependencies are |
| Terms and design reasons | meaning of concepts in this business and important existing design choices with a documented reason |
| Differences and unknowns | conflicts between documents, code and conversations, and meanings, responsibilities or reasons not yet confirmed |

Do not invent roles, rules, performance figures or past decisions to fill the structure, and do not add exceptions and scenarios that never appeared as business facts. Mention only names and purpose of necessary configuration items; never store credential values.

Important judgments must be traceable, in prose or a light table:

- Current judgment and conditions.
- Source location: document section, code path and symbol/interface, conversation entry or available run record.
- Kind of evidence: static reading of code, observation of a real run, documented source, statement by a person, or inference to be verified.
- Confirmation status and limits: who confirmed what, what is supported only by code, what is still unclear.

Entries that other documents reference may use descriptive anchors such as `current-query-flow` or `stock-condition`. Keep existing anchors and do not apply the REQ, PSC or Feature IDs of new requirements by default.

### Judgments That Must Not Be Mixed

| What the material supports | What cannot be concluded directly |
|---|---|
| The source code applies a filter | The customer wants to keep this filter forever |
| A test contains an assertion | The test was run, or the business confirmed the assertion |
| The FDE approved the draft | The customer or original maintainer confirmed each business rule |
| A document gives a design reason | The current implementation still follows it, or it applies to all modules |
| One run showed a result | It holds for all data, environments and high concurrency |

For conflicts, record "which sources disagree, what it affects, what must be verified" first. Do not correct a document to the latest statement before checking the evidence.

## On-Demand Entry in AGENTS.md

Write index and texts with real, accessible content first, then update the project `AGENTS.md` that applies to the target project. Adjust an existing entry locally and keep existing rules and other entries.

The following text can be adapted to the actual path, which must be relative to that AGENTS file and readable:

> Reference material about the existing system: [existing-system index](docs/existing-system/index.md).
> When discussing new requirements, designing solutions or changing code and a judgment depends on the existing business and implementation, read the related topic through the index first and check the source code and original material when necessary. Do not read everything by default.
> In architecture or implementation plans use verified real source paths and correct folder descriptions such as `frontend/` and `backend/` from templates that do not apply. Keep the document structure and do not move source code because of sample folders.
> Keep the kind of evidence, version and unconfirmed status. The current-state description explains the present implementation, while new requirements and specs define target behavior; when they differ, check the evidence and do not treat the old implementation as a requirement.
> After related code or business agreements change, update the affected description and index. Daily lookups read the material directly and do not repeat the whole mapping.

This is a reading convention of the project, not a new requirement standard. It does not require other skills, hooks or automatic code execution. When the material is elsewhere, use the real link first and keep no inaccessible sample path.

## Updates and Handover

Keep exactly one current-state description. When the implementation changes, update the paragraph, basis and version. Past decisions that must be kept still point to the original record or version history; do not create dated copies as the current entry.

On delivery, state coverage, a clickable index and important unknowns. A later Agent should be able to get from a question to the topic, from the topic to related code or originals, and to distinguish current facts from unconfirmed explanations. A complete PRD, Spec, architecture or acceptance project is not needed to deliver this material.
