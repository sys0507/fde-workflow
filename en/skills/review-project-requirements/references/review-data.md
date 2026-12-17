# Detailed Review Data and Interaction

Use this procedure only when the user clearly asks for source tracing, browsing relations, comments or export. "Create a board from documents" follows the three-column procedure in `SKILL.md` without these interaction requirements.

This file defines the input of the HTML generator. Field names are a technical interface; field values use the project's language. Each project maintains exactly one `review-data.json`.

## Data Structure

- `schema_version`: currently `1`.
- `project`: `id` is a stable project ID; `title`, `subtitle`, `summary` and `scope` are descriptions with a source; `as_of` is the date of the material; `review_note` explains what people must confirm.
- `sources`: explicitly listed normalized documents with `id`, `path` relative to this JSON and `sha256` of the current Markdown content. A whole original delivery folder is not an input.
- `items`: list of review items, format below.
- `relationships`: explicit relations between requirements and other items, see "Relations".

| Field | Meaning |
| --- | --- |
| `id` | stable unique item ID in the panel; not a new business number |
| `category` | `requirements` customer requirements, `agreements` business agreements, `communications` communication progress, `materials` state of material, `questions` points to confirm |
| `title` / `summary` | name and short summary |
| `origin` | `Stated in source`, `Summarized from records` or `Suggested, pending confirmation` |
| `fields` | some `{label, value}` pairs chosen by the nature of the item; no template to fill |
| `references` | array of source entry IDs such as `REQ-001-02`; they must exist |
| `date` | optional; day of the communication or a clearly marked later date, not the file modification time |

Normalized Markdown uses `id`, `type` and `source_date` in YAML frontmatter and the first level-one heading; entry headings are `## stable-ID title`. The generator accepts these simple scalars and is no general YAML converter.

## Content

- **Customer requirements**: show the request, planned capability, completion standard, scope and related agreements. Clear original words can be quoted; functions condensed from several paragraphs are marked as summarized, suggestions as pending confirmation. Without metrics show "to be quantified"; never enter invented accuracy, response time or progress.
- **Business agreements**: keep objects, conditions, approval responsibility, exceptions and validity. Quotes and estimated times from one case are not general rules.
- **Communication progress**: separate items by original interview time and later additions, with content, clear consensus or opinions of roles, and what must still be checked. "There is a record" does not mean "everything is aligned". Without a next meeting, do not add a date.
- **State of material**: describe only systems, kinds of material, distribution, update rhythm and gaps mentioned in requirements and interviews, and say that this is what the records state. Creating this panel is no reason for a data inventory or connecting to systems.
- **Points to confirm**: state the question, what the confirmation is for and whether the source names an owner. A suggestion whom to ask must be marked as suggestion; do not assign tasks automatically.

Several features may reference the same agreement without copying it. The sources decide how much material and communication there is.

## Relations

Each relation has:

| Field | Meaning |
| --- | --- |
| `requirement` | start; ID of an item in category `requirements` |
| `target` | end; ID of an existing agreement, communication, material or question |
| `reason` | why it relates to this requirement, especially which behavior or condition an agreement limits |
| `references` | source entries that support the relation, covering evidence of both ends |

Judge relations by business meaning. Sharing a file, a general paragraph or similar words does not prove a relation. Do not connect all agreements to all requirements, and do not infer from one interview that everything was aligned.

The files of a requirement are collected from its direct sources and the evidence of explicit relations, shown with their real names and the entries related to this requirement. Shared files or agreements can lead back to several requirements. Missing relations are marked as to be established, not interpreted as "no constraint".

The relation view keeps the current requirement as context. After opening a related agreement, communication or source, the user can return to it; it switches only when another requirement is chosen. The category list remains as another way to browse and also leads back to the relation page.

## Review Results

The page records `status`, `comment` and `updated_at` per item together with project and material version. These are human review comments. They must not change the original `origin` or turn "not approved" in the source into "approved".

The exported Markdown is for people or for an Agent to revise. The JSON keeps project, version, item ID, files, related requirement, agreements and reasons, review status, comment and time. Only actual comments and their context are included. Copied revision comments state goal, evidence and comment and do not execute business actions.

`revision` is calculated from sources and review items, `relationship_revision` from relations. Changing only relations or layout does not clear comments on existing items, and confirming an old item does not confirm a new relation.

Local storage in the browser is for one person. The page can be shared over HTTP, but results of different people are not merged automatically. Shared storage needs a separate design; do not claim that a static HTML page supports collaboration.

## Generate and Check

A new detailed review panel goes into the stage 02 folder as a separate `review.html` and does not overwrite the board `index.html`. Existing projects keep their actual review entry; the example below is no reason to move old pages.

```bash
python3 .agents/skills/review-project-requirements/scripts/build_panel.py \
  --input docs/02_requirement-playground/review-data.json \
  --output docs/02_requirement-playground/review.html
```

When sources change, review content and relations first, then update the data. Open the page and check relations between requirements, files and agreements, viewing in context and going back, plus search, categories, saving and export. Remove test comments afterwards. Existing review entries, data and comments are not deleted because the default board changed.
