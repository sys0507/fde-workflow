# FDE Skill Guide

This guide explains the purpose, timing, input and output of each skill and how they work together. Folder and ID conventions are in [common conventions](conventions.md), the choice of a starting point in [fde-workflow](../SKILL.md). A detailed description for people is in the `README.md` of each skill folder.

The table is ordered by stage, but not every project uses every skill. Use the typical paths in section 3 of `fde-workflow` to decide start, minimum output and stop condition first, then pick the skills you need. Fixing one problem in an existing system does not require redoing all requirements, a board or a prototype.

## Overview

| Stage | Skill | Purpose in one sentence | Main output |
|---|---|---|---|
| Entry | `fde-workflow` | judges the stage and the next skill | stage and next-step advice |
| Step 1 | `build-fde-project` | creates workspace and project skeleton; can continue to the implementation of an authorized Feature | `Raw/`, project skeleton, `AGENTS.md`/`CLAUDE.md` |
| Step 1 | `prepare-requirement-materials` | creates three folders for confirmed requirement originals | `Raw/confirmed-requirements/` |
| Step 1 | `normalize-project-requirements` | turns customer material into requirement context that can be looked up | `docs/01_normalize-project-requirements/` |
| Step 1 | `understand-business` | asks coaching questions when the business is unclear and writes down the understanding | `docs/01_business-understanding/` |
| Step 1 | `understand-existing-system` | maps the current state and source code of a system you take over | `docs/existing-system/` |
| Step 1 | `review-project-requirements` | three-column board of pain points, features and effects for the FDE | `docs/02_requirement-playground/` |
| Step 1 | `playground` | general interactive HTML exploration page | single HTML file |
| Step 1 | `build-frontend-prototype` | clickable prototype to align usage with the customer | `docs/03_prototype-design/`, `docs/04_frontend-prototype/` |
| Step 2 | `product-prd` | the only product-level requirements and acceptance | `docs/PRD.md` |
| Step 2 | `product-spec` | objects, states and rules shared across Features | `docs/specs/product-spec.md` |
| Steps 2-3 | `feature-spec-planning` | splits the Feature Map and expands spec/plan/tasks | `feature-map.md`, `FNNN-*/` |
| Steps 2-3 | `select-rag-architecture` | chooses a retrieval route and builds a minimum | selection decision (in architecture/Plan) |
| Steps 2-3 | `select-agent-architecture` | chooses Agent orchestration and runtime | selection decision (in architecture/Plan) |
| Step 3 | `classify-project-data` | explores and classifies business data in dialogue | `docs/data-classification/` |
| Step 3 | `prepare-business-data` | selects and runs document parsing, cleaning and candidate extraction | `docs/data-preparation/` and parsed artifacts |
| Step 3 | `docling` / `mineru` / `paddleocr-doc-parsing` | specific document parsers (upstream skills) | Markdown / JSON results |
| Step 3 | `langextract-usage` | extracts candidate entities and relations with source positions (upstream skill) | candidate results |
| Step 3 | `build-ontology` / `explore-ontology` / `evolve-ontology` | builds, views and evolves a business ontology | `.evoontology/` versions and evidence |
| Steps 3-4 | `project-evals` | designs cases from AC, binds and runs checks | `evals/*.json`, `docs/verification/` |
| Steps 3-4 | `maintain-project` | iterations, feedback and fixes in an existing project | code, documents and verification in sync |
| Step 4 | `deliver-project` | assembles delivery material and checks versions | `docs/delivery/`, `delivery-manifest.json` |
| Any time | `read-session-context` | looks up earlier sessions read-only | takeover context with source IDs |

## Order of Use

Choose a path from Figure 1 first, then do the steps it needs. Only a new project (path C) follows the complete main line in Figure 2, where dashed steps are optional. Conditions for entering each step are in section 5 of [fde-workflow](../SKILL.md).

### Figure 1: Choose a Path by Situation

```mermaid
flowchart TD
    START([Request received]) --> RSC{Continue an old session?}
    RSC -->|yes| READ[read-session-context<br/>then return to the task]
    RSC -->|no| ENTRY[fde-workflow<br/>look at the state, choose a path]
    READ --> ENTRY

    ENTRY -->|A discussion only| A1[Give advice and stop<br/>no files]
    ENTRY -->|B vague requirement| B1[understand-business or<br/>normalize-project-requirements]
    ENTRY -->|C new project| C1[build-fde-project<br/>main line in Figure 2]
    ENTRY -->|D change an existing system| D0{Unfamiliar system?}
    ENTRY -->|E defect or customer feedback| M[maintain-project<br/>impact, change, regression]
    ENTRY -->|F delivery or handover| F1[project-evals<br/>combined acceptance]

    B1 --> B2[FDE reviews the understanding, stop]
    D0 -->|yes| D1[understand-existing-system]
    D0 -->|no| M
    D1 --> M
    M --> M2{Irreversible external operation?}
    M2 -->|no| M3[Stop after the verification record]
    M2 -->|yes| M4[Finish reversible preparation<br/>confirm separately before execution]
    F1 --> F2[deliver-project]
```

Requests to delete data, rewrite in bulk, send to outsiders, release or write to external systems also use `maintain-project`, even without code changes.

### Figure 2: Main Line of a New Project (Path C)

```mermaid
flowchart TD
    subgraph S1[Step 1 Understand the problem]
        direction TB
        P1[build-fde-project] -.-> P2[prepare-requirement-materials]
        P1 --> P3[normalize-project-requirements<br/>or understand-business]
        P2 -.-> P3
        P3 -.-> P4[review-project-requirements<br/>or playground, for the FDE]
        P3 -.-> P5[build-frontend-prototype<br/>align with the customer]
        P4 -.-> P5
    end

    subgraph S2[Step 2 Basis for development]
        direction TB
        Q1[product-prd] --> Q2[product-spec]
        Q2 --> Q3[feature-spec-planning<br/>Feature Map]
        Q3 -.-> Q4[select-rag-architecture<br/>for retrieval]
        Q3 -.-> Q5[select-agent-architecture<br/>for Agent orchestration]
        Q4 -.->|if both are needed, retrieval first| Q5
        Q3 --> Q6[Architecture decisions]
        Q4 -.-> Q6
        Q5 -.-> Q6
    end

    subgraph S3[Step 3 Repeat for every Feature]
        direction TB
        R1[feature-spec-planning<br/>spec, plan, tasks] --> R2[project-evals<br/>design cases first]
        R2 --> R4[Implement by tasks]
        R2 -.-> R3[Data and ontology skills<br/>conclusions go into the plan]
        R3 -.-> R4
        R4 --> R5[project-evals<br/>bind and run checks]
        R5 -->|failed| R6[fix with maintain-project]
        R6 --> R5
    end

    subgraph S4[Step 4 Deliver and iterate]
        direction TB
        T1[project-evals<br/>combined acceptance across Features] --> T2[deliver-project]
        T2 --> T3[Customer feedback]
        T3 --> T4[maintain-project<br/>back to PRD, Product Spec<br/>or Feature by impact]
    end

    P3 --> Q1
    P4 -.-> Q1
    P5 -.-> Q1
    Q6 --> R1
    R5 -->|more authorized Features| R1
    R5 -->|all authorized Features pass| T1
```

### In Words

1. **Step 1: understand the problem**
   1. `build-fde-project` creates workspace and project skeleton; add `prepare-requirement-materials` when originals should be sorted into folders.
   2. `normalize-project-requirements` when the customer's material is complete, `understand-business` when the business is unclear; both can be combined. Add `understand-existing-system` for an existing system and `classify-project-data` when the meaning of business data is unclear.
   3. Optional self-check: `review-project-requirements` (three-column board) or `playground`.
   4. `build-frontend-prototype` when usage must be aligned with the customer. Products without an interface skip 3 and 4.
2. **Step 2: basis for development**
   1. `product-prd` -> `product-spec` -> `feature-spec-planning` (Map); the next one starts only after the previous one is confirmed.
   2. Decide the architecture after the Map: `select-rag-architecture` for retrieval, `select-agent-architecture` for Agent orchestration. When both are needed, settle retrieval first as a constraint for the Agent choice.
3. **Step 3: develop and verify Feature by Feature**
   1. `feature-spec-planning` expands `spec.md`, `plan.md` and `tasks.md`.
   2. `project-evals` designs cases before implementation.
   3. Specialist work as needed, with conclusions written back into the Plan. Data: `classify-project-data` -> `prepare-business-data` -> the parser or extractor it selects (`docling`, `mineru`, `paddleocr-doc-parsing`, `langextract-usage`). Ontology: `build-ontology` -> `explore-ontology`, then `evolve-ontology` once real task records exist.
   4. Implement by `tasks.md`; use `maintain-project` for changes in an existing project.
   5. `project-evals` binds real checks and runs them; `maintain-project` fixes failures before the rerun. The next Feature starts only with authorization.
4. **Step 4: deliver and iterate**
   1. `project-evals` runs the combined acceptance across Features separately, then `deliver-project` assembles the material.
   2. Customer feedback goes to `maintain-project` and, by impact, back to PRD, Product Spec or Feature; upstream first, then downstream.

## Step 1: Preparation and Alignment

This stage answers "what does the customer actually do, where is it difficult, how do they want to work in the future". Result: customer and you agree on what this phase does, how it is used, the expected effect and the direction of acceptance, with confirmed and unconfirmed points kept apart.

### build-fde-project

- **Purpose**: creates the standard workspace (`Raw/`, workspace entry) and product project skeleton (source folders, `docs/` templates, `AGENTS.md`, `CLAUDE.md`) from zero. With authorization it continues through PRD -> Spec -> Feature -> implementation -> verification.
- **When**: the first step for an empty folder or a new project without real source code.
- **Not for**: projects with runnable source code (use `maintain-project`, and `understand-existing-system` first for an unfamiliar system).
- **Input**: project folder name, product name, one-sentence positioning, source folders, authorized scope.
- **Output**: `Raw/`, workspace `AGENTS.md`/`CLAUDE.md`, `<Project>/` skeleton and PRD/Spec/Map/Architecture templates.
- **Connects to**: `prepare-requirement-materials` / `normalize-project-requirements`; formal documents are delegated to `product-prd`, `product-spec`, `feature-spec-planning` and `project-evals`.

### prepare-requirement-materials

- **Purpose**: creates folders for customer requirements, communication records and business agreements in `Raw/confirmed-requirements/` and tells the FDE what belongs where. It only creates folders and never rewrites originals.
- **When**: confirmed requirement originals start to be collected.
- **Input**: workspace location. **Output**: three folders for originals.
- **Connects to**: `normalize-project-requirements` once the material is in place.

### normalize-project-requirements

- **Purpose**: selects customer requirements, business agreements and communication records from given folders, turns them into uniform texts with source and confirmation status plus an index, and registers an on-demand entry in the project `AGENTS.md`.
- **When**: the customer has provided material (minutes, requirement documents, rules) that must become a basis for later lookups.
- **Not for**: analyzing raw business data (`classify-project-data` / `prepare-business-data`).
- **Input**: material folder (usually `Raw/`). **Output**: `docs/01_normalize-project-requirements/index.md` + three kinds of texts; entry in `AGENTS.md`.
- **Connects to**: `review-project-requirements` (board) -> `build-frontend-prototype`; also a source for `product-prd`.

### understand-business

- **Purpose**: when the FDE does not know the industry or the requirement is vague, asks coaching questions about roles, process, pain points, expectations and boundaries using material and data samples, and separates customer facts, FDE statements, inferences and points to verify.
- **When**: nobody can say who does what, where it is hard and what should improve.
- **Input**: first ideas, work material, data samples. **Output**: `docs/01_business-understanding/index.md` + requirement understanding/business agreements/communication records (the FDE's understanding, not confirmed by the customer).
- **Connects to**: `review-project-requirements` or `playground` to check, then `build-frontend-prototype` with the customer. It can coexist with `normalize-project-requirements`: that one organizes what the customer provided, this one the understanding gained by asking.

### understand-existing-system

- **Purpose**: reads source code and material around the current task, maps "entry -> processing -> data and state -> result", checks statements against the implementation and keeps separate reference material.
- **When**: taking over an unfamiliar project or before changing an existing system.
- **Not for**: writing PRD/Spec for new requirements or choosing a solution.
- **Input**: source code, documents, conversations. **Output**: `docs/existing-system/index.md` + topic texts; entry in `AGENTS.md` and real source paths. Needs `vendor/existing-system-methods/` from the package.
- **Connects to**: read as needed by `product-prd`, `product-spec`, `feature-spec-planning` and `maintain-project`. The current implementation is not automatically a new requirement.

### review-project-requirements

- **Purpose**: condenses requirement material into a three-column HTML board "customer pain point -> planned feature -> expected effect" to check that every feature has a business reason.
- **When**: the FDE checks whether the understanding is complete and the relations hold (for the FDE, not a product for the customer to try).
- **Input**: the 01 index or given documents. **Output**: `docs/02_requirement-playground/board-data.json` + `index.html`.
- **Connects to**: `build-frontend-prototype`. The board does not decide menus and pages.

### playground

- **Purpose**: general interactive exploration page in a single file (templates for design, data, concept maps, document critique, code maps and more).
- **When**: a complex problem needs visual controls; for the three-column requirement board prefer `review-project-requirements`.
- **Output**: self-contained HTML with live preview and a prompt to copy.

### build-frontend-prototype

- **Purpose**: turns requirements and presentation intent into a clickable prototype, so customers can walk through it in their own working order and point out missing information, impossible actions and handovers.
- **When**: "how will this be used" must be aligned with the customer; no PRD or UI design is required first.
- **Not for**: delivering a production system. A prototype demo is not an implemented function.
- **Input**: requirement material/board, presentation intent. **Output**: `docs/03_prototype-design/design.md`, `verification.md`; page source in `docs/04_frontend-prototype/`.
- **Connects to**: feedback is iterated in the same prototype; confirmed usage goes into `product-prd`. Its design method is reused by `build-fde-project` and `maintain-project` for front-end work.

## Step 2: Basis for Development and Overall Solution

This stage answers "how do we promise the system works and which function fulfills it". Result: requirements have a basis, rules are consistent, the architecture can be explained and Feature responsibilities are clear.

### product-prd

- **Purpose**: writes the single `docs/PRD.md`: why, for whom, scope, `REQ`/`NFR` and Given/When/Then `AC`; with validator.
- **When**: Step 1 is aligned and a formal product contract is needed; product scope or acceptance changes.
- **Not for**: technical solutions, documenting existing code, splitting Features.
- **Input**: requirement material, prototype conclusions, decisions. **Output**: `docs/PRD.md` (`draft` -> `confirmed`).
- **Connects to**: `product-spec` once confirmed.

### product-spec

- **Purpose**: turns the PRD into a specification across Features: shared objects, state machines, invariants, shared interactions, safe recovery and overall acceptance, traced with stable `PSC` IDs.
- **When**: several functions (pages, Agent, reports) handle the same object. For example, "plan approved" is not "executed" and "issue closed" is not "contract fulfilled"; every function should say the same.
- **Input**: confirmed PRD. **Output**: `docs/specs/product-spec.md`.
- **Connects to**: `feature-spec-planning` once confirmed; new product scope goes back to `product-prd` first.

### feature-spec-planning

- **Purpose**: splits the Feature Map by business result, processing stage or capability module; expands `spec.md` (what), `plan.md` (how) and `tasks.md` (independently verifiable tasks) for authorized Features; with ready/complete checks.
- **When**: the Map must be split or adjusted, a Feature starts, or an existing Feature changes.
- **Input**: confirmed PRD, Product Spec, architecture, real code. **Output**: `feature-map.md`, `FNNN-<slug>/spec|plan|tasks.md`.
- **Connects to**: `project-evals` designs cases once AC are clear; the Plan needs architecture decisions (retrieval/Agent selection skills); once ready, the coding Agent or `maintain-project` implements it.

### select-rag-architecture

- **Purpose**: starting from representative questions, evidence requirements and data characteristics, chooses a combination of structured query, full-text/vector/hybrid retrieval, document tree, GraphRAG and ontology, designs a comparison and builds the minimum path as authorized.
- **When**: a Feature must look things up, find evidence or answer business questions and the route is open.
- **Input**: requirement/AC, representative questions, data description. **Output**: selection decision and verification record in the architecture or Feature Plan.
- **Connects to**: `prepare-business-data` for parsing problems; the ontology skills when concepts must be unified.

### select-agent-architecture

- **Purpose**: first settles who does which business action, who stores state, how failures recover and where people confirm, then chooses among plain code, LangGraph, AgentScope, Pi, DeepSeek Harness, Hermes, Codex, the Claude Agent SDK and others.
- **When**: a task involves several tools, persistent state, human decisions or recovery after interruption.
- **Output**: selection decision and state/tool/recovery contract in the architecture or Plan.
- **Connects to**: existing retrieval decisions are constraints; `feature-spec-planning` assigns tasks and `project-evals` accepts.

## Step 3: Develop and Verify One by One

This stage answers "how is the current Feature implemented and how do we prove it is right". Technical discussion has four dimensions that can serve one Feature together:

| Dimension | Skills | Signal that it is worth calling |
|---|---|---|
| Data access and governance | `classify-project-data` -> `prepare-business-data` (with `docling` / `mineru` / `paddleocr-doc-parsing` / `langextract-usage`) | files or APIs from mixed sources; unclear whether they can be read correctly, what fields mean or where data comes from |
| Knowledge retrieval and business ontology | `select-rag-architecture`; `build-ontology` / `explore-ontology` / `evolve-ontology` | first decide between querying fields, finding text, and unifying concepts and relations |
| Agent orchestration | `select-agent-architecture` | several tools, persistent state, human decisions or failure recovery |
| Front end, back end and existing systems | project conventions and Feature Plan; `understand-existing-system`, `maintain-project`; design method of `build-frontend-prototype` | where users enter, which interface is called, where the result appears, whether old entries are shared |

Result: the Feature is implemented with evidence, documents and task status agree, and unfinished, unverified and blocked items stay visible.

### classify-project-data

- **Purpose**: identifies the form of data (files/API), reads file by file, recommends a classification from the business background, revises it in dialogue and builds the index only after the plan is confirmed.
- **When**: there is a batch of business data and it is unclear by which business meaning to organize it.
- **Not for**: modeling relations across files, reconciliation or data platform design.
- **Output**: `docs/data-classification/classification-plan.md` and a classification index.
- **Connects to**: `prepare-business-data`.

### prepare-business-data

- **Purpose**: reads formats and samples, checks the local environment, clarifies constraints on external transfer, local deployment, quality and cost, recommends and, as authorized, runs document parsing, basic cleaning and extraction of candidate facts; delivers a uniform EvidenceItem contract.
- **When**: a mix of PDF, scans, spreadsheets, Office files, JSON and so on must go into retrieval, an ontology or an Agent.
- **Input**: data range, purpose, environment constraints. **Output**: plan, inventory and quality records in `docs/data-preparation/`; parsed artifacts are stored separately.
- **Connects to**: calls `docling` / `mineru` / `paddleocr-doc-parsing` / `langextract-usage` by the chosen route; results go to `select-rag-architecture` or the ontology skills.

### docling / mineru / paddleocr-doc-parsing / langextract-usage (Upstream Tool Skills)

- **Purpose**: how to use specific tools. Docling: uniform document model for PDF/Office/HTML. MinerU: complex PDF and scans with page/block positions. PaddleOCR: online document parsing API (needs a token). LangExtract: extracts candidate entities and relations with source positions.
- **When**: called after `prepare-business-data` has chosen the route; direct use is fine when the user has named the tool and needs a single conversion.
- **Note**: these are upstream snapshots and their descriptions can be broad (MinerU, for example, calls itself the first choice). `prepare-business-data` decides between tools.

### build-ontology / explore-ontology / evolve-ontology

- **Purpose**: `build-ontology` builds a first ontology from business questions and data evidence (Term, Mapping, Relation, Constraint, Evidence); `explore-ontology` views versions and evidence read-only; `evolve-ontology` diagnoses real task records, finds causes, patches and compares parent and child versions.
- **When**: business concepts, definitions and relations must be unified and traceable (for example, "similar names are not the same concept").
- **Precondition**: the session is connected to the `evo-semantic` MCP (see `vendor/evoontology/INSTALL.md` in the package).
- **Output**: versions, evidence and result page in `.evoontology/` of the product project.

### project-evals

- **Purpose**: turns PRD/Spec/Feature AC into cases with concrete input, operation and expectation; binds existing tests or adds missing checks in the actual project; runs and records `pass/fail/not_run/blocked/stale/error`.
- **When**: design cases as soon as Feature AC are clear (no need to wait for code); bind and run after implementation; rerun affected ones after changes; product-level acceptance across Features before delivery.
- **Output**: `evals/FNNN.json`, `evals/product.json`; records in `docs/verification/`.
- **Connects to**: results go back to `tasks.md` and Map status; `maintain-project` fixes failures; `deliver-project` cites them.

### maintain-project

- **Purpose**: iterations, feedback and defect fixes in an existing project. It explains "current state, planned change, impact, open decisions", maps requirement -> code -> document entry -> verification, executes and runs an end check. Project maintenance conventions and a `Stop` hook are optional.
- **When**: source code exists; the user simply describes a goal, symptom or feedback.
- **Output**: code, updated descriptions in affected documents, verification record; run records in `.fde/maintenance/`.
- **Connects to**: `feature-spec-planning` for new Features or boundaries; `project-evals` for acceptance.

## Step 4: Acceptance, Delivery and Iteration

This stage answers "can the customer complete the work when all functions are combined, can others take over, what does feedback affect". Result: the delivery can be taken over, feedback is implemented and experience can be reused.

### deliver-project

- **Purpose**: assembles delivery overview and manifest, acceptance report, operations manual, usage and training material and handover record from current code, valid specs and real acceptance records, and checks file versions with the manifest script.
- **When**: preparing a delivery or stage handover after development or iteration.
- **Not for**: quotes before development; complete material is not business acceptance or customer sign-off.
- **Output**: `docs/delivery/` and `delivery-manifest.json`.
- **Connects to**: customer feedback -> `maintain-project`; delivery material is updated along with maintenance.

## Any Time

### read-session-context

- **Purpose**: looks up earlier Codex or Claude Code sessions read-only: complete takeover, topic lookup, checking the user's words, incremental reading; every conclusion has a source ID.
- **When**: a new window continues an old one; checking "did I agree at the time" or "was it withdrawn later".
- **Output**: takeover context with `thread_id / turn_id / item_id` (not written to a file by default).

### fde-workflow

- **Purpose**: decides start and connections and maintains the common conventions. Use it first when you are not sure which skill fits.

## Working Together

The order of the main line and the paths is under [Order of Use](#order-of-use).

### Four Key Connections

1. **Board and prototype are two different discussions.** The board is for the FDE and checks whether pain point, feature and effect all have a basis. The prototype is for the customer to operate in the real working order. They live in `02_` and `04_`.
2. **PRD, Product Spec and Feature Spec answer questions at different levels.** The PRD says which task users complete; the Product Spec unifies shared objects and states; the Feature Spec defines behavior and acceptance of one entry. Only with shared meaning settled first do different functions explain the same object in the same way.
3. **Acceptance starts when behavior is written down.** Write "input, operation, expectation" as soon as Feature AC are clear and bind real checks after implementation. After single Features pass, run a combined acceptance across Features separately.
4. **Feedback returns by impact.** Only the implementation -> Plan/Tasks; one Feature -> its Feature Spec; shared rules -> Product Spec; scope or acceptance -> PRD. Upstream first, then downstream.

### Choices That Are Easy to Confuse

| Situation | Use | Not |
|---|---|---|
| The customer provided material that must become a basis | `normalize-project-requirements` | `understand-business` (when you don't understand the business yet and need questions) |
| You only want folders for originals | `prepare-requirement-materials` | `normalize-project-requirements` (reads and rewrites into normalized texts) |
| The FDE checks their own understanding | `review-project-requirements` | `build-frontend-prototype` (aligning usage with the customer) |
| A new project from zero | `build-fde-project` | `maintain-project` (when source code exists) |
| Taking over an unfamiliar old system | `understand-existing-system` to map it first | writing a PRD or changing code right away |
| By which meaning to classify business data | `classify-project-data` | `prepare-business-data` (parsing, cleaning and extraction) |
| Scope/acceptance changes | `product-prd` | changing a Feature Spec directly |
| The meaning of a shared object or state changes | `product-spec` | silently changing the rule in one Feature |
| Technical route for lookups and evidence | `select-rag-architecture` | `select-agent-architecture` (orchestration and human handover) |
| Judging whether it is right | `project-evals` | only looking at a successful build or a page that opens |
