# Format of Background Material

This format is a project convention of this skill for searchable, traceable material, not a document standard required by a platform. Keep a single text in the project's language; technical identifiers and original file names stay as they are.

## Organizing the Output

- Customer requirements, business agreements and communication records go into `docs/01_normalize-project-requirements/` by default. Another name given by the user applies; the three kinds still share one parent folder and are not mixed with documents of later stages.
- Each source document in scope has one normalized Markdown file in the matching sub-folder. Create no empty folder for a kind without sources. When the originals are not sorted, sort the output by kind without moving the sources.
- `index.md` is the entry with short instructions, the document list and any unconfirmed, conflicting or unprocessed items.
- Write business facts, agreements, reasons and conditions that were read into the normalized text. Links to originals are for tracing; a title or URL does not replace content. Material with only a link and no text is marked as not read and not counted as organized.
- For images, audio, video and spreadsheets that requirements refer to, keep the source link and what the original says about them. Do not create documents for attachments, read their business data, interpret media or write a functional Spec in advance. A scanned requirement or communication record is requirement material itself; judge by content, not by file extension.

Default structure:

```text
docs/
└── 01_normalize-project-requirements/
    ├── index.md
    ├── customer-requirements/
    ├── business-agreements/
    └── communication-records/
```

When the folder is renamed or moved, synchronize the project `AGENTS.md` and links and keep document IDs and anchors.

## Document Metadata

Use YAML frontmatter. The placeholders only explain the fields; fill in real values with evidence.

```yaml
---
id: REQ-001
type: customer requirement
source: "path of the original relative to this document"
source_sha256: "SHA-256 of the original file"
source_date: "date stated in the original; null when there is none"
participants: ["people named in the original; empty list when unknown"]
topics: ["a few topic words that help to find it"]
status: "as stated by the source or confirmed by the user; 'not marked' when unknown"
---
```

- `type` is one of `customer requirement`, `business agreement` or `communication record`; the review panel counts documents by these values.
- Reuse stable IDs from the source first; otherwise assign short IDs and keep them in later updates.
- `source_date` is the date of the record, not the file modification time. When dates contradict each other, keep the original value and mark the problem.
- A document accepted as project material does not mean each business item in it was approved. Keep states such as to be confirmed, not released or applied for.
- `source_sha256` detects later changes of the source; it does not mean the material passed business acceptance.
- Links in the output are relative; handle spaces in paths according to Markdown rules.

## Text and Entries

Start with one sentence on the topic and a link to the original. Then divide by business meaning and keep original questions and answers, conditions and disagreements. Each section has a stable ID such as `REQ-001-01`; add the matching lower-case HTML anchor when other documents link to it.

```markdown
<a id="req-001-01"></a>
## REQ-001-01 Business problem

Source position: lines 8-12 of the original.

Faithfully organized content...
```

Choose positions by file type: line numbers, PDF pages, worksheet and cell, interview section, time range in audio or video. Write only positions you really read. When no exact position is available, use a section or record ID; never invent page or line numbers.

Organize by kind without changing it:

- Customer requests: current state, pain points, expectations, scope, direction of acceptance and points to confirm.
- Business agreements: objects, conditions, rules, permissions and exceptions that clearly exist.
- Communication records: time, participants, questions and answers, clear decisions and unfinished items. Personal opinions keep their owner and do not become joint decisions.
- Past decisions: choice, reason, premise and later replacement; mark something as replaced only when the source says so.

Do not force every document to fill every section, and create no empty templates. Problems found while organizing are marked separately as "organizer's finding" and never mixed into the source text.

## Index Content

Each entry has at least document ID, link, kind, topics and questions it can answer. The index gives leads and does not replace evidence in the text.

Begin with the source range of this requirement material. Every requirement document in scope must be accounted for: organized documents are listed, others appear with reason and path; none is skipped silently because of its format. Other business files in the source folder are not part of this list. Attachments mentioned in the text keep their link and are not counted as organized requirement documents.

The end of the index may briefly record problems really found, such as conflicting times, acceptance directions without numbers or missing attachments. Do not invent risks to fill the list.

## Checking

Compare each document with its source, especially quantities, amounts, times, scope, negations, approval responsibility and unconfirmed items. When the source gives no priority, do not resolve conflicts by file date.

Check local links and anchors and make sure a later discussion can get from a reference back to the original. When an original changes, update the normalized version, source position and index so that no two contradicting current versions remain.
