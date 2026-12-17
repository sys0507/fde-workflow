---
name: review-project-requirements
description: "Fill the approved light three-column HTML board template from customer requirements, business agreements and communication documents, linking customer pain point, matching feature and expected effect row by row, with built-in reading controls. For working through requirements from documents, not for analyzing raw business data."
---

# Board of Pain Points and Features

Use this skill for requests such as "create a board from these documents", "work out the customer's pain points and the features we need" or "explain what effect the features have". By default it fills the approved light three-column template so that people directly read **customer pain point -> matching feature -> expected effect**. All relations are visible at once, without switching views or opening details.

This is stage **02 requirement board** on the way from requirement to prototype. It reads the requirement material of stage 01 or documents named by the user and gives pain points, planned features and expected effects to the prototype design. It creates neither the design record of stage 03 nor the front-end project of stage 04, and the content of the board is not automatically confirmed by the customer.

The board explains which problems to solve. It does not decide menus, pages and steps of the future system. A later prototype arranges future usage scenarios with the presentation the user wants; do not turn every row into a back-office module or use the board layout as the UI template of a business system.

## Extract the Business Content First

1. **Read the documents**: the material named by the user applies. With a normalized index, locate entries there first; the default entry is `docs/01_normalize-project-requirements/index.md`. Without an index read the documents directly; normalization need not run first. Customer requirements state requests, communication records add actual difficulties, and business agreements limit when features apply.
2. **List pain points first**: write the concrete difficulty the customer has now and its effect, for example "work was handed over but nobody knows the result". A pain point needs evidence in a document. Do not write feature names, technology or personal ideas as pain points.
3. **Link features and effects**: for each pain point state which feature comes next, its main actions and the business result it should improve. A feature answers "what does the system do", an effect "what can the customer see, judge or complete because of it". One row expresses one clear relation. Let the content decide the number of rows; do not aim for five or force a strict one-to-one relation.
4. **Check the wording**: never invent accuracy, response time, savings, dates or owners the source does not state. Suggestions, unconfirmed conditions and expected effects are not approved decisions or achieved results. Put business boundaries that affect a feature briefly into the row or the footer.

## Default Page and Generation

- Read the [three-column template](assets/board.html) and the [board data format](references/board-data.md) first and fill the template. The default layout has a warm white background, three columns in red, green and blue, rounded cards, numbers and icons, a glass card and a plant at the top. The left column lists pain points, the middle one planned features, the right one expected effects.
- Keep the title area, scope label, reading settings, column heads and row relations. Business content goes into the data and reuses the [row template](assets/board-row.html) and [illustrations](assets/illustrations/) (general illustrations without brand marks). The template is not just inspiration for a redesign. When the customer or project has registered visual rules in the project `AGENTS.md`, adjust colors and decoration to them. Desktop shows three columns; narrow screens show each group of pain point, feature and effect from top to bottom.
- **What may change with the content**: customer name, scope label, number of rows, number of actions, and card height and line breaks needed for the text. The number of rows is not fixed; do not cut long text or omit business boundaries to fit the layout. Change styles only when the user has new visual requirements.
- Controls for font size, line spacing and whitespace with a reset button are included by default through the [reading controls](assets/reading-controls.html). `reading_controls` missing or `true` enables them; set `false` when the user wants a static version.
- By default there is no file list, source graph, comments, review status, filter, view switch, export or "copy prompt". Do not bring them in because another template has them; add them only when the user clearly needs them.
- Source files, entries and page numbers stay in the project data for checks during generation. The page shows no technical IDs or source navigation. A feature "look up material" that the customer will use is different from a file browser in the board itself.
- Write `board-data.json` in the data format. Customer name, pain points, business rules and source paths belong to project data and must not be fixed in the skill, script or template.
- New boards always use `docs/02_requirement-playground/board-data.json` and `index.html` relative to the product project root (relative to the workspace root while the project does not exist yet, moved in later; see the common conventions of `fde-workflow`). Update a page the user has approved or a clear project entry in place; do not create another page with the same purpose because of the numbering convention. When the user asks for a move, synchronize source paths, page entry and project instructions and do not leave two current versions.

Command for a new board. `<SKILL_DIR>` is the folder of the `SKILL.md` that was actually loaded (usually `.agents/skills/review-project-requirements` for Codex, `.claude/skills/review-project-requirements` for Claude Code). Run it in the product project root and use the actual path of an existing page; on Windows replace `python3` with `py -3` or `python`:

```bash
python3 "<SKILL_DIR>/scripts/build_board.py" \
  --input docs/02_requirement-playground/board-data.json \
  --output docs/02_requirement-playground/index.html
```

The script reads only sources listed in the data, checks their checksums and fills the template. It does not understand documents: the Agent must decide the content, whether relations hold and where sources are. When a source changes, review the content first, then update the checksum. The HTML can be regenerated from project data and template; do not edit only the HTML, or the next run will lose the change. Icons and plant are general decoration and are embedded, so the output needs no external resources.

## Verify and Deliver

- Check whether the three parts of each row match: the feature addresses the pain point, the effect describes a business improvement and does not just repeat the feature name, sources support key judgments and unknowns stay visible.
- Generate the page with the script and check the number of rows, complete text and boundaries, and that embedded images, CSS and JS work offline. Check reading controls and reset.
- Compare title area, column hierarchy, colors, whitespace and narrow-screen reading with the template in the way this session allows. When browser checks are allowed, prefer the built-in browser of the host or a configured browser tool. When the user wants to look themselves or forbids automation, deliver the preview and say that no automatic visual check was done; do not work around the limit. Start a local static server when an online preview is needed.
- Give the page entry and necessary notes on open points. A generated board does not mean the features exist. Keep original documents and unrelated skills and do not change business confirmation status.

## When the User Clearly Needs a Detailed Review

Only when the user asks for detailed review features such as source tracing, relations between requirements and agreements, comments or export, read [detailed review data and interaction](references/review-data.md) and use the existing `scripts/build_panel.py` and `assets/panel.html`. They remain available but are not the default for "create a board".

The six general templates of `playground` stay separate. When `playground` hands over to this procedure, the three-column template and generator of this skill apply, without the prompt output, presets or review workflow of a general playground.
