# Verification Record of the Workflow

Date: 2026-09-28. The first verification covered the structure of the skill, the React installation that was then the default and basic component interaction. Later revisions and checks are recorded below. No customer prototype was created and no customer process was accepted.

The workflow now aims at discussing future use, and the default is HTML, shared CSS and necessary JavaScript. The React installation, build and component checks below are kept as evidence for the optional route only; they prove neither the new default, the quality of a prototype nor aligned requirements.

## Environment

| Item | Version |
| --- | --- |
| System | macOS |
| Node.js / npm | 24.16.0 / 11.13.0 |
| shadcn CLI | 4.21.0 |
| React / React DOM | 19.3.0 |
| Vite / TypeScript | 8.3.1 / 6.0.3 |
| Tailwind CSS | 4.3.3 |
| Radix UI | 1.6.7 |
| Test tool | Playwright 1.58.2, separate Chromium 145.0.7632.6 |

## Installation and Build

Run in a temporary folder:

```sh
npx --yes shadcn@4.21.0 init --template vite --base radix --preset nova --no-monorepo --name prototype-smoke --yes
cd prototype-smoke
npx --yes shadcn@4.21.0 add dialog --yes
npm run build
npm run dev -- --host 127.0.0.1 --port 5178 --strictPort
```

Result: project and Button/Dialog components were created, TypeScript and Vite builds passed and the local service started.

The CLI rejected `--preset radix-nova`; the valid options are `--base radix --preset nova`, which INSTALL.md uses. `style: radix-nova` in the generated configuration is not the CLI option.

The generated `vite.config.ts` uses `__dirname`, and Vite warned that a future native configuration loader will not support it. Build and run were not blocked, and the scaffold was not rewritten for this warning.

## Basic Interaction

The temporary example used one demo task, React memory state, Button and a controlled Dialog with confirm, cancel and reset. It only verified the technology and is no business template of this skill.

The built-in Browser was unavailable, so a separate test browser was used, without the system Chrome or an existing login.

| Operation | Observation |
| --- | --- |
| Open the page on desktop | title, state and button are shown correctly |
| View, then cancel | the dialog closes, the state stays "to be confirmed" |
| View, then confirm | the dialog closes, the state becomes "confirmed", the button is disabled |
| Refresh the page | back to "to be confirmed" |
| Open with Enter, close with Escape | the dialog closes and focus returns to the button |
| Reset demo data | back to "to be confirmed" |
| 390 x 844 narrow screen | the dialog is inside the viewport, no horizontal overflow |

All automatic assertions passed without uncaught runtime errors. Screenshots at 1280 x 800 and 390 x 844 were looked at by a person; the narrow one after the CSS animation finished, with complete text and operations.

## Skill and Scope

- The frontmatter passed `quick_validate.py` of `skill-creator`.
- Internal Markdown links, interface metadata, the checksum of Emil's file and portability were checked.
- Emil's original was byte-identical to the chosen local source and has the MIT license and source note.
- The then-default React route was verified on macOS. Windows, the Ant Design route, optional skills/MCP and the result of a complete business design were not tested.
- Temporary project, dependencies, build output and screenshots were cleaned up and the service stopped before delivery; the skill does not contain them.

This record describes the scope of this verification and promises nothing about later changes of registry or scaffold. An actual project still needs the review of its prototype by this skill.

## Folders 01-04

Added on 2026-09-28: the stage folders of new projects were fixed under `docs/`, with 03 as design record and 04 directly as the front-end project, and the three skills for requirements, board and prototype were synchronized. Only the default changed; existing customer material and projects were not moved.

- All three skills passed the frontmatter check; actual document links and interface metadata passed. Links to future projects in example blocks were not checked as current files.
- In a new temporary workspace `docs/` was created by `INSTALL.md`, and the same shadcn CLI version with `--name 04_frontend-prototype` initialized successfully there.
- The project was directly in `docs/04_frontend-prototype/`, without an extra application folder in the workspace root or a second one nested in 04; source, component configuration, lockfile and dependencies were in the right place.
- Components and build options did not change, so the evidence above was reused. The temporary project was cleaned up.

## Focus on Discussing the Experience

2026-09-28: after user feedback on a trial prototype, goal, procedure, completion criteria and design template were revised: requirements and presentation intent as input, key pages designed by future scenarios, necessary simulated interaction to support the discussion, and no complete system or functional closure as default goal. Folder names 01-04 stayed.

Only skill documents and references were revised and checked and the copy in the test workspace synchronized; no prototype was changed, generated again or built. The effect still has to be shown by actual use and feedback.

## HTML Default

2026-09-28: the default for new prototypes became multi-page HTML, shared CSS and necessary native JavaScript, synchronized in the main procedure, INSTALL.md, output list, stack selection and design template. React, component libraries and Vite remain options for concrete needs; folder names 01-04 and the rule for existing projects are unchanged.

- The skill passed `quick_validate.py`; 15 actual relative links in the six documents passed. Interface metadata and Emil's original were unchanged.
- On macOS / Python 3.9.6 the static preview command of `INSTALL.md` was checked in a temporary folder with the relative path `docs/04_frontend-prototype/` and the free port 61020. Entry page, a second page with query parameters, CSS and JavaScript returned the expected content over HTTP.
- This check ran no JavaScript, browser interaction or visual review and does not prove state across pages, page design or the effect of the discussion; the Windows form was not run.
- The temporary service was stopped and files removed. No customer prototype was changed, no dependency installed and no business page generated.

## Expressing the Business

2026-09-28: a method was added that guides scenarios and information by customer problem, requirement and visible business result and keeps jargon, slogans and the assistant's steps out of the interface. It limits design thinking and expression and does not require the relation to appear as buttons, dialogue or explanation; design template, output notes, example prompts and review questions were synchronized.

Structure and 12 relative links in the four documents passed, and rules and template were re-read to confirm that no particular interface form is forced. Only skill documents changed; whether customers understand directly still depends on later reviews and feedback.

## Overall Design of the Prototype

2026-09-28: the overall design role of 03 was strengthened: requirements, shared business objects, cooperation of functions, page entries and responsibilities, shared states and results. Representative scenarios detail and test one system, may be parallel, cross or start at different entries, and separate flows no longer replace an overall design. 04 keeps the HTML default and consistent information across related pages.

Only the main rules, design template, output contract, INSTALL.md, stack selection, metadata and this record of `build-frontend-prototype` were changed, not the later PRD, Product Spec, Feature and back-end process or a customer prototype.

Structure, 15 relative links in five documents and metadata passed; rules were re-read to confirm that no single linear process, common queue or fixed page form is forced. No new prototype was generated.

## Final Review Before Actual Tests

2026-09-28: input, overall design, presentation, simulated feedback and completion criteria were reviewed and two rules added: without a narrowed scope the prototype shows all main functional directions provided, and known gaps, unreachable entries and contradictions must be fixed instead of being marked as not verified. The review record names entry, observed result and status per core requirement.

- Structure, 15 relative links and metadata passed. This checked consistency of rules and template, not a generated prototype.
- The test workspace still had an older version. Before synchronizing, the files were compared with the earlier baseline and had no independent changes. Only this skill was updated.
- New prototypes default to HTML, existing projects keep their stack. Distinguish the two when testing.

## Product Design Method

2026-09-28: after reviewing actual pages and feedback, global material on product form, front-end design and design review was read and the included `product-design.md` added. Main procedure, design template, output contract, INSTALL.md, stack selection, metadata and provenance were synchronized.

- Added page space and information architecture, number of records and pagination, page and local scrolling, return context, comparison and the next step; coverage of all requirements, the HTML default and folders 01-04 stayed.
- Small fixed lists are not forced into pagination, and applications are not limited to one screen, a fixed sidebar or cards; page purpose and presentation intent of the user stay. Complete back-end contracts, full administration back ends and extra approvals of the source skills were not adopted.
- `quick_validate.py` passed; 24 relative links and anchors and the metadata passed. Procedure, guide and template were re-read so that design decisions, simulated interaction and review items match.
- Only skill documents changed; no customer application was generated or changed and no browser review of a new prototype was run. The design effect is to be confirmed by the user's next actual generation; checking documents does not replace it.
