---
name: build-fde-project
description: Use when an empty folder or a new project without real source code is about to start. Sets up Raw/, the workspace entry and the product project skeleton (including AGENTS.md / CLAUDE.md), then moves on to the PRD, specs, Features and implementation as authorized. For projects that already have source code use maintain-project.
---

# Build and Deliver an FDE Project

Set up the standard skeleton, the product contract and the Feature specs before the first product code, then go on to implement the Features the user has authorized. Initialized documents are not a sign of completion.

Folder layout, platform differences and the ID chain are described in the [common conventions](../fde-workflow/references/conventions.md) of the sibling skill `fde-workflow`. If that file is missing, this document is sufficient.

## When to Use This Skill

"Target" below means the product project folder where development actually happens. Customer originals, documents or skills in the outer workspace do not prevent you from creating a separate product project in it.

- The target has no real product source code and the user wants to start files or development from zero: use this skill.
- The target already has runnable source code, a manifest, pages, APIs or historical data: handle the iteration in the same project with `maintain-project`; do not initialize again. For an unfamiliar system, map the current state with `understand-existing-system` first.
- The user only wants a PRD from an idea, without initialization or development: use `product-prd`.
- The user has a confirmed PRD and only wants to freeze the project-wide behavior contract: use `product-spec`.
- The user has a confirmed PRD and Product Spec and only wants Feature documents: use `feature-spec-planning`.
- Documents are only to be added for existing source code: follow the project's own documentation conventions; do not run the initialization.

## Workspace and Product Project

Outer workspace: the location the user names, otherwise the current working directory. When the user has given the product project path, the workspace is its parent folder. The folder for originals sits next to the product project:

```text
<workspace root>/
├── AGENTS.md  CLAUDE.md   # workspace entry (created by the script when missing, kept when present)
├── Raw/                   # customer originals, read-only
├── .agents/skills/  or  .claude/skills/
└── <ProjectName>/         # product project
```

Tell the user to put customer originals into `Raw/` (use `prepare-requirement-materials` when the three folders for confirmed requirements are needed), then settle the minimum input below. Reuse what the conversation has already made clear. Originals stay in `Raw/`; do not move customer material from other places on your own. Code and derived documents go into the product project.

## Minimum Input for the Product Project

Before initializing, confirm at least:

- Folder name of the product project: starts with an ASCII letter and uses only letters, digits, `-` and `_`. Without a team convention, PascalCase is suggested (such as `OrderAssistant`);
- Product name: the name used in the interface and documents, agreed by the customer or project. If undecided, use the folder name and mark it as pending;
- One-sentence product positioning;
- Source folders this project needs (default `frontend/` and `backend/`; a pure back-end or front-end project can leave one out);
- Whether this round is planning, developing certain Features, or complete development.

Target users, journeys, scope and technical direction are settled later in the PRD and Architecture steps. Ask only when missing information would really change where files are written, product behavior or an irreversible scope. Do not repeat interviews just to fill a template.

## Initialize the Standard Skeleton

Locate this skill's folder from the `SKILL.md` that was actually loaded and call it `<SKILL_DIR>`. Check that the sibling skills `product-prd`, `product-spec`, `feature-spec-planning` and `project-evals` exist, then run (on Windows replace `python3` with `py -3` or `python`):

```bash
python3 "<SKILL_DIR>/scripts/init_project.py" \
  "<workspace root>/<ProjectName>" \
  --product-name "<product name>" \
  --summary "<one-sentence product positioning>"
```

Options: `--without frontend` or `--without backend` leaves out a source folder that is not needed; `--no-workspace-entry` does not create the workspace entry; `--dry-run` only reports and writes nothing.

The target of the script is the product project next to `Raw/`, not the workspace root or `Raw/` itself. Before writing, it checks the folder name, shared templates, and the type and boundary of each target path. Path conflicts are reported as errors first; only missing content is created and existing files are never overwritten. It creates:

```text
<workspace root>/
├── Raw/                      # created when missing
├── AGENTS.md  CLAUDE.md      # created when missing: point to the product project and originals
└── <ProjectName>/
    ├── frontend/             # unless --without frontend
    ├── backend/              # unless --without backend
    ├── docs/
    │   ├── PRD.md
    │   ├── specs/product-spec.md
    │   ├── specs/feature-map.md
    │   ├── architecture/architecture.md
    │   └── verification/
    ├── README.md
    ├── AGENTS.md
    └── CLAUDE.md             # only @AGENTS.md, so Claude Code imports the same rules
```

Feature folders are created by `feature-spec-planning` once the Map is clear. Folders for requirements, boards and prototypes (`docs/01_*` to `docs/04_*`) are created by the matching skills when needed. Do not create the final delivery folder at the start.

## Product Contract After Initialization

### 1. PRD

Use the sibling skill `product-prd` to write the conversation and confirmed material into `docs/PRD.md`:

- When the input is enough to determine users, core journeys, scope, requirements, NFR and acceptance, it can be confirmed and continued in the same task;
- When gaps would change product behavior, keep `draft`, present only those decisions to the user, and write no product code until they are confirmed;
- After confirmation, run its `validate_prd.py --require-confirmed`.

### 2. Product Spec

Use the sibling skill `product-spec` to turn the confirmed PRD into `docs/specs/product-spec.md`:

- Define cross-Feature objects, state machines, invariants, shared interactions/events, safe recovery, compatibility and overall acceptance;
- Use stable `PSC-NNN` IDs that cover every REQ/NFR/AC of the PRD;
- Do not repeat Feature details or choose technology;
- After confirmation, run its `validate_product_spec.py --require-confirmed`.

### 3. Feature Map and Feature Spec

Use the sibling skill `feature-spec-planning`:

1. Create and confirm `docs/specs/feature-map.md` from the confirmed PRD and Product Spec;
2. Each Feature covers both source REQ/NFR and PSC;
3. Create a folder per Feature and write the behavior, boundaries, states and AC in `spec.md` first;
4. Do not guess implementation files, frameworks or data flow from an empty folder at this point; Plan/Tasks may stay draft.

Once the Feature AC are clear, use `project-evals` to design `evals/FNNN.json` for this round: fix test input, action and expectation first; check entry points may stay unbound. Design the product suite for cross-Feature gates from the Product Spec and note dependencies and acceptance timing. `evals/` is created when there are real cases; the initialization script never fills in fake business samples.

Confirmation means that the user approved the actual meaning; no special phrase is required. Scope that the current request has clearly given and authorized needs no second confirmation. For a project built from zero, however, the key points of the PRD must be shown to the user once and answered before product code is written (see step 3 of `product-prd`). "Continue until acceptance passes" does not mean the user has seen and approved the PRD.

For a very small single-function tool, key points in each document are enough. Give one sentence on why a section does not apply; do not pad.

### 4. Architecture, Plan and Tasks

1. Fill in `docs/architecture/architecture.md` and `AGENTS.md` from the confirmed PRD, Product Spec, Feature Map, Feature Spec and confirmed technology choices. Use `select-rag-architecture` for retrieval and `select-agent-architecture` for Agent orchestration. Set the Architecture to `status: confirmed` when no blocking decision remains.
2. Go back to `feature-spec-planning` and complete `plan.md` and `tasks.md` of the authorized Feature based on the Architecture. Do not split Tasks by front-end, back-end or integration lanes and do not use FE/BE/INT labels. Run `validate_feature_specs.py --feature FNNN --require-ready` (it checks that `evals/FNNN.json` covers every AC) and write no product code before it passes; repeat `--feature` for several Features. Other Features may stay draft or deferred.
3. When this round includes a business front end, complete the design in "Before the First Front-End Implementation" below before writing page code, even when an API exists, a component library is chosen or no separate prototype was made.
4. Create the framework, manifest, entry, tests and configuration the project really needs in the source folders. `project-evals` reuses or adds the behavior checks for this round and binds the cases; require `--require-bound` to pass only when the real entry and input exist.
5. Implement only the Features the user named or explicitly authorized this time. Follow the dependencies in `tasks.md`; one Task may span pages, services, data and tests.
6. Run the necessary cases of this round with `project-evals` and record the real results, conditions and unverified items. Tick a Task only when its completion evidence and narrowest verification really passed. When a Feature is done, set its Map row and tasks status to `completed` and run `validate_feature_specs.py --feature FNNN --require-complete`.
7. Fill the commands in README and AGENTS from the real manifest and scripts, never from habit.
8. Write acceptance results to `docs/verification/`. A complete delivery also runs the cross-Feature product gates in scope. Configure ignore rules for logs and other run output first, and do not pass off a structure check as acceptance. Stop when the authorized scope is done; do not start the next Feature on your own.

### Before the First Front-End Implementation

Treat interface design as part of the first implementation instead of repairing it after the user says "I can't read this, it looks like a manual, I can't find anything after clicking". Use the project's existing front-end design document or the relevant Feature Plan and note the following decisions briefly; this is not an extra approval gate:

- **Business language**: check names and state meanings of the main objects against the source or master data. When a name exists, a device code, field key or run ID alone must not be the title. Business numbers users work with every day, such as order numbers, stay. Mark missing names as to be verified and never present simulated names as facts. Button wording matches the real action and result.
- **Page structure**: decide the user task, main work area, object context, supporting information and a way of browsing that fits the number of records. Do not copy the API or Feature list into the menu, and do not replace application design with big titles, explanatory text and stacked cards.
- **Details and navigation**: choose tabs, split view or expansion by actual task; not every page needs tabs. Make clear: main entry -> object/page/tab -> visible result -> where the user returns. Names and states of one object match across directly related entries, and the result can be found after saving.
- **Brand and visuals**: use only brand, logo, color and attribution rules that the customer or project has explicitly provided, and record them under "Project Conventions" in the project `AGENTS.md`. When nothing was provided, add no logo, trademark, brand name or attribution footer.
- **Review**: hand the key paths of this round to `project-evals` and check source names, where buttons lead, the context after returning, and real operation in the target viewport. A successful build or the presence of some words on the page does not prove completion.

When the sibling skill `build-frontend-prototype` is available, read and apply its [product design method](../build-frontend-prototype/references/product-design.md). Only the design method is reused here: do not start an extra prototype project, and do not replace real functions with prototype simulations. When that skill is not included, follow the requirements above directly; no extra design tools need to be installed.

When a major UI direction affects this product decision and is still open, discuss the concrete differences first. When the user needs a clickable prototype to align, use `build-frontend-prototype`; an extra prototype is not a default precondition for development.

## Project Delivery

When the authorized scope is complete, deliver source code, required configuration and documents. The README gives verified install, start, test and build commands; `docs/verification/` records acceptance results, unverified items, external dependencies and known limits. Mark undefined commands honestly and never invent them. `deliver-project` assembles the formal delivery material.

Project delivery does not include training or marketing material, demo screenshots or videos by default, and no folders are created for them. Interface screenshots needed for acceptance can still serve as verification evidence.

## Project Contract That Must Not Be Overridden

- The product project folder name is ASCII, starts with a letter and uses only letters, digits, `-` and `_`; a team naming convention takes precedence.
- Names visible to users use the product name of the project; internal repository names and temporary code names stay out of the interface.
- Brand, logo, trademark and attribution come only from explicit customer or project requirements, recorded in the project `AGENTS.md`. The skill contains no brand assets and adds none by default.
- Do not show internal stage labels such as "demo mode", "mock" or "test version" to end users by default; show them only when the product specification requires users to be informed.
- Name things after user tasks, business objects, actions and observable states; avoid packaging jargon.
- Do not read, echo or commit real credentials. Do not call paid services, write to external systems or deploy without explicit authorization. Confirm production release, sending to outsiders, deletion of data and other irreversible operations once more right before execution, even if the request mentioned them.
- `kept_files` in the initialization report are existing user assets; read them and merge incrementally, never overwrite.
- `AGENTS.md` is the only source of project instructions; `CLAUDE.md` only imports it and does not copy the text.
- When the workspace `AGENTS.md` already contains the routing block written by `install_skills.py` (`<!-- fde-routing:begin ... -->` to `<!-- fde-routing:end -->`), the initialization only adds the pointer to the product project outside that block and does not write the routing twice. The installer maintains the content of the block.
- PRD, Product Spec, Feature Map, Spec, Plan, Tasks, Architecture, code and verification evidence keep the same requirement IDs, PSC and acceptance meaning.

## Completion Criteria

- The outer `Raw/` sits next to the product project, originals and project output are separate, and the workspace entry points to the product project;
- The standard skeleton was created before the first product code;
- `docs/PRD.md`, `product-spec.md` and `feature-map.md` are confirmed, and the three documents of the authorized Feature pass the ready check;
- Tasks of the authorized Feature have real completion evidence and pass the complete check;
- README and AGENTS commands match real scripts;
- When a front end is included, business names have a source, page structure and detail placement have a design basis, and the necessary interface paths have real review results;
- Initialized folders, written documents or some finished Features were not reported as the whole product or project being delivered.
