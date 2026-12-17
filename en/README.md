# FDE Workflow Skills

A way of working for coding Agents that deliver enterprise AI projects: from one sentence of customer need through alignment, development, verification and delivery to later changes. 27 skills, for both **Codex** and **Claude Code**.

An FDE (forward deployed engineer) works inside the customer's business and gets an AI project into real use. These skills are made for that role. They contain no customer information, brand or logo and fit any project.

They address four questions:

| Question | How |
|---|---|
| What does the customer actually do? | organize material, ask one question at a time, separate "the customer said" from "we guess" |
| How do we promise the system will work? | write requirements and specs, each with an ID and a basis |
| Which function fulfills the promise? | split into functions and tasks, traceable from requirement to code |
| How do we prove it does? | really run checks and let a script keep the record |

**Contents**: [Quick start](#quick-start) · [What to say](#what-to-say) · [The whole process](#the-whole-process) · [Example prompts](#example-prompts) · [The 27 skills](#the-27-skills) · [Project folders](#what-your-project-will-look-like) · [Fixed rules](#rules-that-always-apply) · [Installation](#installation) · [Optional functions](#optional-functions) · [Trial results](#trial-results-and-known-limits) · [FAQ](#faq) · [Maintenance](#maintaining-this-package) · [Sources and licenses](#sources-and-licenses)

## Quick Start

**1. Prepare**: Python 3.10 or later, and Codex or Claude Code. Commands below use `python3`; on Windows use `py -3` or `python`.

**2. Create a workspace folder** and put customer material into its `Raw/`:

```text
my-workspace/
└── Raw/          originals from the customer, read-only
```

For an existing project, use the folder above the project as the workspace.

**3. Install.** Run in the root of this package:

```bash
python3 scripts/install_skills.py <workspace path>
```

**4. Start Codex or Claude Code in the workspace folder** and describe your situation:

> I have notes from a customer interview. Where do I start?

When you don't know which skill to use, use the entry `fde-workflow`: `$fde-workflow` in Codex, `/fde-workflow` in Claude Code.

## What to Say

You don't have to remember skill names. Say it in your own words.

| Your situation | For example | Skill used | Where it stops |
|---|---|---|---|
| You want advice first | "What should we do next? Don't change anything yet." | [fde-workflow](skills/fde-workflow/README.md) | gives advice, touches no files |
| The requirement is unclear | "I only have interview notes, help me understand the problem first." | [understand-business](skills/understand-business/README.md) | hands its understanding to you for review |
| New project | "Start from the material in Raw and continue until the first function is accepted." | [build-fde-project](skills/build-fde-project/README.md) | the authorized function passes acceptance |
| Taking over an old system | "Help me understand how search works, don't change code." | [understand-existing-system](skills/understand-existing-system/README.md) | the current state is written down |
| Change a function, fix a problem | "The customer says exported dates are one day off, find out why and fix it." | [maintain-project](skills/maintain-project/README.md) | verified and recorded |
| Delete data, send messages, go live | "Delete the expired accounts." | [maintain-project](skills/maintain-project/README.md) | list and backup are ready, waits for your confirmation |
| Delivery | "F001 is done, prepare the delivery material." | [deliver-project](skills/deliver-project/README.md) | material complete, missing items stated |
| Continue earlier work | "Continue yesterday's work from the other window." | [read-session-context](skills/read-session-context/README.md) | explains the progress and returns to the task |

Two things improve the result a lot: say **where to stop** and **what must not be touched**.

More complete prompts you can copy are under [Example prompts](#example-prompts).

## The Whole Process

Only a new project goes through the whole process. Fixing a problem does not mean redoing requirements, board or prototype.

```mermaid
flowchart LR
    Z[Step 0<br/>Install and choose a start] --> A[Step 1<br/>Understand the problem]
    A --> B[Step 2<br/>Write the basis for development]
    B --> C[Step 3<br/>Develop and verify function by function]
    C --> D[Step 4<br/>Deliver]
    D --> E[Customer feedback]
    E -->|back to the step it affects| B
    E -->|affects one function only| C
    C -->|next authorized function| C
```

| Step | Main order | Condition for the next step |
|---|---|---|
| Step 0 Install and start | install -> look at the current state and choose a start -> (as needed) continue an old session | you know where to start and where to stop |
| Step 1 Understand the problem | organize material or ask about the business -> (as needed) board for yourself -> (as needed) prototype for the customer | what is done, how it is used and what counts as done are clear with the customer |
| Step 2 Basis for development | PRD -> product specification -> split functions -> technology choices | the next document starts only after the previous one is confirmed |
| Step 3 Develop and verify | expand one function -> write acceptance cases first -> implement -> run checks | necessary checks really pass |
| Step 4 Deliver | overall acceptance -> delivery material | everything that failed or was not verified is stated |

Which skill to use in each step and what can be skipped is shown in the [order-of-use charts](skills/fde-workflow/references/skill-catalog.md#order-of-use).

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

- **New project**: work down from Step 0. Skip anything marked "as needed" that you don't need.
- **Changing an existing project**: after installing go straight to 4.3 and 4.4; for an unfamiliar system do 1.5 first.
- Each entry shows the most common prompt. Click the skill name for its other prompts.

### Step 0: Install and Start

Send 0.1 and 0.2 in the root of this package, everything else in the workspace.

**0.1 Install into a workspace**

```text
Install this set of skills into the workspace <workspace path> for <Codex / Claude Code / both>.
Use --dry-run of scripts/install_skills.py first and tell me which files it will write.
Install after I confirm, then check with --check.
Do not change material or code that is already in the workspace.
```

**0.2 Update installed skills** (as needed)

```text
Check whether the skills installed in the workspace <workspace path> are up to date and list the differences.
If I changed installed files, tell me what I changed first,
and update with --update after I confirm.
```

**0.3 Look at the current state and choose a start** · [`fde-workflow`](skills/fde-workflow/README.md#example-prompts)

```text
Use `fde-workflow` to look at the current state of this project. Tell me which stage it is in,
what is missing, which skill comes next and which conditions it needs.
Distinguish files you have read from files whose names you only saw.
Only give advice for now. Do not write files or change code.
```

**0.4 Continue an earlier session** (as needed) · [`read-session-context`](skills/read-session-context/README.md#example-prompts)

```text
Use `read-session-context` to find the session of <yesterday / a date / title keyword> in this project and read it completely.
Tell me what was decided, what was done and what is left, each with the original words and the source.
List my decisions, the assistant's proposals and what the assistant claimed to have finished separately.
Only organize it for now, and continue the work after I confirm.
```

### Step 1: Understand the Problem

Do at least one of 1.3 and 1.4: 1.3 when the material is complete, 1.4 when the business is unclear, or both. Products without an interface skip 1.6 and 1.8.

**1.1 Set up workspace and project skeleton** · [`build-fde-project`](skills/build-fde-project/README.md#example-prompts)

```text
Use `build-fde-project` to create the product project <folder name> in the current working directory.
The product name is <product name>, the one-sentence positioning is <positioning>.
It needs <frontend/ and backend/ / backend/ only>.
Only set up the folders and document templates for now. Keep existing files and write no product code.
```

**1.2 Create folders for customer material** (as needed) · [`prepare-requirement-materials`](skills/prepare-requirement-materials/README.md#example-prompts)

```text
Use `prepare-requirement-materials` to prepare confirmed-requirements/ in Raw/ of the current working directory,
with the sub-folders customer-requirements/,
communication-records/ and business-agreements/.
Tell me which files belong in each. Only prepare the folders for now and keep existing content.
```

**1.3 Organize customer material** · [`normalize-project-requirements`](skills/normalize-project-requirements/README.md#example-prompts)

```text
Use `normalize-project-requirements` to select customer requirements, business agreements and communication records
from <source folder, for example Raw/> and organize them in
docs/01_normalize-project-requirements/ with an index, and register the entry in the project AGENTS.md.
Keep the originals and do not change numbers, dates or confirmation status.
Mark conflicts between documents and do not decide them for me.
```

**1.4 Ask until the business is clear** (as needed) · [`understand-business`](skills/understand-business/README.md#example-prompts)

```text
Use `understand-business` to read the material in Raw/ first, then work out the business with me step by step:
who does what, which step is difficult and what should improve.
Ask me only the one most important question at a time. When I don't know, record it as to be verified and give me a sentence I can put to the customer directly.
Write the result to docs/01_business-understanding/ and keep source text, my statements and your inferences apart.
Do not write a PRD or make a prototype.
```

**1.5 Understand an existing system** (as needed) · [`understand-existing-system`](skills/understand-existing-system/README.md#example-prompts)

```text
Use `understand-existing-system` to find out from source code and existing documents how <function or business>
works now: where it starts, how it is processed, how data changes and what happens on failure.
Write it to docs/existing-system/ with code locations and evidence, and register the entry in the project AGENTS.md.
List both sides where documents and code disagree. Only map the current state. Do not change code.
```

**1.6 Check for yourself whether requirements match up** (as needed) · [`review-project-requirements`](skills/review-project-requirements/README.md#example-prompts)

```text
Use `review-project-requirements` to work out customer pain points, matching features and expected effects
from <location of requirement material, for example docs/01_normalize-project-requirements/>
and create the board in docs/02_requirement-playground/.
Every row must be traceable to the source text. Leave out metrics without a basis and mark what is still to be confirmed.
```

**1.7 Explore other questions interactively** (as needed) · [`playground`](skills/playground/README.md#example-prompts)

```text
Use `playground` to make an interactive single-file web page that helps me compare <topic to explore>.
I want to adjust these options: <option one, option two, option three>.
Show the effect of each change immediately, offer a few presets and generate a prompt I can copy.
It must not depend on an external network.
```

**1.8 Align with the customer through a prototype** (as needed) · [`build-frontend-prototype`](skills/build-frontend-prototype/README.md#example-prompts)

```text
Use `build-frontend-prototype` to make a clickable prototype from <location of requirement material>
so that the customer understands how <business process to discuss> will work in the future.
Do the overall design first, then the pages, with simulated data and no real back end.
Put the design record in docs/03_prototype-design/ and the pages in docs/04_frontend-prototype/.
Tell me how to open it, in which order to go through it and which assumptions are not confirmed yet.
```

### Step 2: Write the Basis for Development

Go in order and write the next document only after the previous one is confirmed.

**2.1 Write product requirements** · [`product-prd`](skills/product-prd/README.md#example-prompts)

```text
Use `product-prd` to turn <location of requirement material> and our discussion so far into docs/PRD.md.
State why we do it, for whom, what we do and do not do, and what counts as done, with a source for every requirement.
List uncertain points as open questions. Do not invent goals or metrics.
Keep it as a draft for now and list everything I have to decide in one place.
```

**2.2 Unify shared rules** · [`product-spec`](skills/product-spec/README.md#example-prompts)

```text
Use `product-spec` to turn the confirmed docs/PRD.md into docs/specs/product-spec.md.
Define the objects, states, rules and failure handling that several functions share, and link each one to the requirements and acceptance in the PRD.
Do not write technology choices. If you find a new requirement the PRD does not cover, tell me first instead of adding it.
List the meanings I need to confirm in one place.
```

**2.3 Split functions** · [`feature-spec-planning`](skills/feature-spec-planning/README.md#example-prompts)

```text
Use `feature-spec-planning` to split the functions from the confirmed PRD and product specification.
Show me the recommended split, dependencies and development order first,
and write docs/specs/feature-map.md after I confirm.
Only do the feature list. Do not expand the spec of each function yet.
```

**2.4 Choose knowledge retrieval** (as needed) · [`select-rag-architecture`](skills/select-rag-architecture/README.md#example-prompts)

```text
Use `select-rag-architecture`. The system must <questions to answer or content to look up>,
the material is in <location or description>, and the limits are <external transfer, latency, cost and so on>.
Give the recommended solution, the reasons, why others were not chosen and what would change the conclusion.
Start from the simplest solution that meets the requirement. Do not install anything or build an index yet.
```

**2.5 Choose how an Agent runs** (as needed) · [`select-agent-architecture`](skills/select-agent-architecture/README.md#example-prompts)

```text
Use `select-agent-architecture`. The business process is <short description of steps>,
where <which steps> need human confirmation and possible interruptions are <how long it waits, whether it restarts>.
First explain who does what, where state is stored and how to recover after a failure, then compare suitable solutions.
If plain code is enough, say so. Do not install any framework yet.
```

**2.6 Define the overall architecture** · [`build-fde-project`](skills/build-fde-project/README.md#example-prompts)

```text
Use `build-fde-project` to write docs/architecture/architecture.md
from the confirmed PRD, product specification, feature list and technology choices.
Explain how front end, back end, data, interfaces and runtime work together, and list what is still open so I can decide.
Mark it as confirmed only after I agree. Do not write product code yet.
```

### Step 3: Develop and Verify Function by Function

Repeat this for every function. Use 3.3 to 3.11 only when the function involves data or business concepts; finish them before writing code and put the conclusions into its plan.md. 3.12 is for the first function, while the project has no code yet. From the second function on, replace `build-fde-project` in the prompt with `maintain-project`.

**3.1 Expand one function** · [`feature-spec-planning`](skills/feature-spec-planning/README.md#example-prompts)

```text
Use `feature-spec-planning` to expand <feature ID, for example F001>: write spec.md, plan.md and tasks.md,
and design the acceptance cases with `project-evals`.
Base the plan on the real code and the settled architecture, and tell me first where the architecture is still open.
Run the pre-implementation check when you are done. Plan this one function only and do not write code.
```

**3.2 Design or add acceptance cases separately** (as needed) · [`project-evals`](skills/project-evals/README.md#example-prompts)

```text
Use `project-evals` to design cases from the acceptance criteria of <feature ID, for example F001>.
Save them in evals/ with input, operation and expected result.
Cover failures and boundary situations as well as the normal case.
Mark metrics without a basis as to be decided. Only design for now, do not run anything.
```

**3.3 Classify business data** (as needed) · [`classify-project-data`](skills/classify-project-data/README.md#example-prompts)

```text
Use `classify-project-data` to take stock of the file types in <location> first, then read the files one by one
and discuss with me how to classify them for the business need.
Ask me only one key question at a time, with your suggestion and reason.
Write the plan to docs/data-classification/classification-plan.md
and create the classification index after I confirm. Do not move, rename or copy the originals.
```

**3.4 Choose how to process data** (as needed) · [`prepare-business-data`](skills/prepare-business-data/README.md#example-prompts)

```text
Use `prepare-business-data` to check <location of material> and this machine,
and recommend a suitable way to parse and clean the data for <retrieval / analysis / modeling and so on>.
External transfer: <not allowed / only certain files / allowed>.
Explain reasons, limits, cost and what has to be installed.
Only give the plan for now. Do not install, upload or process anything.
```

**3.5 Convert documents** (as needed) · [`docling`](skills/docling/README.md#example-prompts)

```text
Use `docling` to convert <file path> to Markdown on this machine and save it in <output folder>.
Tell me whether it succeeded, how many pages there are and whether tables or images were lost.
If Docling is not installed, tell me first and do not install it automatically.
```

**3.6 Read long documents and scans** (as needed) · [`mineru`](skills/mineru/README.md#example-prompts)

```text
Use `mineru` to read <file path> on this machine and answer: <question>.
State the page of the answer. If the document does not say it, tell me so, and also tell me which parts you did not read.
Do not use remote parsing and do not upload the file.
```

**3.7 Parse complex layouts online** (as needed) · [`paddleocr-doc-parsing`](skills/paddleocr-doc-parsing/README.md#example-prompts)

```text
Use `paddleocr-doc-parsing` to parse <file path>, extract tables, formulas and text,
and save the result in <output folder>.
This file is approved for upload to the online service. Upload only this file and do not process others.
The token is set in an environment variable. Do not display it.
```

**3.8 Extract information from text** (as needed) · [`langextract-usage`](skills/langextract-usage/README.md#example-prompts)

```text
Use `langextract-usage` to extract <kinds of information> from <location of text>.
Every item must be traceable to its position in the original.
Show me one or two examples close to the business first, then try a small amount of text.
Use <a local model / an approved cloud model> and do not switch to another service.
List results without a position separately; they do not count as proven.
```

**3.9 Unify business concepts** (as needed) · [`build-ontology`](skills/build-ontology/README.md#example-prompts)

```text
Use `build-ontology` to build a first ontology from <data source> for <analysis goal>.
The main questions are: <question one, question two, question three>.
Data is read-only. Every concept needs evidence in the data; record it as a gap when there is none.
Ask me first when a business definition is unclear. Open the result page when you are done.
```

**3.10 View an ontology** (as needed) · [`explore-ontology`](skills/explore-ontology/README.md#example-prompts)

```text
Use `explore-ontology` to open the ontology this project currently uses
and tell me which questions it covers and which concepts lack evidence. Only look, do not change anything.
```

**3.11 Improve an ontology** (as needed) · [`evolve-ontology`](skills/evolve-ontology/README.md#example-prompts)

```text
Use `evolve-ontology` to improve the current ontology based on <location or time range of task records>,
focusing on <kind of question that works badly>.
Use quick mode first, 2 rounds at most. Explain the evaluation method and possible cost before the start and wait for my confirmation.
Replace the old version only when the new one is proven better without a clear regression.
```

**3.12 Start writing code** · [`build-fde-project`](skills/build-fde-project/README.md#example-prompts)

```text
Use `build-fde-project`. The spec.md, plan.md and tasks.md of <feature ID> are ready, so start implementing.
Run the pre-implementation check first, and write code in the order of tasks.md once it passes.
Tick a task only after it was really verified, then run acceptance with `project-evals` and record the results.
Do this one function only. Do not deploy or release.
```

**3.13 Run acceptance** · [`project-evals`](skills/project-evals/README.md#example-prompts)

```text
Use `project-evals` to run the acceptance cases of <feature ID>, preferring the project's existing tests.
Record the actual commands, results and unverified parts in docs/verification/.
Report failures as they are. Do not change cases or lower the standard, and do not change code yet.
```

**3.14 Fix a failed acceptance** (as needed) · [`maintain-project`](skills/maintain-project/README.md#example-prompts)

```text
Use `maintain-project`. The acceptance of <feature ID> failed, the result is recorded in <location>.
Find the cause before changing code, then run the failed and affected checks again.
Do not change cases, lower the standard or remove checks to make it pass.
If the requirement itself turns out to be wrong, tell me first.
```

### Step 4: Delivery and Later Changes

You will also use 4.3 to 4.6 again and again in daily maintenance.

**4.1 Overall acceptance before delivery** · [`project-evals`](skills/project-evals/README.md#example-prompts)

```text
Use `project-evals` for an overall acceptance across functions of everything in this delivery.
List item by item what passed, failed, was not run or is blocked by the environment, and explain the basis.
```

**4.2 Prepare delivery material** · [`deliver-project`](skills/deliver-project/README.md#example-prompts)

```text
Use `deliver-project` to prepare the delivery material for <scope and version>. The recipient is <customer / operations / next developer>.
Include delivery overview, acceptance results, how to run it, how to use it and handover items, in docs/delivery/.
State honestly what failed, was not verified or is missing, and do not describe complete material as accepted by the customer.
Work locally only. Do not send or deploy anything.
```

**4.3 Handle a problem reported by the customer** (as needed) · [`maintain-project`](skills/maintain-project/README.md#example-prompts)

```text
Use `maintain-project` to fix this problem: <customer's words or symptom>.
Read the related customer material in Raw/ first, reproduce the problem and find the cause, then list the other places that share this code.
After the fix, verify new and old functions and write the record to docs/verification/.
Do not overwrite files that were already delivered. Do not release yet.
```

**4.4 Change or add a function** (as needed) · [`maintain-project`](skills/maintain-project/README.md#example-prompts)

```text
Use `maintain-project`. I want to change <current behavior> to <expected behavior>.
Tell me what it affects and which trade-offs I have to decide before you change anything.
Update the related documents and acceptance cases, and change only what I asked for.
```

**4.5 Accept again after a change** (as needed) · [`project-evals`](skills/project-evals/README.md#example-prompts)

```text
Use `project-evals`. The change just completed is <change>.
Find the affected cases, keep their IDs, update what needs adjusting and run them again.
Results that are unaffected and whose input did not change can be kept; mark outdated ones.
Expected results may change only because a requirement changed, never to make a check pass.
```

**4.6 Delete, change in bulk, send or release** (as needed) · [`maintain-project`](skills/maintain-project/README.md#example-prompts)

```text
Use `maintain-project` to prepare <deletion / bulk change / sending / release> of <objects>.
Check the business agreements first, list the affected objects and their number, make a backup, and write a recovery command that can be run as it is.
Stop when everything is prepared and wait for my confirmation before executing.
```

### Several Steps in One Prompt

**From zero to the first function**

```text
Use `build-fde-project` to create the product project <folder name> from the material in Raw/.
The one-sentence positioning is <positioning>.
Complete requirement material, PRD, product specification, function split and technology choices in order, then implement the first function and get it through acceptance.
Stop whenever a document needs confirmation and list everything I have to decide in one place.
Stop when the first function passes acceptance.
```

**A requirement changed**

```text
The customer asks for a change: <change>. Their message is in <location>.
Determine first which level it affects: product scope or acceptance, rules shared by several functions, one function, or only the implementation,
and tell me which documents, functions and acceptance cases have to change.
After I confirm, update from top to bottom: scope with `product-prd`, shared rules with `product-spec`,
one function with `feature-spec-planning`, code with `maintain-project`.
Keep the existing IDs and do not change unaffected content.
```

**Take over a colleague's unfinished work**

```text
I am taking over <colleague's unfinished work>. The handover notes are in <location>.
Check first whether this computer has related old sessions and read them with `read-session-context` if so.
If there are none, say so and use the handover notes, the code and the material in Raw/.
Do not simply accept progress and conclusions from the notes. Run the tests yourself, then compare with the latest customer material.
List point by point "what the notes say, what is actually there", then finish the rest with `maintain-project`.
```

### When You Write Your Own Prompt

State five things in this order; that is enough in most cases:

```text
Use `<skill name>` to <what to do>.
The material is in <location>, put the result in <location>.
<What must not be touched>.
<What to ask me first>.
Stop at <which step>.
```

## The 27 Skills

Click a name for details: when to use it, how, what you get and its limits.

**Entry and continuation**

| Skill | Purpose |
|---|---|
| [fde-workflow](skills/fde-workflow/README.md) | entry: which step you are at and what comes next |
| [read-session-context](skills/read-session-context/README.md) | reads old sessions to continue earlier work |

**Step 1: Understand the problem**

| Skill | Purpose |
|---|---|
| [build-fde-project](skills/build-fde-project/README.md) | start of a new project: folders and project skeleton |
| [prepare-requirement-materials](skills/prepare-requirement-materials/README.md) | creates folders for customer originals |
| [normalize-project-requirements](skills/normalize-project-requirements/README.md) | turns customer material into a basis with sources |
| [understand-business](skills/understand-business/README.md) | asks step by step when the business is unclear and writes the understanding down |
| [understand-existing-system](skills/understand-existing-system/README.md) | helps you understand an existing system |
| [review-project-requirements](skills/review-project-requirements/README.md) | board of pain points, features and effects for your own check |
| [playground](skills/playground/README.md) | a web page to adjust and look at |
| [build-frontend-prototype](skills/build-frontend-prototype/README.md) | a prototype the customer can click through |

**Step 2: Basis for development**

| Skill | Purpose |
|---|---|
| [product-prd](skills/product-prd/README.md) | product requirements document |
| [product-spec](skills/product-spec/README.md) | objects, states and rules shared by several functions |
| [feature-spec-planning](skills/feature-spec-planning/README.md) | splits functions and writes specs, plans and tasks |
| [select-rag-architecture](skills/select-rag-architecture/README.md) | chooses knowledge retrieval |
| [select-agent-architecture](skills/select-agent-architecture/README.md) | chooses how an Agent runs |

**Step 3: Development and verification**

| Skill | Purpose |
|---|---|
| [project-evals](skills/project-evals/README.md) | turns acceptance criteria into checks, runs and records them |
| [maintain-project](skills/maintain-project/README.md) | changes existing projects: functions, defects, feedback, data operations, releases |
| [classify-project-data](skills/classify-project-data/README.md) | classifies business data together with you |
| [prepare-business-data](skills/prepare-business-data/README.md) | chooses parsing, cleaning and extraction |
| [docling](skills/docling/README.md) | converts many document types to Markdown or JSON |
| [mineru](skills/mineru/README.md) | reads long documents and scans with exact references |
| [paddleocr-doc-parsing](skills/paddleocr-doc-parsing/README.md) | parses complex layouts online, **uploads files** |
| [langextract-usage](skills/langextract-usage/README.md) | extracts information from text with a large model |
| [build-ontology](skills/build-ontology/README.md) | builds one shared description of business concepts (an ontology) |
| [explore-ontology](skills/explore-ontology/README.md) | views an ontology, read-only |
| [evolve-ontology](skills/evolve-ontology/README.md) | improves an ontology with real tasks |

**Step 4: Delivery**

| Skill | Purpose |
|---|---|
| [deliver-project](skills/deliver-project/README.md) | material somebody else can take over |

Overall acceptance before delivery uses `project-evals`, feedback afterwards `maintain-project`.

## What Your Project Will Look Like

```text
<workspace>/                   start the Agent here
├── AGENTS.md                  project rules, shared by both platforms
├── CLAUDE.md                  the single line @AGENTS.md
├── .agents/  .claude/         installed skills
├── Raw/                       customer originals, read-only
└── <product project>/
    ├── docs/
    │   ├── 01_...  02_...  03_...  04_...   requirements -> board -> prototype design -> prototype
    │   ├── PRD.md
    │   ├── specs/                   product specification, feature list, three documents per function
    │   ├── architecture/
    │   ├── verification/            verification records
    │   └── delivery/                delivery material
    ├── evals/                       acceptance cases
    └── <source code>
```

Folders are created when needed, not as a pile of empty ones at the start. Existing projects keep their structure.

IDs connect everything: requirement `REQ-001` -> shared rule `PSC-001` -> function `F001` -> acceptance `AC-F001-001` -> task `T001` -> check result. From any of them you can get back to the customer's need.

The complete conventions are in [conventions.md](skills/fde-workflow/references/conventions.md).

## Rules That Always Apply

**You are asked separately every time before the following**, even when you have already requested it:

- production release
- sending messages or files to outsiders
- deleting data or rewriting it in bulk
- paid calls
- writing to external systems

Before asking, it finishes preparation that affects nobody: looks up the business agreements, lists affected objects and makes a backup.

Other rules:

- **Customer originals are not changed.** `Raw/` is read-only.
- **Delivered files are not overwritten.** The new result is saved separately.
- **The customer's scripts and configuration are not changed directly.** You get a proposal first.
- **"Use sensible defaults" has limits.** It covers defaults inside the original task, not extra functions.
- **No experiments on real data.** If it was touched by mistake, it is restored and you are told.
- **Not verified is written as not verified.** A successful build or a page that opens is not acceptance.
- **Nothing is made up.** Metrics, dates and customer opinions without a basis are written as "to be confirmed".

The Agent follows these rules; they are no technical barrier. Keep the platform's own permission prompts for important operations instead of allowing everything.

## Installation

### Common Commands

```bash
python3 scripts/install_skills.py <workspace>                      # both platforms
python3 scripts/install_skills.py <workspace> --platform claude    # Claude Code only
python3 scripts/install_skills.py <workspace> --platform codex     # Codex only
python3 scripts/install_skills.py <workspace> --dry-run            # show what would happen, write nothing
python3 scripts/install_skills.py <workspace> --check              # check whether it is up to date
python3 scripts/install_skills.py <workspace> --update             # update to this version
```

| Option | Effect |
|---|---|
| `--skills a,b` | install only some, separated by commas |
| `--mode copy` | a separate copy per platform instead of links |
| `--no-rules` | do not write `AGENTS.md` and `CLAUDE.md` |
| `--scope user` | install into the user folder for all projects; no workspace path needed |

### Which Files Change

- `skills/` and `vendor/` are installed into `.agents/` (Codex) or `.claude/` (Claude Code). With both platforms, `.claude/` contains links to `.agents/`; without permission to create links, it copies.
- A section "Which skill to use when" is written into the workspace `AGENTS.md` between the marker lines `fde-routing:begin` and `fde-routing:end`. Content outside the markers is not touched. Do not edit the text between them; the next installation overwrites it.
- For Claude Code it makes sure `CLAUDE.md` contains the line `@AGENTS.md`.
- Skills that do not belong to this package are not touched.

When an installed skill differs from this package, the installation stops and lists the conflicts. `--update` replaces them, **including changes you made there**.

### Why the Workspace Rather Than the User Folder

With many skills installed, the platform may show only names without descriptions, and automatic matching stops working. In trials skills were used reliably mainly because of the section in the workspace `AGENTS.md`. `--scope user` does not write it and is therefore less reliable.

## Optional Functions

The core process works without them.

| Function | Needs | Notes |
|---|---|---|
| The three ontology skills | the `evo-semantic` service | [INSTALL.md](vendor/evoontology/INSTALL.md). Python standard library only, no network |
| Document parsing | Docling, MinerU or PaddleOCR installed separately | see their READMEs. This package has instructions only, no programs or models |
| Extraction with a large model | LangExtract plus a model or key | [details](skills/langextract-usage/README.md) |
| Automatic check before finishing | a configured hook | [project-integration.md](skills/maintain-project/references/project-integration.md) |
| Reading old Codex sessions | the `codex` command | [details](skills/read-session-context/README.md) |
| Format check of evidence | `pip install jsonschema` | used by one script of `prepare-business-data` |

Set keys and tokens as environment variables yourself; never paste them into the conversation.

## Trial Results and Known Limits

Almost all scripts have automatic tests; only the two board generators do not. What matters more is whether the Agent follows the rules on a real task, so 16 cases were tried as well.

### What Was Tried (as of 2026-12-16)

The trials were run with the original Chinese edition. This English edition is a translation of it: its scripts, templates and tests were changed together and all automatic tests pass, but the trial cases were not repeated in English.

| Part | Status |
|---|---|
| Changing an existing system (paths D, E) | tried most, 10 cases. Most passed on both platforms, the rest partly. Details in [maintain-project](skills/maintain-project/README.md#limits-and-trial-results) |
| Understanding the business, assessing material (path B) | 2 cases. Claude Code passed (one only after revision), Codex partly |
| Advice only (path A) | 1 case. Claude Code passed, Codex partly |
| Continuing an old session | 1 case. Claude Code passed with deviations; Codex was blocked because the test environment could not read history |
| New project from PRD to acceptance (path C) | 1 case. Claude Code passed after revision; Codex stopped at the PRD draft and was not re-tested |
| Delivery (path F) | 1 case. Claude Code failed first and passed after revision; Codex partly, not re-tested |
| Prototype, board, technology selection, document parsing, ontology | not tried separately |

The method has limits too: Claude Code ran headless with scripted answers, Codex with sub-agents, and there is no record of a real person in the conversation. Some cases were used to revise the rules afterwards, so passing them again proves less.

### Known Limits

- After a rule change, old wording in the specs of other functions may not be updated; search once afterwards.
- New projects get many documents; even a small tool can end up with dozens of KB.
- Page changes have not been verified in a real browser yet.
- There is no ready-made evaluation set or scoring template for the quality of AI answers.
- The process ends at delivery; there is no tool to track use and business effect after launch.

## FAQ

**The Agent does not use these skills. What can I do?**
Check that it was started in the **workspace folder** and that `AGENTS.md` has the `fde-routing` section. If it still does not work, name the skill: `$name` in Codex, `/name` in Claude Code.

**Does it work with an existing project?**
Yes. Install it in the folder above the project or in its root and say what to change. It keeps the existing structure and does not ask for a PRD first.

**Do I have to go from beginning to end?**
No. Most of the time you need only one or two skills.

**Can I use both platforms together?**
Yes. There is one set of rules in `AGENTS.md` and one set of skills, and one platform can even read old sessions of the other.

**Special characters are garbled on Windows?**
Pass JSON with `--file` instead of a PowerShell pipe. The script refuses garbled input with a hint.

**What is the `.fde/` folder?**
Temporary records of runs, listed in `.gitignore`. The formal verification results are in `docs/verification/`.

**What should I watch for when removing only one platform?**
With both platforms, `.claude/` contains links. Remove only the link itself and do not delete files inside it, or the originals in `.agents/` will be gone too.

**Does data in my documents leave my computer?**
The scripts of this package send nothing to the internet. The Agent processes what it reads in the way of its platform. `paddleocr-doc-parsing`, `--remote` of MinerU and cloud models upload files, and you are asked before they are used.

## Maintaining This Package

```text
├── README.md               this file
├── skills/                 one folder per skill
│   └── <name>/
│       ├── SKILL.md        for the Agent, takes precedence
│       ├── README.md       for people
│       └── references/ scripts/ assets/   as needed
├── vendor/                 local material and services used by skills
└── scripts/                installer and tests
```

Run the tests:

```bash
python3 scripts/run_tests.py                  # all
python3 scripts/run_tests.py product-prd      # one skill
python3 scripts/run_tests.py installer        # installer and README prompts only
```

When you change something:

1. General methods go into skills; customer facts, business rules, brand and names go into each project's `AGENTS.md`.
2. After changing a `SKILL.md`, change the `README.md` next to it. This is not checked automatically.
3. Numbered prompts in this file are identical to those in the README of the skill; change both. The tests point out which prompt and line differ.
4. The validators recognize documents by their headings and field names. When you change a heading in a template, change the validator, its tests and the references together.
5. Run the tests afterwards and note what changed and why.
6. Automatic tests only prove that scripts are not broken. After changing rules, try a real task in a new session, one that was **not used to tune the rules**.
7. Skills from upstream keep their original text; compare with the fixed version when updating.

## Sources and Licenses

| Content | Source | License |
|---|---|---|
| `skills/docling` | docling-project/docling | MIT |
| `skills/mineru` | opendatalab/MinerU | Apache-2.0 with additional terms (MinerU Open Source License) |
| `skills/paddleocr-doc-parsing` | PaddlePaddle/PaddleOCR | Apache-2.0 |
| `skills/langextract-usage` | google/langextract | Apache-2.0 |
| the three ontology skills, `vendor/evoontology` | ruc-datalab/EvoOntology | MIT |
| `vendor/existing-system-methods` | Matt Pocock Skills, Superpowers, GitHub Spec Kit | MIT |
| `build-frontend-prototype/references/emil-design-eng.md` | see [provenance.md](skills/build-frontend-prototype/references/provenance.md) next to it | MIT |

`UPSTREAM-LICENSE` in each upstream skill folder is the original license. The fixed versions of the four parsing and extraction skills are in [upstream-skills.json](skills/prepare-business-data/references/upstream-skills.json), those of the method material in `vendor/existing-system-methods/SOURCES.json`. Read each license before redistribution or commercial use. MinerU in particular: an online service offered to others must state that it uses MinerU, and above a certain number of users or revenue a separate commercial license is needed.
