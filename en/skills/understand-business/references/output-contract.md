# Output Structure of the Business Understanding

This contract includes the way a later requirement playground finds material: **index -> text by topic -> stable entry -> original evidence**. The skill creates these Markdown files directly and needs neither a playground, a normalization skill nor a board script.

## Folder and Entry

The default is `docs/01_business-understanding/` relative to the target project root. A location given by the user takes precedence; update existing material with the same purpose in place. Keep it apart from originals, do not overwrite confirmed requirements and do not migrate other stage folders because numbers look alike.

```text
docs/01_business-understanding/
├── index.md
├── customer-requirements/
│   └── business-needs.md
├── business-agreements/
│   └── boundaries-and-open-rules.md
└── communication-records/
    └── fde-discussion.md
```

File names can follow the actual topic. The three kinds share one parent folder; create no empty folders or documents. The folder name "customer-requirements" does not mean the customer has confirmed the content; text and metadata must state actual source and status.

### What `index.md` Must Explain

- Business background, current stage, range and maturity of the material, for example "draft of the FDE's business understanding".
- How to read related files by question, without requiring a later Agent to read everything.
- Document list: stable ID, relative link, kind, kind of source / status, topics, questions it can answer.
- Entries and impact of points to verify, conflicts and unread material. Unread material does not count as understood. Every point to verify has a sentence that can be put to the customer.
- Later use: a requirement playground reads this index first, then the related texts, and keeps assumptions, suggestions and unconfirmed status.

The index leads the way and does not replace the texts. Do not list only titles, paths or web links without the understanding itself.

## What Each Kind of Text Contains

| Kind | Content | Distinctions to keep |
| --- | --- | --- |
| Customer requirements | background, goals of roles, current state and pain points, proposed support, expected effect, scope of discussion | customer requests with a clear source, the FDE's understanding and suggestions are marked separately |
| Business agreements | objects, rules, conditions, permissions, responsibilities, exceptions and open boundaries | existing and proposed rules apart; unknowns are not filled in |
| Communication records | key points of actual FDE questions and answers, observations, explanations, corrections, decisions and open items | clearly a discussion between the FDE and the coding Agent, not a customer or expert interview |

The requirement text explains "who has difficulty in which work -> which capability should help -> what should improve". This relation helps a later board. It does not define menus in advance and is not a formal Feature Spec.

## Metadata and Entry Positions

Texts use YAML frontmatter. The fields look like this; placeholder values are not a real delivery:

```yaml
---
id: BU-REQ-001
type: customer requirement
origin_kind: analysis
source: "source path relative to this file; or state that it comes from this FDE conversation"
source_sha256: null
source_date: null
participants: []
topics: [roles, current work, pain points, expectations]
status: draft of the FDE's understanding
---
```

- `id` is stable and unique in this material. `BU-REQ`, `BU-AGR` and `BU-INT` are suggested for the three kinds so that customer document numbers are not imitated.
- `origin_kind` is `document`, `conversation` or `analysis` and names the main source. List several sources entry by entry in the text.
- `source` links the actual file or states that it comes from a conversation. For a readable original, `source_sha256` is the real checksum from this skill's `scripts/sha256.py <file>` (standard library only, all platforms). Use `null` for conversations; never invent a path or hash. When the calculation fails, retry once at most; if it still fails, write `null` and explain the reason once under the points to verify in `index.md`.
- `source_date` is the business date stated in the record, not the file modification time; use `null` when unknown. The date of organizing can be recorded separately.
- `participants` lists known identities or names only; never invent customers, doctors or experts.
- `status` states the confirmation of the source honestly. Approval of the whole text by the FDE does not mean the customer approved each rule.

Texts use stable entry IDs and anchors:

```markdown
<a id="bu-req-001-01"></a>
## BU-REQ-001-01 Current work and difficulty

Kind: source fact / FDE statement / analysis assumption / suggestion (choose what applies). A source fact is what the source text says, including words of customer staff recorded there (name the speaker, and state when the customer has not reviewed the record). An FDE statement is what the FDE said in this conversation. Analysis assumptions and suggestions are inferences and proposals by the Agent.
**Source text and inference go on separate lines**: when an entry has both, write one line "Source fact: ... (quote and line number)" and one line "Analysis assumption: ...". An inference must not appear under "Source fact" or be upgraded with words such as "existing rule", "hard constraint" or "high confidence". "Existing rule / proposed rule" may only rest on a sentence that clearly says "this is how it is now". Text in quotation marks is verbatim; do not use them for paraphrases. Write line numbers as "line 12" or "lines 12-14" and check them with `scripts/check_citations.py` before delivery. Words from the conversation (FDE statements) and line numbers of an original **do not share a line**, or the script will treat them as a quotation of the original.
Evidence: actual file and section, data record position, or the concrete question and answer in this discussion.
Confirmation status: only "not reviewed by the customer", "to be confirmed" or "confirmed (with the basis)". When the source is a record the customer has not reviewed, always write "not reviewed by the customer"; one line must not contain both "confirmed" and "not reviewed". Every entry has this line. Entries with both source text and inference have the kind "mixed". An "FDE statement" records only the FDE's words on one question and is not extended to things they were not asked about.

Write the business understanding, reasons and conditions here.
```

This explains the format; do not create empty entries. Keep the meaning of numbers, conditions, negations and responsibilities in the material. Judgments the source cannot prove stay assumptions. Mark a summary of questions and answers as a summary, not as verbatim words.

## Recording Data Observations

Original databases, JSONL files, spreadsheets and images stay where they are. Put observations relevant to the business into the communication record with file, table or worksheet, field, record ID, range read and available version; do not copy the original data.

Quantities in tabular data come from `profile_table.py` (rows, empty values, value variants, rows with personal data); state file and time of the statistics. For personal data give only the number of rows, no content. When data must leave the company, "is external transfer allowed" and "how is personal data handled before it" are two separate points to confirm.

A summary says only what the samples really support. State the range when not everything was checked; do not claim statistical coverage from a few samples. Record observation, business explanation and relations to verify separately.

## Minimal Addition to the Project Entry

After creating the material, add the actual index link, purpose and status to the target project's `AGENTS.md`, for example:

> Business understanding: `docs/01_business-understanding/index.md`. This is the FDE's understanding and not confirmed by the customer; customer originals are in `Raw/` (read-only). For a later playground or to check the understanding, read related texts through the index and keep points to be confirmed.

To an existing `AGENTS.md`, especially one with the workspace routing block, append only this line without changing or reordering anything; create the file only when there is none. Check that the `CLAUDE.md` next to it contains `@AGENTS.md`, and create it or append the line when missing.

Paths in the actual file should be clickable and relative to the project root. Keep existing entries for customer material, confirmed requirements and prototypes; an exploration draft does not replace an existing basis. Do not write global instructions.

## Completion and Handover

Run `scripts/check_citations.py --source <original> <output folder>` and correct the reported problems. Check that the index leads to the texts and the texts to their sources, that IDs and anchors match, that facts, assumptions, suggestions and confirmation status are not mixed, and that no customer interviews or business rules were invented.

Deliver the index, number and kinds of texts, important points to verify, and which entry a later playground should read. HTML and `board-data.json` belong to the later board workflow, not to this skill. Material generated once does not mean people have approved the understanding.
