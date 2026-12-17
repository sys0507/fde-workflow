# Choosing the Implementation and Technology

Form the overall design of requirements, functions and pages first and settle how related information and results appear together, then choose implementation and components. Multi-page HTML shares business objects, data and meaning of states as well; scenarios do not get separate applications. A business name does not require an administration back end, and a component library does not require its usual sidebar, statistic cards, tables and forms. References from the user and the presentation intent take precedence.

## Default and When Others Apply

| Scenario | Choice | Reason and limits |
| --- | --- | --- |
| New; mainly browsing, steps, filters, dialogs and preset results | multi-page HTML + shared CSS + necessary native JavaScript | default; single pages are not split, no npm or build step |
| Native pages need easier preview, module dependencies or a build | Vite on top of HTML/JavaScript | Vite supports native JavaScript and several HTML entries; it does not bring React |
| Many states that affect each other, complex editing or dragging | React or another framework by concrete need, then a component library if needed | state what it saves compared with native code; "enterprise system" or a table is no reason |
| Existing application or prototype | keep implementation, framework and component library | keep entries, theme and state; the new default triggers no migration |

This is a choice for the demo, not for the product. An implementation named by the user takes precedence. Do not set up a complete project for possible later reuse or extend the scope to show what tools can do. All routes follow the folder `docs/04_frontend-prototype/`.

All routes decide page space, browsing and continuity by the [product design method](product-design.md) first. Pagination, filter, sorting, necessary local scrolling and return context are not exclusive to component libraries; native HTML implements the chosen experience too, with arrays and a little session state.

## Default HTML Route

- Decide page responsibility by future use. Use relative links for real page changes and in-page interaction for dialogs, drawers, expanded content and updated results; business scenarios are no slides.
- Shared CSS unifies color, type size, spacing and feedback, and simulated data is maintained in one place. With many pages reuse structure by actual repetition without a general component platform.
- Pass only object, selection and working context this round needs across pages, such as filter, sorting and page number; use URL parameters when they suffice and `sessionStorage` only when session state is needed, with a reset. Restore the necessary position on return; a reload should not lose the work. One demo needs no business database or state library.
- Preview with a local static HTTP server; with external JSON or modules, `file://` is not the default way. Write the start into the prototype README and reuse existing tools.
- Watch shared structure and state across pages. When maintaining them clearly costs more than a framework, explain the evidence and change the implementation.

## Components When a Framework Is Needed

With a framework still implement only the interaction the demo needs. The following libraries need not be installed when the skill is used for the first time.

### shadcn/ui

- It is a tool and component system that adds component source to the project, not a service to deploy.
- The CLI can choose the underlying implementation for new projects. The optional example in [INSTALL.md](../INSTALL.md) pins Radix; existing projects follow `components.json` and the actual source.
- Add only components the pages need, such as `button`, `dialog`, `input`, `table`, `select`, `sheet`; names and API follow the current official documentation.
- `table` does not bring business filters, pagination or sorting. Simple demos derive them from arrays; for complex tables combine a table library by the official Data Table guide.
- Adjust semantic color variables and component combinations instead of writing separate visual rules per page.
- Do not assume from old examples that `asChild`, controlled props or table APIs are the same in every implementation and version.

### Ant Design

- Install `antd` in a React project and use components as needed; no separate UI service is deployed.
- Consider it when the experience really depends on ready-made complex tables or forms, with theme and layout from the design record; a few tables or inputs are no reason.
- Do not bring in Ant Design Pro or a back-end framework for a few prototype pages.

## Adding Dependencies by Need

- Routing: HTML pages have addresses and browser back/forward, so no router is needed; frameworks choose by actual page addressing.
- State: preset content and necessary front-end state first; with React use state/context; no complete state management to imitate a real system.
- Tables, charts, dragging and animation libraries: add them when pages really need them. Emil's method does not require an animation package.
- Next.js, a database, server APIs, Figma, v0, paid model APIs or MCP are not needed by default.

## References and Versions

Start and optional installation are in [INSTALL.md](../INSTALL.md), the actual checks in the [verification record](validation.md). Plain HTML needs no dependency list or lockfile; keep configuration and lockfile only with dependencies. Check the official documentation before upgrading; one verification does not promise compatibility with all later versions.

- [shadcn/ui with Vite](https://ui.shadcn.com/docs/installation/vite)
- [shadcn/ui components](https://ui.shadcn.com/docs/components)
- [shadcn/ui Data Table](https://ui.shadcn.com/docs/components/data-table)
- [Ant Design with Vite](https://ant.design/docs/react/use-with-vite/)
- [Getting started with Vite](https://vite.dev/guide/)
- [MDN: JavaScript modules and local preview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- [Official Codex front-end design workflow](https://learn.chatgpt.com/use-cases/frontend-designs)
