# AGENTS.md

> {{PRODUCT_NAME}}: {{SUMMARY}}

This file is the only source of Agent instructions for this project. Codex reads it directly; Claude Code imports it through `@AGENTS.md` in the `CLAUDE.md` next to it. Change rules here and nowhere else.

## Project Profile

- Product project folder: `{{PROJECT_DIR_NAME}}`
- Product name: `{{PRODUCT_NAME}}`
- Target users and scenarios: [TO FILL]
- P0 core journey: [TO FILL: entry -> input/trigger -> processing/waiting -> visible result]
- Current scope: [TO FILL]
- Explicitly not doing: [TO FILL]

{{ROUTING_RULES}}

## Project Conventions (optional)

Record naming, brand, logo, color, attribution and interface rules here only when the customer or team has provided them explicitly, with the source file and confirmation status. Do not add anything that is not recorded. No logo, trademark, brand name or attribution footer by default in this project.

- Naming conventions: [none / TO FILL]
- Brand and visual rules: [none / TO FILL, with source]

## Product Language

- Use the product name above for anything users see. Internal project names, abbreviations and temporary code names stay out of the interface.
- Do not show internal stage labels such as "demo mode", "mock" or "test version" on product pages by default. When users really must be informed, the product specification defines where and how.
- Name things after user tasks, business objects, actions and observable states. Avoid packaging words such as "cockpit", "universe", "hub", "brain" or "magic".
- When a business object has a name in the source data, show that name first and use the ID to distinguish and trace. IDs that users work with every day may stay the primary label. Never guess a missing name; original evidence, stable identity and history are not rewritten because of a display change.

## Materials and Folders

- Customer originals: `../Raw/` (read-only, read as needed, keep the originals).
- Derived documents go into `docs/` of this project; create folders only when needed:

```text
{{PROJECT_DIR_NAME}}/
├── <source folders>                    # new projects default to frontend/ and backend/
├── docs/
│   ├── 01_normalize-project-requirements/  # normalized customer requirements (as needed)
│   ├── 01_business-understanding/          # business understanding notes (as needed)
│   ├── existing-system/                    # current-state material (when taking over a system)
│   ├── 02_requirement-playground/          # pain point - feature - effect board (as needed)
│   ├── 03_prototype-design/                # prototype design and review records (as needed)
│   ├── 04_frontend-prototype/              # clickable prototype (as needed)
│   ├── PRD.md
│   ├── specs/                              # product-spec.md, feature-map.md, FNNN-<slug>/
│   ├── architecture/
│   ├── data-classification/  data-preparation/   # data work (as needed)
│   ├── verification/
│   └── delivery/                           # created at delivery
├── evals/                                  # created as needed: acceptance cases and their checks
├── README.md
├── AGENTS.md
└── CLAUDE.md
```

- The root holds only project-level documents, acceptance definitions and real cross-service orchestration files.
- Front-end content does not leak outside the front-end folder; back-end, Agent, LLM and data service content does not leak outside the back-end folder.
- Do not add workspaces, Compose files, CI, databases or deployment facilities just to look complete.

## Document Roles

- `docs/PRD.md`: the only source of product-level requirements: user value, scope, stable requirement IDs and Given/When/Then acceptance.
- `docs/specs/product-spec.md`: the only project-level behavior contract: cross-Feature objects, states, invariants, shared interactions, safety, recovery and compatibility rules.
- `docs/specs/feature-map.md`: the only source of confirmed Feature boundaries, REQ/PSC ownership, priority and dependencies.
- `docs/specs/FNNN-<slug>/spec.md`: behavior, states, boundaries and acceptance of one Feature.
- `docs/specs/FNNN-<slug>/plan.md`: implementation approach, impact, order, risks and rollback of that Feature.
- `docs/specs/FNNN-<slug>/tasks.md`: independently verifiable tasks, dependencies, completion evidence and verification.
- `docs/architecture/architecture.md`: frameworks, dependencies, data, service boundaries and technical decisions.
- `docs/verification/`: real commands, exit codes, observable results and what was not verified. All verification records live here.
- `evals/FNNN.json` and, when needed, `evals/product.json`: acceptance cases that reference existing AC / PSC and bind them to checks. The PRD and Specs remain the business contract. Check code goes into the test folder of the project it tests.

## When to Go Back to the Materials

- When a decision depends on customer facts, business agreements or past decisions, and the evidence at hand is insufficient, conflicting or needs its conditions checked: look at the index first, then read the entries you need, and go back to the original in `../Raw/` when necessary. Do not read everything by default.
- When the current context already holds enough valid evidence, continue. When you use background evidence, name the document and entry and keep its "pending", "not approved" and applicability limits.

## Technical Baseline and Real Commands

- Front end: [TO FILL: framework, version, package manager and entry; "none" if there is no front end]
- Back end: [TO FILL: framework, version, package manager and entry; "none" if there is no back end]
- Data and models: [TO FILL]
- Install: [TO FILL: real command; "not defined yet" if undefined]
- Start: [TO FILL: real command; "not defined yet" if undefined]
- Test and build: [TO FILL: real command; "not defined yet" if undefined]

## Development Rules

- Implement only Features that are confirmed in the Feature Map and authorized by the current request. Keep the PRD, Product Spec, Feature Map, the three Feature documents, the architecture and the code consistent.
- Use `product-prd` when product scope or acceptance changes, `product-spec` when a cross-Feature contract changes, `feature-spec-planning` when Feature boundaries or tasks change, and `maintain-project` for iterations and feedback on existing code.
- Use `project-evals` to turn the AC of this work into cases, bind them to the actual project and run the checks. A passing case structure only proves consistent definitions; acceptance needs valid evidence of behavior. Update only affected cases; raw logs and large reports do not go into Git by default.
- Split Tasks by independently verifiable result. A Task may span pages, services, data and tests. Do not use FE, BE, INT or Pack lane labels.
- Tick a Task only after its completion evidence exists and its narrowest verification really passed. Update the upstream document that matches the actual impact: product scope, shared behavior or local function.
- Map the user journey, states, front-end/back-end contract and visible result before changing code.
- Before the first front-end implementation, state in the existing design or Feature Plan where the names of the main objects come from, which pages are primary, how lists are browsed, how details are grouped, and the path from each main entry to the object or tab and back. Do not stack pages by API module or force tabs onto simple tasks. Interface acceptance checks real operation at the target viewport; a successful build does not replace it.
- Normal, loading, empty, failed and success states follow the actual needs of the product. Never pass off fake success or hidden mocks as real results.
- Use one narrow and sufficient verification method per acceptance item. Record the evidence once it passes, then stop.
- Never read, echo, commit or copy real credentials. Paid calls, external writes and deployment need explicit authorization. Irreversible external operations are confirmed separately before execution, see General Rules above.
- Keep the user's existing edits; do not use destructive workspace resets.

## Definition of Done

- Behavior can be traced to confirmed requirement IDs and acceptance criteria.
- Directly affected pages, APIs, data and back-end states are consistent.
- The narrowest relevant checks pass and the core journey produces an observable result.
- README, AGENTS, PRD, Product Spec, Feature Map, Feature documents, architecture and verification evidence affected by this work are in sync.
- Items not executed, external dependencies and remaining risks are recorded honestly.

## Project Delivery

Deliver source code, required configuration and documents within the authorized scope. The README gives verified install, start, test and build commands. `docs/verification/` records acceptance results, unverified items, external dependencies and known limits. `deliver-project` assembles the formal delivery material in `docs/delivery/`. Never report an initialized folder or a partly finished function as a completed project delivery.

Do not add training or marketing material, demo screenshots or videos by default, and do not create folders for them. Interface screenshots needed for acceptance can still serve as verification evidence.
