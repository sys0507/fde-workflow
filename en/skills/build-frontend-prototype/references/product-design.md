# From a Business Need to a Usable Application Interface

Use this after the overall business design and before implementing key pages, for prototypes and for first builds and local iterations of production applications. Pages the user explicitly wants for explanation, marketing or a big screen are designed for their own purpose. This guides the product experience and does not decide technology, back-end ability or delivery scope. "Design record" means the project's front-end design or the related Feature Plan; a prototype uses `design.md` in 03, a production project needs no extra prototype folder.

## 1. Derive Page Responsibility from Daily Work

Determine the users' tasks, frequency, shared objects and usual amount of information. Keep known facts and design assumptions apart: without an actual number of records, write down the assumption used for the design; a few demo rows are no upper limit.

Define a page by "what work do users come here to complete", then decide information and operations. A list finds and filters, a detail page explains and handles one object, a comparison shows differences, a workbench supports continuous work with feedback. One page may combine related responsibilities, but one card per function does not replace layout design.

Application, explanation and marketing pages are organized differently. Application pages show current object, state, available operations and results first; explanation pages may follow reading order. HTML, a single page or simulated data is no reason to turn a system into a long explanation.

Keep all core requirements and object relations of the overall design. Representative scenarios test one system; do not drop other main functions in scope to perfect one case.

### Determine the Business Names Users See First

Before menus, titles, buttons and details, check names, numbers and meaning of states of the main objects in the material, and note "source field or agreement -> displayed name -> purpose of the number" in the design record. Reuse existing business vocabulary; do not build a complete glossary or ask about names with a clear basis.

- **Names have a basis**: take them from the customer's words, master data or confirmed definitions. When the register lists `EQ-17` as "Packaging Line 2", the device list and issue title show "Packaging Line 2" first, and the number distinguishes and traces. Do not guess a business name from a code; without a name show "device name to be verified" with the original number. Names invented for a prototype are simulated content, recorded as such.
- **Distinguish the purpose of identifiers**: order, ticket and batch numbers users really search by may stay the primary label. Internal database IDs, run IDs, field keys and project codes are no business names. Show rarely used technical information such as version or extraction method on demand; pages for technical staff keep necessary terms. Not every number or abbreviation is forbidden.
- **Name by task**: navigation, tabs and main actions say what users view or handle. Do not copy names of APIs, Features, tables or the assistant's reasoning stages. "Facts and conditions" or "result backflow" do not become menus because the internals are layered this way; "delivery preparation" or "update order progress" may fit the scenario. These are examples, not fixed replacements.
- **States are more than a literal translation**: explain with the object whether `pending` waits for inspection, approval or a reply. Express waiting for approval, approved and executed separately. Calling "generate a suggestion" "arrange shipment" makes a false promise. Name, effect of the button and observable result must match.
- **One concept stays consistent along the journey**: check directly related names in lists, details, selectors, graph nodes, proposals and records. Keep displayed name and stable identity apart, explain history by its version, and keep original evidence and source fields; do not rewrite facts with a global text replacement.

## 2. Decide Space and Interaction Before Components and Visuals

Describe key pages in the design record with a sketch, table or text:

- **Main work area**: main task, information and results that must be seen together, and the place and space they take. Keep what a judgment and operation needs close together; important conclusions should not be squeezed into a narrow sidebar while the main area shows explanations.
- **Navigation and context**: how users know where they are and which object is current, and how they reach related work and return. Keep global navigation, in-page switching or an object summary as needed, without a fixed sidebar or workbench.
- **Supporting information**: when evidence, history and details are needed and whether they sit beside, expand, open in a drawer or on a page. Do not hide what must be compared often in dialogs, or spread long material that is rarely read across the main area.
- **Interaction model**: which actions change the selected object, the filter range or the business result; what stays and what must update after switching. Button name, nearby text and actual result say the same thing.

A structure must explain how it helps to complete the task. Tables suit scanning or comparing records by the same dimensions; cards suit objects with their own structure or direct operations; split views suit work that needs context; separate details suit one object. Choose by task; none is mandatory.

### Design Tabs and Destinations Together

Consider tabs when one object has several fairly independent reading or handling tasks. Information that must be compared stays in one view, and simple forms or short details need no tabs. Neither pile everything onto a long page nor add tabs to every link for the sake of completeness.

- Divide by user task, for example "usage plan / maintenance records / related material" for an asset, not by back-end modules. Number, names and groups come from the business, not from some sample with five tabs.
- Name, key state and necessary main action stay as object context. The default tab serves the most common task. "View inspection record" opens that record or tab, and after "Add record" the new record is visible; do not always jump back to an overview or make users search again.
- Note main entries in the design record: **where to click -> which object/page/tab -> what can be seen or done -> where closing/returning leads**. Decide by task which object, tab and filter are restored after refresh, back/forward and returning to the list; no particular state storage is prescribed.
- When iterating, check original links and direct callers; provide a destination or explain the alternative for real old links or bookmarks. Renaming a tab must not change object identity, business state or saving.

Relation graphs and other special views are designed by purpose too: show existing objects and relations and distinguish semantic relations, source links and connections to verify. Selecting, dragging, zooming and editing relations are different abilities. A read-only graph may support viewing and moving, but must not show dead controls that suggest creating business relations. Screenshots or styles of reference projects do not replace a review with this project's data and interaction.

When a reference is needed, look at real product pages with a similar task or samples from the user and extract concrete solutions and when they apply. Record sources really viewed; what was not viewed was not researched. References resolve concrete uncertainty in layout or interaction; no fixed number of competitors, double themes or several visual rounds is required.

## 3. Design Lists by Number of Records and How They Are Found

Orders, tasks, attachments and other collections grow with use. For the main lists of this round define fields, default order, how to find a record and how to browse beyond the viewport, with only filters and operations related to the task.

| Use | Design choice |
| --- | --- |
| Growing business records that need exact finding, checking or returning | usually pagination with necessary search, filter and sorting; do not spread all records into one long page by default |
| Few options or records with a clear upper limit | may be shown completely with the range noted in the design record; no useless pagination |
| News or timelines for continuous reading | load more or continuous loading, with a way to find and return; not the default for all business lists because it is easier |

With pagination, set a sensible page size, navigation and current range. Page number, range and total match the filtered result; when only "there is a next page" is known, do not invent a total. After a filter changes, return to a valid page instead of an empty one. Search, sorting and pagination work on the same result, not just on buttons or numbers.

Show the chosen browsing with representative records: with pagination one can really go to another page and open an object there; masses of meaningless data are not needed. A prototype may use simulated records. A production project uses actual data and interface contracts, and simulated pagination does not replace a promised ability.

Row height, column width and priority of fields support quick scanning. Keep fields that identify the object and serve the current decision, and move long descriptions to a suitable detail place instead of ever taller rows or tiny text. For long lists consider a fixed header, and fixed operations must not cover content.

## 4. Divide Viewport and Scrolling

Check business focus, main operation and context of the first screen at the agreed size. Applications may scroll, but users should not cross large unrelated areas again and again to find filters, the current object or the next operation.

State whether the page scrolls as a whole or the record or evidence area scrolls locally, and why. Long texts may scroll as a page; for continuous work keep necessary navigation, filters or an object summary. Do not lock every page to one screen or give every card its own scrollbar.

For proposals to compare, key differences should be easy to find in one view with details on demand. Several large stacked cards with the same fields do not support comparison by themselves.

## 5. Keep Working Context and Continuity

- Opening an object from a list and returning keeps the filter, sorting, page and reasonable position the task needs. What is restored after refresh or back/forward follows this round's design. Use URL, a little session state or the browser's own abilities; add no storage layer for browsing state.
- The same object keeps identity and business result across pages, tabs and roles. A new fact updates directly affected reasons, conditions, next steps and evidence, not just a status label.
- A "next step" on the page must lead somewhere fitting: planned items lead to role and work; unplanned ones are visible as such and offer a way to start or add what this round needs; when an external party acts, state who and what is awaited. Do not lead users to an empty list and back.
- When one prototype shows several roles, make clear as which role operation and result are seen; no real login is needed. Distinguish choosing a proposal, confirmation by a role, acceptance and business result as needed; not every step gets a "confirm and record" dialog.
- Interaction uses the meaning of the future business. Simulation stays in 03 and README; "after clicking, the system will show ..." is no description for every action. Explain only consequences and conditions that affect the current decision.

For example, a user opens an order on the second page of a filtered list, compares options and creates a warehouse task. After the warehouse has checked, the judgment on the order and related conditions update, and the user returns to the same place in the list. This illustrates continuity and context; projects need not have these roles or steps.

## 6. Check the Design with Tasks, Not with Complete Content

Check what directly relates to this round's design first, without a complete state matrix:

| Question | Observable evidence |
| --- | --- |
| Does the page support the current work | page and object can be recognized, main task and necessary operations found without a long explanation |
| Do names come from the business and identify enough | names and numbers match a representative source; missing names were not guessed, states not mistranslated; the same object is recognizable in directly related entries |
| Are detail groups and destinations sensible | main links open the expected object and tab; the result is visible after saving; shared context, return and the agreed refresh behavior are right |
| Can records still be found when lists grow | find a record with the chosen pagination or loading; range and count are right; for small fixed lists check the assumed limit |
| Does the structure support judgment | key conclusions are legible at the target size; differences can be compared without paging through long content |
| Can work continue after returning | enter details from a non-initial list state and return; filter, page and position are kept |
| Does the next step lead on | follow a next step the page offers to fitting work or a clear waiting state |
| Do changes affect related judgments | the result shows consistently in directly related pages, conditions and later items |
| Does a special view keep its promise | a graph shows nodes/edges supported by the source and the offered selecting, dragging or viewing works; read-only display is not presented as editing relations |

Correct design and pages from actual observation and re-check only what is affected. When the user reviews personally, provide the applicable paths and mark what was not checked instead of forcing browser automation. Keep real observations and parts still to be tested by the user apart in the existing `verification.md`.

This guide reorganizes suitable ideas from reviewed global design material into a prototype method; see [provenance](provenance.md). It does not depend on installing or running those skills.
