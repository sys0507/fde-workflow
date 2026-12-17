# Folders and Output from Requirement to Prototype

This process helps both sides discuss future use with a direct, clickable presentation. 03 records overall system design, representative scenarios and presentation intent; 04 provides the demo from the same design. Complete folders do not mean a complete product and need not be filled to the depth of a complete system.

## Roots and Names

The **document root** is the parent of the `docs/` that holds stages 01-04. With a product project it is that project's root (next to `PRD.md` and `specs/` in the same `docs/`). Early exploration without a project may use the workspace root and move everything in later with updated links (see the common conventions of `fde-workflow`). The **prototype source root** is `docs/04_frontend-prototype/` under the document root, with HTML, CSS and JavaScript directly inside; with a framework it is the project root too. Do not mix the two; the design record always stays in folder 03 of the same document root. Skills are installed in `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code) of the workspace root, which need not be the document root.

New projects use a two-digit stage number, an underscore and a fixed name. These names are the default and are not translated or changed each time. Paths named by the user and valid project conventions take precedence.

```text
document root/ (usually the product project root)
├── AGENTS.md  CLAUDE.md
├── ../Raw/                               # originals in the workspace root, existing location, unchanged
└── docs/
    ├── 01_normalize-project-requirements/
    │   ├── index.md
    │   ├── customer-requirements/
    │   ├── business-agreements/
    │   └── communication-records/
    ├── 02_requirement-playground/
    │   ├── board-data.json
    │   └── index.html
    ├── 03_prototype-design/
    │   ├── design.md
    │   └── verification.md
    └── 04_frontend-prototype/
        ├── README.md
        ├── index.html
        ├── <business page>.html         # named by responsibility; not needed for a single page
        └── assets/
            ├── styles.css              # shared visual styles
            ├── app.js                  # necessary interaction, split by page when complex
            └── mock-data.js            # simulated data in one place
```

This lists output by stage, not folders to create at initialization. Create files only when a stage is actually executed, without empty shells, placeholder documents or a second current version. Page names in 04 follow the scenario; the figure is no fixed template. Add `package.json`, lockfile, `src/` and configuration only when npm, a build tool or framework is really used. `04_frontend-prototype/` holds the prototype directly, without another `OrderFulfillmentPrototype/` inside and without a second project for the same purpose elsewhere. The business name appears in page titles, README and project metadata, not in the stage folder.

## What Each Stage Is Responsible For

| Stage | Skill | Input and output | Boundary |
| --- | --- | --- | --- |
| 01 requirement material | `normalize-project-requirements` | organizes three kinds of material from the user's source with an index | source and confirmation status can be traced; no invented business conclusions |
| 02 requirement board | `review-project-requirements` | reads 01 or given documents and creates the board of pain points, features and effects | features are expressed clearly; neither approved by the customer nor implemented |
| 03 prototype design | `build-frontend-prototype` | organizes requirements, business objects, relations and shared states, defines page space, lists, scrolling and continuity, then details scenarios | core requirements have a place and the design guides actual use; no UI design or architecture has to exist |
| 04 clickable presentation | `build-frontend-prototype` | presents the design of 03 with consistent simulated content and working paths for browsing, handling and returning, reviewed on actual pages | pages support the work of this round and related functions express the business result together; no complete engine or production functions |

Existing requirement material is enough to call the prototype skill. Without standardized output of 01 or 02 refer to the user's files directly; do not call earlier skills just to complete folders. The numbers are an order of responsibility, not extra approvals or dependencies.

## Files in 03 and 04

- `03_prototype-design/design.md`: goal of the discussion, requirements, business objects, cooperation of functions, shared states and results, then scenarios, page space and interaction, number of records and browsing, scrolling and return context, simulation and open points, with the path of the one project. The relation is for design and review, not for business pages. Update it with actual customer feedback.
- `03_prototype-design/verification.md`: short record of how core requirements appear, cooperation and consistency of information, business results of scenarios, applicable observations on list browsing, comparison, return and continuity, necessary checks and unverified items. It is no complete system test report; write no "passed" for what was not looked at or run.
- `04_frontend-prototype/README.md`: start command, folder, order of the demo, points to discuss, simulated content and reset; links to `../03_prototype-design/design.md`.
- `04_frontend-prototype/index.html`: default entry. Other HTML pages are organized by responsibility, not one set per scenario, and connected with relative links; dialogs and local feedback need no separate page.
- `04_frontend-prototype/assets/`: shared CSS, necessary JavaScript, simulated data and resources actually used, so pages do not get inconsistent styles and content.
- Optional tool configuration: created only for actual dependencies. With a framework keep its source structure and lockfile and put simulated data into `src/mocks/` or an equivalent place; do not force routing, state library, charts or a back-end folder.
- `node_modules/`, `dist/`, browser profiles and screenshots that can be created again follow the ignore rules and are no versioned deliverables.

`design.md` links `../04_frontend-prototype/README.md` relatively so that documents and project lead to each other. When only designing, record the planned path without a dead link and add the link after implementation.

## Calls and Iterations

- **Only organize requirements**: run 01 without creating board and code.
- **Only create the board**: run 02 on existing requirements.
- **Only design the prototype**: create or update `design.md` in 03 without a 04 project or review record.
- **Create a prototype for discussion**: form the overall design in 03 and detail scenarios, build one clickable presentation in 04, then write the review of the overall experience and necessary checks into 03. No core requirement may be missing; record what stays out, and do not extend into complete development.
- **Iterate on feedback**: update the same design and project, verify only affected paths and create no `v2`, `new` or dated projects.

## Existing Projects and Old Paths

Locate the valid requirement index, board, design record and project first. Entries the project has settled stay valid; record how they match stages 01-04 and do not create the same content again because of the default path. For an old `docs/prototype/` or a project in the root, keep it when only an iteration is requested and write the actual path into the design record.

When the user asks for a migration, check existing files, entries, relative references and how it runs first, then move the original output and synchronize project `AGENTS.md`, README, source paths and affected commands. Keep business content and user changes, do not copy the project instead of migrating, and do not move folders with another purpose but the same number. Explain real conflicts that cannot be merged safely to the user.
