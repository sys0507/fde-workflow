# Template for the Prototype Design Record

This record serves decisions in the discussion: how the system will be used and what both sides want to see. Fill it in by the actual task; it does not become a PRD, architecture or complete business spec. Keep what has not been discussed as to be discussed.

## Goal and Input of This Round

- Users and situation: who has which problem and where they start.
- Purpose of the pages, frequency of the main task and usual number of records: separate daily application and presentation. Mark numbers or habits without a basis as design assumptions; the number of samples does not replace them.
- Questions to align: process, information, system response, form of results or scope of functions.
- Presentation intent: how the user wants to show it, references, clear preferences or decisions; write the rest as proposals.
- Sources: requirement files, communication records and current instructions with confirmation status and conditions.
- Scope: scenarios to show this round and what stays out.
- Coverage: when an overall prototype was requested without narrowing the scope, all main functional directions provided appear. Leaving out core content needs a basis in the scope, not implementation effort.
- Paths: document root (usually the product project root), design record and the one demo project, by default `docs/04_frontend-prototype/`; for an existing project its actual location.

## Overall System Design

Organize the requirements of this round into one product experience before detailing scenarios. Use short text, a table or a diagram; no separate document per item is needed:

- Main users, the business objects they share and their relations; what each role looks at, adds and decides.
- How functions are grouped and work together, which share information and which are independent or parallel; not just a feature list.
- Overall entry, page responsibilities and access to related work; how context is kept when the same object is opened from different entries.
- Shared names, meaning of states and definition of results; which states must not replace each other.
- Basis for names of the main objects: source term/field -> displayed name -> purpose of the number. Separate source facts, missing names and simulated names, and do not guess an official name from an internal code.
- Which functions, pages or roles a key change affects, where the result is visible and which conditions are still open.

Check requirements with the following relation. Similar items may be merged, but keep sources and what was not detailed:

| Customer problem and requirement | Function and how it works with others | Shared business object | Where it appears | Business result shown this round / not detailed |
| --- | --- | --- | --- | --- |
| cite the entry or source position | what they solve together; not directly a menu name | use the common name | page or business context | what changes visibly or which answer the customer gets |

The relation is for design review. It need not appear on the page, and requirements, functions and pages need not match one to one. "Collect requirements" does not mean one queue or all functions on one page.

## Representative Scenarios

Choose ways of use to demonstrate and check within the overall structure. Scenarios may be independent, parallel or cross. Entering from different places, another role continuing or returning after a condition changed all use the objects, relations and pages above; no separate system per flow.

Describe trigger, cooperation of functions and business result of each scenario briefly. When the operation must be explained, list steps:

| Step / role | Situation and page | What the user sees and does | System response and visible result | Next step | What to confirm with the customer |
| --- | --- | --- | --- | --- | --- |
| by actual scenario | concrete entry and situation | actual information and action | how the result appears | return, hand over or end | experience question of this round |

Mark user actions and system work; without an operation write only information and result. Explain the effect of key changes on other information, and keep open conditions and responsibility at the end; a closed item is not a completed business. Detail only branches that affect understanding.

## Pages and Presentation

Record the actual choices for key pages by the [product design method](product-design.md) in short text, tables or sketches. Pages need not share one layout or a complete form.

- Responsibility of each page, requirements and related functions, main information, result and necessary operations; no controls without a need.
- Space and hierarchy: main work area, navigation or object context, supporting information; what must be visible together and what expands. Explain how the structure supports the work instead of listing elements or stacking cards.
- Lists: number of records with basis or assumption, key fields, default order, way of finding, pagination or other browsing with the reason. With pagination give page size and range feedback; a small fixed list may be shown completely.
- Viewport and scrolling: display size, focus of the first screen, page or local scrolling; whether key information, filters and operations are easy to find and how comparison is supported.
- Relations and return: which object, filter, sorting, page or position is kept when opening details, changing tabs and returning; which related content a result updates.
- Detail groups and destinations: which tasks need tabs, what is shown together, what is the default; main link/button -> object/page/tab -> visible result -> where closing/returning leads. Record actual choices without preset tabs.
- Continuity: which item, role or waiting state the next step leads to; planned and not planned are distinct, and "next step" does not end in an empty list and the previous page.
- Sample copy and form of results: express operation and result with business content; no simulation script or implementation notes in the main user flow.
- How content, priority, key differences or results show the business problem and expected improvement without jargon or slogans and without the assistant's analysis steps. The relation needs no extra area, button or dialogue.
- References and visual choices: how type size, contrast, density, layout and feedback help understanding.
- After structure and interaction are decided, how Emil's method is applied to feedback and motion; visual details do not replace the product design above.
- When iterating, what is kept, added, replaced and removed this round, without designing the whole system again.

## Simulation and Assumptions to Discuss

- Implementation: HTML, shared CSS and necessary JavaScript by default. Note the reason when an existing stack is kept or a framework is added, without choosing the product technology.
- Which content uses preset data, results or scenario switches and which operations need a little front-end state.
- How simulated records show the chosen browsing and length of content; how search, filter, sorting, pagination and range stay consistent instead of being decoration.
- How pages share simulated objects and data, how key changes stay consistent where directly affected, which information is passed across pages and when the initial state returns; no production data model.
- What is a confirmed requirement and what is our proposal for process or presentation; which differences affect the customer's understanding.
- Notes on simulation stay here and in the README; the business interface shows only what users need in the current step.

## Demo Path and Questions to Discuss

Check that core requirements appear concretely in the overall design, then describe by scenario where to enter, what to do if needed and what should be visible. Check cooperation of functions, consistent information across entries, and that key changes show on related pages and judgments. The customer should recognize the problem and expected result from the presentation; this needs no extra interaction or explanation.

Add applicable operation paths: open a record from a filtered list or a later page and return, compare key differences, follow the next step to a handover, look at related judgments after a change. Check scrolling, legibility and continuous operation at the target size, not only whether content exists. Do not add paths the design does not have.

After the actual review, record entry, observed result and status by core requirement in `verification.md` with observations of the paths above. Mark what was not checked; when the user tests personally, provide the paths. Fix known gaps, unreachable entries and contradictions; "the flow passed" or "to be verified later" does not replace that.

Add a relative link to the project README after implementation; when only designing, record the planned location without linking files that do not exist.

## Feedback and Revisions

Record only feedback really received: source, scenario, opinion on process or presentation, revision of this round and what is still open. Keep "checked by the assistant", "seen by the user" and "confirmed by the customer" apart.
