# Common Conventions of the FDE Workflow

Conventions shared by all FDE skills: platform differences, folder layout, ID chain, status words, stage dependencies and general principles. Each skill describes only its own job; for shared rules this file applies. Valid project conventions (existing folders, names, brand or UI rules) take precedence over the defaults here.

## 1. Platforms: Codex and Claude Code

The same `SKILL.md` serves both platforms. The text is neutral: "Agent" means the coding assistant doing the task, and a skill is mentioned by name, such as "use `product-prd`", and called in the platform's own way.

| Item | Codex | Claude Code |
|---|---|---|
| Project-level skills | `<workspace root>/.agents/skills/<name>/` | `<workspace root>/.claude/skills/<name>/` |
| User-level skills | `~/.agents/skills/` (see the official documentation of your version) | `~/.claude/skills/` |
| Explicit call | `$<name>`, or choose it in the skills menu | `/<name>` |
| Automatic matching | by `description` | by `description` |
| Interface metadata | `agents/openai.yaml` (read by Codex only) | not needed; the folder is ignored |
| Project instruction file | `AGENTS.md` (loaded along the path from the repository root to the working directory) | `CLAUDE.md`; in this workflow it only contains the import `@AGENTS.md` |
| End-of-turn hook | `Stop` in the project `.codex/hooks.json` | `hooks.Stop` in the project `.claude/settings.json` |
| MCP configuration | `[mcp_servers.<name>]` in `~/.codex/config.toml`, or `codex mcp add` | project `.mcp.json`, or `claude mcp add --scope project` |
| Current session ID | environment variable `CODEX_THREAD_ID` | environment variable `CLAUDE_CODE_SESSION_ID`; `session_id` in hook input |
| Session history | read-only interface of `codex app-server` | `~/.claude/projects/<encoded working directory>/<session ID>.jsonl` (`CLAUDE_CONFIG_DIR` changes the root) |
| Browser review | the Browser built into Codex | the browser built into the desktop app, the Chrome extension, or a browser MCP such as Playwright |

Rules:

- **`AGENTS.md` is the only source of project instructions.** For Claude Code, the `CLAUDE.md` next to it has the single line `@AGENTS.md`. Add that line to an existing `CLAUDE.md`; do not copy the text or keep two sets of rules that can diverge.
- When one workspace uses both platforms, install the skills into `.agents/skills/` with the installer in the package root and let `.claude/skills/` link to or copy the same content (see the package `README.md`). Do not maintain two versions by hand.
- Platform-specific configuration (hooks, MCP, session reading) is written only when the user asks for it, with separate reports for "file configured", "script verified" and "native trigger verified / not verified".
- Do not change global instructions (`~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`) or user-level configuration unless the user explicitly asks.
- The folder where the Agent starts determines which project-level skills and instructions are found. Starting in the **workspace root** is recommended; when starting inside the product project only, use a user-level installation or install another copy there.

## 2. Folder Layout: Workspace Root and Product Project Root

```text
<workspace root>/                 # where the Agent starts; not the product source code
├── AGENTS.md                     # workspace entry: where the product project and originals are
├── CLAUDE.md                     # only @AGENTS.md
├── .agents/skills/  .claude/skills/   # skills of this workflow (installed per platform)
├── .agents/vendor/  .claude/vendor/   # local method material and runtime packages used by skills
├── Raw/                          # customer originals, read-only
│   └── confirmed-requirements/{customer-requirements,communication-records,business-agreements}/
├── Data/                         # optional: business data from the customer, read-only
└── <product project>/            # new project or existing source repository
    ├── AGENTS.md  CLAUDE.md  README.md
    ├── docs/                     # all derived documents (table below)
    ├── evals/                    # acceptance case definitions (as needed)
    └── <source folders>          # new projects: frontend/ backend/; existing projects keep their structure
```

- Small projects or pure exploration may use a single root: the workspace root is the product project root, with `docs/` in the same place.
- Derived documents go into `docs/` of the product project. Before that project exists they may go into `docs/` of the workspace root; move them once after creating the project, update links, and do not keep two current versions.
- Paths given by the user and existing entries with the same purpose take precedence; do not migrate existing output because defaults changed.

### `docs/` Folders and Responsible Skills

| Path | Skill | Stage | Content |
|---|---|---|---|
| `docs/01_normalize-project-requirements/` | `normalize-project-requirements` | Step 1 | three kinds of normalized customer material and index |
| `docs/01_business-understanding/` | `understand-business` | Step 1 | the FDE's understanding from questions (also "01 requirement material"; both may exist) |
| `docs/existing-system/` | `understand-existing-system` | Step 1 | reference material about the existing system |
| `docs/02_requirement-playground/` | `review-project-requirements` / `playground` | Step 1 | pain point - feature - effect board (for the FDE) |
| `docs/03_prototype-design/` | `build-frontend-prototype` | Step 1 | prototype design, scenarios and review records |
| `docs/04_frontend-prototype/` | `build-frontend-prototype` | Step 1 | source of the clickable prototype (for the customer) |
| `docs/PRD.md` | `product-prd` | Step 2 | the only product-level requirements |
| `docs/specs/product-spec.md` | `product-spec` | Step 2 | specification across Features |
| `docs/architecture/` | selection skills + discussion with the FDE | Steps 2-3 | technical architecture and selection decisions |
| `docs/specs/feature-map.md`, `docs/specs/FNNN-<slug>/` | `feature-spec-planning` | Steps 2-3 | Feature boundaries and documents |
| `docs/data-classification/` | `classify-project-data` | Steps 1-3 | data classification plan and index |
| `docs/data-preparation/` | `prepare-business-data` | Step 3 | preprocessing plan, inventory and quality records (large artifacts are stored elsewhere and ignored) |
| `evals/` | `project-evals` | Steps 3-4 | acceptance cases |
| `docs/verification/` | `project-evals` / `maintain-project` | Steps 3-4 | real verification records |
| `docs/delivery/` | `deliver-project` | Step 4 | delivery material and manifest |

Numbers 01-04 are only for the sequence "requirement material -> board -> prototype design -> prototype project"; other folders are named by purpose to avoid conflicts.

### Runtime Folders

Run records of `maintain-project` and `project-evals` go into `.fde/` under the given root, which is added to `.gitignore` automatically. Projects already using `.codex/maintenance/` or `.codex/project-evals/` keep those paths. Runtime folders are no source of facts; move evidence needed for delivery to `docs/verification/` first.

## 3. ID Chain and Statuses

```text
customer original -> requirement index -> PRD: REQ-001 / NFR-001 / AC-001
-> Product Spec: PSC-001 -> Feature Map: F001 -> Feature Spec: AC-F001-001
-> tasks: T001 -> evals/F001.json (case IDs) -> docs/verification (evidence) -> docs/delivery
```

| Object | Status |
|---|---|
| PRD, Product Spec, Feature Map, Architecture | `draft` -> `confirmed` |
| Feature `spec.md` / `plan.md` | `draft` -> `ready` |
| `tasks.md`, Map rows | `planned` -> `in-progress` -> `completed` |
| Open questions (OQ) | pending / in progress / resolved / closed (open is accepted too) |
| Check results | `pass` / `fail` / `not_run` / `blocked` / `stale` / `error` |

IDs are stable: existing IDs are never reordered or reused, and removals or replacements leave a change record.

## 4. Dependencies Between Stages (Connect by Condition, Not by Position in a Chart)

- Splitting Features needs a confirmed PRD and Product Spec (a discussion may use drafts with marked assumptions).
- Feature `plan.md` / `tasks.md` need real code context and settled architecture decisions. A new project may confirm Map and Feature Specs first and add Plan/Tasks once the architecture is settled.
- Acceptance cases need clear Feature AC; neither Plan nor implementation has to exist.
- Implementation needs Feature documents that pass the ready check and the user's authorization.
- Delivery needs real verification records for the scope; failed, not-run and blocked results keep their status.
- Feedback: only the implementation -> Plan/Tasks; behavior of one Feature -> that Feature Spec; shared objects or states -> Product Spec; scope or acceptance -> PRD. Change upstream first, then downstream.

## 5. Running Scripts

- Scripts need only the standard library of Python 3.10+ (extra dependencies of individual validators are described in their skills).
- Examples use `python3`; on Windows use `py -3` or `python`.
- Scripts read and write files and standard streams as UTF-8; no extra setting is needed on Windows.
- `<SKILL_DIR>` is the folder of the `SKILL.md` that was actually loaded; do not assume a fixed installation path.

## 6. General Principles

1. **Keep kinds of facts apart**: mark customer facts, FDE statements, model inferences, proposals and confirmed decisions separately. Never invent interviews, metrics, approvals or expert opinions. Silence, "leave it for now" and a recommendation nobody accepted are not confirmation.
2. **Read as needed**: `AGENTS.md` -> index -> relevant text -> original. Do not read everything just to start a discussion.
3. **Originals are read-only and separate from output**: originals stay in `Raw/` and `Data/`, derived output goes into the product project, and nothing is written back into input folders.
4. **One source of facts**: each kind of information has one authoritative document, other places refer to it. Change the current description instead of appending a contradicting conclusion.
5. **Stable IDs, incremental merging**: do not overwrite existing files or reorder IDs.
6. **Execute within the authorization and stop when done**: confirmation is about actual meaning, not a special phrase. Paid calls, external writes, uploads, deployment and large dependencies need explicit authorization. Stop after the scope is done and do not start the next Feature.
7. **Confirm irreversible external operations separately**: production release, sending messages or files to outsiders, deleting data, paid calls, writing to external systems. Even when the request mentions them, confirm once more before execution with content, known business impact and rollback or remedy, and execute only after clear consent, valid for that one time. Complete reversible preparation (changes, tests, staging verification) first.
8. **Completion needs evidence**: a structure check, successful build, HTTP 200 or existing file is not business acceptance. Update a completion status only after a real check passed.
9. **Ask one question at a time, with a recommendation**: look up facts you can find yourself; each round moves one key decision forward with recommendation and reason.
10. **Separate methods from facts**: general methods go into skills; customer facts, specific business rules, brand and naming go into project material or the project `AGENTS.md`. Skills contain no customer, brand, logo or product name.
