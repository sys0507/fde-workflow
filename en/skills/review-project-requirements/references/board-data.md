# Data Format of the Three-Column Board

`board-data.json` holds the business content and its sources, `assets/board.html` and `assets/board-row.html` the approved light three-column layout. The default output has reading controls, shows no source list and contains neither comments nor copied prompts. The material decides the number of rows, and long content makes cards taller.

## Project and Rows

- `schema_version`: currently `1`.
- `reading_controls`: optional boolean, default `true`. Offers standard / larger / large text, spacious / compact and reset. Set `false` when the user wants a static version.
- `project.title`: customer or project name in the top line.
- `project.badge`: optional short scope label, default "Scope", for example "F01" or "Phase 1".
- `project.scope`: short scope of this round below the title.
- `project.boundary`: main business boundary to keep, shown in the footer.
- `project.effect_note`: confirmation status of the effects. Separate expected from verified results and enter no invented numbers.
- `rows`: rows in business reading order with the following fields.

| Field | Purpose |
| --- | --- |
| `id` | unique, stable row ID for maintenance; not shown as a business number |
| `pain.title` / `pain.description` | the difficulty and how it shows; not a technical solution |
| `feature.title` / `feature.actions` | name of the planned feature and a short list of actions, usually one to three |
| `effect.title` / `effect.description` | expected business result and explanation; does not repeat the feature or assume it exists |
| `references` | source positions of the row, each with `source` and `location` |

One row is one clear relation "pain point - feature - effect". When a pain point needs several independent features, use several rows with the same pain point name. When one feature serves several pain points, describe its effect on each. Do not merge unrelated problems to save rows.

The template creates row numbers, colors and icons in reading order; they carry no business status. Customer content never goes into images or templates, and no row has to be invented to match an icon.

## Sources

`sources` lists only documents that were really used:

- `id`: unique source ID inside the data.
- `path`: path relative to `board-data.json`.
- `sha256`: SHA-256 of the current file content.

`references[].source` is a source ID and `location` a real entry ID, section, page or paragraph. Reuse normalized IDs when they exist; "see document" is not enough. A document that was not normalized can be a source too, but its content must have been read.

The generator checks that files exist, content is unchanged and source IDs are valid. It does not judge whether a position is right or supports a conclusion; that is done while extracting the content. Never just refresh a checksum to make the script pass.

## Minimal Example

Only the structure is shown. Replace content, paths, positions and checksum; it is neither fact nor runnable input:

```json
{
  "schema_version": 1,
  "project": {
    "title": "Sample Project - Requirements",
    "scope": "Scope of this discussion",
    "boundary": "Business decisions are confirmed by the person responsible.",
    "effect_note": "These are expected effects; metrics follow after the current state was verified."
  },
  "sources": [
    {"id": "SOURCE-01", "path": "../requirements.md", "sha256": "enter the real 64-character SHA-256"}
  ],
  "rows": [
    {
      "id": "pain-1",
      "pain": {"title": "Work was handed over, but nobody knows the result", "description": "It is unclear whether somebody took it on and what is blocking it."},
      "feature": {"title": "Task progress tracking", "actions": ["Record owner, acceptance, current progress and result."]},
      "effect": {"title": "Open work has an owner and visible progress.", "description": "Fewer items are forgotten, and notified is told apart from completed."},
      "references": [{"source": "SOURCE-01", "location": "actual section or entry in the requirement document"}]
    }
  ]
}
```

The command is in `SKILL.md`. HTML and data share a folder. The generated HTML opens offline; source paths and checksums are used only for checks during generation and are not embedded as a browsing feature.
