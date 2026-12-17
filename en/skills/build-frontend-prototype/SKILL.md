---
name: build-frontend-prototype
description: Use AI to turn customer requirements, communication records and presentation intent into a clickable experience prototype that helps both sides discuss how a future system solves the business problem. Forms the overall business and information architecture first, then designs page space, list browsing and continuity of work, and reviews them with simulated interaction. For aligning requirements, demonstrating solutions and iterating on feedback; a complete system or production capability is not the goal, and no PRD, UI design or architecture is required first.
---

# Aligning Future Use with an Experience Prototype

**A prototype is a tool for both sides to discuss how the system will be used.** It must show directly: who enters the system in which situation, what they see and do, how the system responds, where they go next and what they get in the end. AI speeds up design and generation; the goal of this discussion decides how complete it has to be.

Express the experience the user and the customer want to present first. Organize requirements into a set of functions and pages that work together, then test this design with scenarios. Do not turn each requirement or single flow into an isolated small application, and do not extend it into full back-office modules, business state machines or management forms. The technology only has to support the overall experience of this round; simulated results can be preset.

**The implementation may be simple, but the future way of working must be designed carefully.** Pages for daily work consider how users find records, compare information, process one after another and return to their work. HTML or a few samples are no excuse for stacking feature cards and explanatory text.

## Expressing the Business

**The customer should understand from the business situations and results on screen which problem the prototype solves and which need it answers.** This guides design choices; it is not a fixed interface form.

- Organize scenarios, content and priority of information by the customer's real roles, business objects, difficulties and expected improvement. For each main scenario you can state the requirement behind it, the problem to solve and the handling or result visible in the prototype. Note the relation briefly in the 03 design record; requirements and pages need not match one to one.
- Show value through representative business content, key differences, before/after changes and results. Feature names or slogans such as "efficiency", "empowerment" or "closed loop" do not replace this, and effects or simulated numbers without a basis are not real achievements.
- The relation to requirements guides design and review. It does not call for a "pain point - requirement - value" area, requirement IDs, buttons or a dialogue on the page. Static presentation, comparison, workbench, list or interactive flow are all possible. Add interaction only where the business experience needs it, and keep the presentation the user asked for.
- Page language uses business objects, tasks, actions and states the customer knows, without packaging jargon, empty slogans and unnecessary model terms. Professional words of the customer's industry and technical names that really help may stay; do not apply a list of banned words mechanically.
- Check the source of the main business names before the first generation. Equipment, material and so on that has a name must not show only an internal code. Keep business numbers users really use and their original basis; never guess missing names. Naming and detail navigation follow the [product design method](references/product-design.md).
- The assistant's analysis, reasoning and design steps stay in the work process and design record and never become structure or copy of the business interface. "First understand the problem, then go to the next step" does not replace concrete business content; when the business really has an order, express that concrete order.

For example, an order fulfillment scenario can show the affected orders, missing material, effect on delivery dates and the result of handling them, so the customer understands how the system helps with delivery risk. It needs no button or chat that explains "what the requirement is". This only illustrates the design idea and prescribes no page structure.

## Input and Folders

- Input is existing requirement files, decisions from conversations and how the user wants to present it, with reference pages or a focus. Format and amount of material are no hurdle. When the presentation is open, propose a concrete direction from the context first.
- No PRD, detailed UI design or back-end architecture is required. Components, simulated rules and process assumptions of the prototype do not automatically become the formal system design.
- Read project instructions, given material and directly related existing pages first. Deliver the design when only design is wanted; when a prototype is authorized, complete the demo and necessary checks. Ask only about questions that would really change the goal or core experience and that the context cannot answer; add no fixed approvals per stage.
- Use folders 01-04 of the workspace as described in [folders and output](references/output-contract.md). 01/02 are existing requirement input, 03 holds design and review records, 04 the clickable pages. Without 01/02 use the given material directly; do not organize it again or create empty folders.

Read [INSTALL.md](INSTALL.md) when preparing the preview for the first time, and [stack selection](references/stack-selection.md) when choosing an implementation or adding a dependency. Sources of third-party methods are in [provenance](references/provenance.md).

## Step 1: Decide What to Align with the Customer

Read material by task and separate expressed requirements, confirmed decisions, our proposed presentation and assumptions to discuss. Keep real business boundaries and invent neither facts nor confirmation.

Settle briefly:

- Who uses the system, in which concrete situation they start and what is inconvenient now.
- Whether this is an application page for daily work, a page for presentation or another clear form. For system pages also find out how often the main task occurs and how many records there are; record unknowns as design assumptions.
- How we want users to complete this in the future, what the system does for them and where they judge or act.
- What the customer should understand, compare or confirm this round, such as order of operation, information, form of results, handover between roles or scope of functions.
- Which scenarios must be shown for that and what stays out for now.

Gather the requirements and the board provided for this round, keep sources and mark core requirements, related requirements and what stays out. Do not pick one flow that is easy to demonstrate and forget other core requirements. Choose the depth by value for the discussion and the user's request; full business modules for every requirement are not the default.

When the user asks for an overall prototype from the requirements without narrowing the scope, all main functional directions provided are part of the overall design and necessary presentation. Simulated data and implementation depth may be simplified, but do not drop core requirements or cut their relations on your own. A local iteration handles only what the user named and what it directly affects.

## Step 2: Form the Overall System Design

Use the [design record template](references/design-template.md) and explain in the same `docs/03_prototype-design/design.md`:

- **Requirements and functions**: how related requirements form functions with business meaning and which functions share information or support each other. Every core requirement of this round has a place and a visible result. Do not use the requirement list as the menu or force one page per requirement.
- **Business objects and roles**: which objects users handle together, how they relate, and what each role looks at, adds or decides. Different functions use the same name, meaning and current state for the same object. Describe only relations the experience needs; do not design a database or back end.
- **How functions work together**: which are used alone, which run in parallel, cross or depend on each other, and how results affect other work and earlier judgments. Not all work is one pipeline, and related functions must not keep unrelated results.
- **Pages and entries**: overall entry, responsibility of pages and access to related work by how users work, so related functions appear together in a suitable business context. Overall design does not mean putting everything on one page or presupposing a single queue, sidebar, workbench or dialogue.
- **Shared states and results**: which information, pages or roles a key change affects, which states must be kept apart, and which business result users finally get. Detail only what affects understanding this round; no complete state machine or every exception.

Short text, a table or a diagram is enough. Before implementing pages, this record must make clear where requirements belong, the overall structure, how functions work together and the effect of key changes. When something cannot be explained, complete the design or mark an assumption first; more menus do not hide a gap.

Once the structure is clear, choose representative scenarios to detail and test it, including several entries, handovers between roles or changes across functions that really exist in the design. Scenarios may be parallel, cross or return to existing work; they are ways of using one system, not separate products. When the operation must be explained, write a short storyboard:

**Triggering situation -> information the user sees -> user action -> system feedback/result -> next step or end.**

For each step give role, page, actual input and visible result, and how it uses or changes information of the overall design. For presentation without input or action record only information and result; do not add operations to fill the storyboard. At the end state what came of the original business problem and which conditions remain. One completed item does not mean the whole business goal was reached.

Separate user actions from system work. What the requirement expects the system to organize, search, analyze or generate can be shown with preset results. Do not change it into a process where users fill in every field and click "Save" to save implementation effort. Conversely, when people must judge or confirm, the prototype must not show the system doing it on its own.

"Build the prototype with AI" does not mean the product is a chat interface. Requirement and presentation intent decide between dialogue, workbench, list, step-by-step guidance or other forms.

## Step 3: Design Page Space, Interaction and Visual Expression

**Before designing system pages, read and apply the [product design method](references/product-design.md)** to turn business relations into page responsibility, main work area, supporting information, list browsing, scrolling and continuity of work. For a local change read only the related part and do not redo unrelated pages.

After structure and interaction are decided, read and apply [Emil's design method](references/emil-design-eng.md) to polish component feedback, motion and details where it applies. It replaces neither information architecture nor product interaction design and requires no animation library.

Record briefly in `docs/03_prototype-design/design.md`:

- The role of each page in the overall system, which requirements and related functions it carries, what the first screen must make clear and where necessary operations and results are.
- Spatial structure and priority of information: what must be visible together, what stays and what expands on demand; how the chosen form supports the task, not only component names.
- Number of records or an assumption for main lists, how to find records, default order and pagination or another way of browsing; how page scrolling and local scrolling are divided. Few samples are no reason to omit the list design real use needs, and not every list needs pagination.
- How to move forward, return and hand over between pages; which working context is kept on return, and which work or waiting state follows the next step the page offers.
- Which actual tasks group the details and whether tabs are needed; which object, page and tab main links/buttons lead to and what is visible after saving, closing or returning. Do not force simple tasks into tabs or copy back-end modules or a fixed sample layout.
- The concrete presentation: key content, sample copy, form of results and necessary page sketches. "Simple, modern, best practice" is not enough to guide generation.
- References or brand requirements from the user, and consistent type scale, contrast, density, spacing and necessary feedback. Design for the actual display size; small text, pale text or decorative whitespace must not hide the point.
- States and branches that affect this experience. Detail only what changes the user's judgment, without a complete matrix of empty, error, loading and permission states.

Business pages use language future users understand. Requirement IDs, prototype assumptions, implementation limits and review records stay in 03 and are no main navigation or permanent wall of text. Business numbers, document numbers and source positions users work with stay as the task requires. Missing information, evidence and approval conditions that affect the current judgment are shown where they matter. An additional explanation page is fine when the user asks for it, separate from business pages.

Keep one modest demo mark; not every action should explain how the prototype works. When an existing prototype is adjusted, record what is directly kept, added, replaced or removed this round.

## Step 4: Support the Experience with the Least Implementation

Choose the implementation after the page design is clear. **New prototypes default to multi-page HTML, shared CSS and the necessary native JavaScript**, without initializing React or installing a component library. Do not split pages when one is enough. Design page navigation, dialogs, drawers and local updates by future use; not every action is a page change.

Keep technology and entry of an existing prototype; a changed default is no reason to migrate. Consider React and similar only when the chosen experience has many linked states, complex editing or dragging and a framework clearly saves effort, and note the reason in the design record. Vite can be used for preview and building as needed. Trade-offs are in [stack selection](references/stack-selection.md). Prototype technology does not decide the formal product, and a component library does not replace page and experience design.

Create the demo project in `docs/04_frontend-prototype/` or update the one existing project:

- Use representative simulated content, preset results and little front-end state. Scenarios may be preset and results deterministic; no real analysis, scheduling or approval engine is needed.
- Build pages from the same overall design with shared business objects, simulated data and meaning of states. A key change appears consistently on directly affected pages and results, not just as one changed state or success message. Preset before/after scenarios are fine; a production data model, complete CRUD, state machine or cross-role management system is not the goal.
- Forms ask only for what future users really have to provide in this step. Do not add recorder, evidence number, approval, log or several confirmations just to look complete.
- Express permissions or business constraints that affect understanding, without building real authentication or a process engine; preset identities, scenarios or results are enough. Never describe proposed rules in the prototype as confirmed by the customer.
- Functions outside the demo may be absent or clearly marked as not detailed this round. Do not use dead buttons as if they worked, and do not extend the scope so that every menu works.
- Maintain simulated data in one place and keep related objects consistent. Interaction within a page uses memory first; across pages pass only what the scenario needs through URL parameters or session storage, so earlier choices are not lost. With session state offer a simple reset, do not promise that a refresh restores everything, and build no persistent business data layer.
- Search, filter, sorting and pagination that you chose really work on the simulated records. Use enough content to show the browsing and keep the necessary context on return. Dead pagination controls or a sample with only one screen do not represent a designed list.
- Keep basic accessibility, clear feedback and necessary focus/close behavior, and respect reduced-motion settings.
- No real back end, business interfaces, keys, database or external actions, and no complete product specs or architecture for this prototype.

## Step 5: Review Against the Goal of the Discussion

Check where requirements belong in the overall design first, then go through representative scenarios as a future user and check whether the functions make sense together:

1. Does every core requirement of this round appear concretely, and can the customer see from business content and results which problem is solved? State what was not detailed; feature names or slogans do not count.
2. Are entries and responsibilities of pages clear, and do related functions work together in one business context? Are information and state consistent when the same object is opened from different entries, the role changes or the user returns? Check only situations that are part of the design.
3. After a key handling or changed condition, do related pages and judgments reflect the result? Is there a break where an item is handled but related business information stays the same? Keep unmet conditions; a closed item is not a reached business goal.
4. Can the situation, the system's response, existing results and necessary actions be understood without a long explanation, and is user work distinct from system work? Do not add buttons or a dialogue just to pass the review.
5. Check list browsing, scrolling, comparison, return context and the next step that apply, using the [review items of the product design method](references/product-design.md#6-check-the-design-with-tasks-not-with-complete-content). Can users continue their work, or have they only read a set of cards?
6. Is key information legible, do layout and copy support the experience, and has packaging jargon, the assistant's steps or the simulation been presented as a user process?
7. Can the customer point out where organization, cooperation of functions, process or presentation differ from expectation? Are proposals and confirmed requirements kept apart?

Then do the minimal technical check that supports the demo: open the page in a local preview and check resources, links, demo paths of this round, necessary return and recovery, and consistent choices when state is passed across pages. Run build or type checks only when such tools are used; do not add a toolchain to a plain HTML prototype. Check the agreed display size; check mobile only when the mobile experience is being discussed. This does not extend into full regression, load tests or acceptance of all business rules.

Prefer the built-in browser of the host (such as the Browser in Codex, the browser of the Claude Code desktop app or a configured browser MCP) or a separate browser the project allows. When the user wants to review personally or without browser automation, deliver the entry and demo path and mark what was not checked; do not run automation anyway. When no tool is available, say so and do not invent what was seen.

Record in `docs/03_prototype-design/verification.md` by core requirement the actual entry, observed business result and operation, necessary checks and unverified items; "the whole chain passed" is not enough. A successful build does not prove that the prototype communicates clearly, and the assistant's review does not replace the customer's confirmation. Correct problems really observed and re-check only what is affected.

## Step 6: Iterate on Feedback

Find out first whether the difference concerns the requirement, the organization of functions, the future process, the presentation of information or the visuals. When shared objects, relations or states are involved, update the overall design first and then the directly affected pages; local feedback changes only its content. Do not turn every piece of feedback into a new module or more fields.

Record the actual source of feedback, the experience concerned, the revision and confirmation status in the same `design.md` and update the same demo project. Without customer feedback keep points open; do not invent approval or wait for feedback before delivering the finished demo of this round.

## Deliver and Stop

Deliver the demo entry, a short path through it, the design and scenarios in 03, and page source with start instructions in 04. The README names the folder to run in, how to begin, what is simulated and how to reset. Design and project link to each other.

When core requirements of this round have a place in the overall prototype, related functions and results agree, pages and operations support representative work, and necessary checks are done or marked as not done, deliver and wait for feedback. **An overall experience that can be discussed is the completion criterion; implementing the complete system is not the goal of this skill.** A finished page, a passed technical check or one demo does not mean that functions were delivered, the technical solution was decided or the customer accepted it.

A known missing core requirement, an unreachable necessary entry or contradicting results do not meet the criterion. Fix them first instead of listing them as "not verified". When the user reviews personally or tools are unavailable, a version for review can be delivered, with "not checked" and "problems found" kept apart.
