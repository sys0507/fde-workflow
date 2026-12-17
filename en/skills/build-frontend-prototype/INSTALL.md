# Installation and Use

With the help of AI this workflow turns customer requirements, communication records and the way you want to present them into a clickable experience prototype, so both sides can discuss how the system will be used. First settle the goal of the discussion and organize requirements, business objects and functions into an overall design; then define page space, list browsing, scrolling and continuity of work, and review it with representative scenarios and simulated feedback. Single flows do not become isolated small applications, and a complete system is not the goal. Requirement files are sufficient input; no PRD, UI design or back-end architecture is needed first.

**New prototypes default to multi-page HTML, shared CSS and the necessary native JavaScript.** No React project, component library or npm build is needed. The implementation serves this round's experience and does not decide the technology of the product; an existing prototype keeps its stack.

## 1. Prepare the Environment

| Item | Requirement | Purpose |
| --- | --- | --- |
| Coding Agent | Codex or Claude Code that can open the local project | read the skill, design, write code and run checks |
| Browser | the host's built-in browser (Browser in Codex, browser of the Claude Code desktop app or a configured browser MCP) or an existing browser test environment | look at pages and walk through the chosen scenarios |
| Local static preview | an existing tool first, for example `http.server` of an installed Python 3 | a local address for HTML, CSS and JavaScript |

Python, Node.js or a particular server are no general precondition; check which preview is available first. Node.js, a package manager and network access are needed only for optional routes such as Vite or React. No database, back end or design tool account is required.

## 2. Put the Skill into Your Project

The installer in the package root, which installs the whole workflow, is recommended (see the package `README.md`). To install this skill alone, copy the complete `build-frontend-prototype` folder with inner folders and license to the place for your platform:

```text
workspace root/
├── .agents/skills/build-frontend-prototype/   # Codex
├── .claude/skills/build-frontend-prototype/   # Claude Code (same content when both are used)
├── Raw/                                       # requirement originals, existing location
└── <product project>/                         # document root: everything from requirement to prototype is in its docs/
    └── docs/
        ├── 01_normalize-project-requirements/ # existing requirement material
        ├── 02_requirement-playground/         # existing requirement board
        ├── 03_prototype-design/               # goal, experience design and review records
        └── 04_frontend-prototype/             # clickable demo, source directly inside
```

`.agents` and `.claude` are hidden folders; on macOS `Command + Shift + .` shows hidden files. The skill contains only text rules and notes, no dependencies or runtime. `agents/openai.yaml` is interface data for Codex; Claude Code ignores it.

Start the Agent in the workspace root. Codex calls it with `$build-frontend-prototype`, Claude Code with `/build-frontend-prototype`, and both also match by description. When it is not in the skill list after installation, reopen the project or restart the Agent; if necessary tell the Agent to read the `SKILL.md` there. When the Agent starts in a sub-folder, install the skill where that folder finds it or use a user-level installation; not every outer parent folder is discovered.

The four numbers stand for responsibilities of stages. A prototype can start from three requirement files you provide directly; 01/02 need not be created first. Run only stages with an actual task and create no empty folders. The file list, existing projects and connections between stages are in [folders and output](references/output-contract.md).

The product design method and Emil's design method are included: the first guides information architecture, space and operation, the second polishes component details. No other global design skill, personal global configuration or UI/UX tool is needed. To upgrade, replace this one folder, so no copies with the same name exist at project and global level.

## 3. Start with the Goal and Presentation Intent

After preparing the requirement material, send this to the Agent started in the workspace root:

```text
Use build-frontend-prototype (Codex: $build-frontend-prototype, Claude Code: /build-frontend-prototype).
The customer should experience directly how the system will be used, so we can discuss whether process and presentation meet expectations.
Use the requirements, communication records and my ideas on presentation to decide first what to discuss this round,
and organize requirements, business objects, cooperation of functions, page responsibilities and shared states into the overall design of the prototype.
Follow the included product design method to define space, list size and browsing, scrolling and return context of the key pages,
so that users can find records, compare information and continue their work, then polish suitable details with Emil's method.
Detail representative scenarios inside the same system,
show every core requirement of this round concretely, and keep information and results of related functions and pages consistent.
Complete a clickable demo with simulated content and necessary interaction. Do not develop a complete system.
The customer should understand from scenarios, priority of information and results which problem is solved and which need it answers.
Avoid jargon and empty slogans, and do not turn this design requirement into explanations, buttons or a dialogue on the page.
New prototypes use HTML, shared CSS and necessary JavaScript. Explain the reason when an interaction really needs a framework.
Put design and review records in docs/03_prototype-design/
and the demo source in docs/04_frontend-prototype/, and complete the necessary run and scenario review.
Requirement material: your relative path.
Presentation or focus: your ideas or references. If you have none yet, propose a concrete direction from the requirements.
```

When you want to see only the design first, add "only the overall design this round: create the design record only, no project and no implementation code". For an existing project name its code folder; the workflow checks it and keeps its stack.

## 4. Default Output and Preview

The Agent creates `index.html`, business pages by responsibility, shared styles and scripts directly in `docs/04_frontend-prototype/`. An example is in [folders and output](references/output-contract.md). No scaffolding is needed, and no `src/`, `package.json` or build configuration is created in advance.

Start a static server from the **document root** (usually the product project root). With Python 3 installed, for example:

```sh
python3 -m http.server 5198 --bind 127.0.0.1 --directory docs/04_frontend-prototype
```

Open `http://127.0.0.1:5198/` and stop with `Ctrl+C`. When the port is in use choose another one and change the address; do not stop services of other projects. On Windows with the Python Launcher replace `python3` with `py -3`; this Windows form has not been run yet. Without Python use an equivalent static server you already have.

This command is only a local static preview. Use HTTP when JavaScript modules or external JSON are loaded; double-clicking the HTML file may not work. Review page changes, resource paths and necessary state across pages by actual experience. A plain HTML prototype has no build command.

## 5. Share and Run Again

Provide the 03 design record and the 04 prototype folder together. Keep HTML, shared CSS/JavaScript, resources actually used and `README.md`, which names the folder, the verified way to start, the order of the walk-through, what is simulated and how to reset. Recipients start the static preview with the same instructions; `npm ci` is not needed.

Provide `package.json`, the lockfile and run configuration only when dependencies were really added. Configure ignore rules before dependencies, build output or test files appear. `node_modules/`, `dist/`, caches, recordings and browser profiles are not delivered as prototype source.

## 6. Optional: When Tools or a Framework Are Needed

Decide by [stack selection](references/stack-selection.md). Vite can be used alone for preview and building of native HTML/JavaScript without React. Before using npm tools, check that Node.js and the package manager meet the required version, then install only what is needed according to the official documentation.

The following React/shadcn route was verified earlier and is kept for cases that really need it. It is **not a default initialization step**. It was verified on macOS on 2026-09-28 with Node.js 24.16.0 / npm 11.13.0; current version requirements follow the official documentation. It has not been run on Windows.

### React and shadcn/ui

Only for new projects without prototype source where this route was chosen. Run it in the document root; `04_frontend-prototype` is the project root itself and is neither renamed nor nested:

```sh
node -e "require('node:fs').mkdirSync('docs', { recursive: true })"
cd docs
npx --yes shadcn@4.21.0 init --template vite --base radix --preset nova --no-monorepo --name 04_frontend-prototype --yes
```

This command was run. It creates a React/TypeScript/Vite project, configures Tailwind CSS, path aliases and shadcn/ui, and installs dependencies and the `button` component. It chooses Radix and the nova preset; `style` in the generated `components.json` is `radix-nova`. The CLI option is `--preset nova`, not `--preset radix-nova`.

Enter the new project and add components the pages need, for example the dialog used in the verification:

```sh
cd 04_frontend-prototype
npx --yes shadcn@4.21.0 add dialog --yes
npm run dev -- --host 127.0.0.1
```

Open the local address shown in the terminal, usually `http://127.0.0.1:5173`; when the port is in use the actual output applies. Stop with `Ctrl+C`. The new project is only a scaffold; the workflow still designs and implements the business pages.

Later, start from the document root with `cd docs/04_frontend-prototype` before the npm command, and return with `cd ../..`. The 03 design record always stays in `docs/03_prototype-design/` of the same document root; do not create another `docs/prototype/` inside the front-end project.

Do not create a folder with the same name in an existing project or overwrite configuration with `--force`. To add shadcn/ui to an existing React/Vite project, let the Agent check Tailwind, aliases and component configuration with the [official instructions](https://ui.shadcn.com/docs/installation/vite) and integrate incrementally.

### Building and Running This Route Again

Run in the front-end project `docs/04_frontend-prototype/`:

```sh
npm run build
npm run preview -- --host 127.0.0.1
```

`build` includes the TypeScript check; `preview` checks the build locally at the address shown in the terminal. This is no public release.

When sharing, provide the 03 design record and the 04 project with `README.md`, `package.json`, `package-lock.json` and source. Recipients run in `docs/04_frontend-prototype/`:

```sh
npm ci
npm run dev -- --host 127.0.0.1
```

Do not share or commit `node_modules/`, `dist/`, caches, recordings or browser profiles; check that `.gitignore` contains the folders really created. After deleting `node_modules/` and `dist/` rebuild them with `npm ci` and `npm run build`.

The CLI version is pinned, but scaffold and registry may still change upstream. Each prototype pins its result with its own lockfile. Do not replace it with `@latest` and then claim it was verified.

### Ant Design

An existing Ant Design project is kept. New prototypes choose this route only when the experience really needs ready-made complex tables or forms or the user names it; a table in an enterprise system alone is no reason. The shadcn initialization above is not run in this case.

The basic commands of the official Vite route, run from the document root with the same 04 folder convention. This route follows the official documentation only and was not completely installed or reviewed:

```sh
node -e "require('node:fs').mkdirSync('docs', { recursive: true })"
cd docs
npm create vite@9.2.1 04_frontend-prototype -- --template react-ts --no-interactive
cd 04_frontend-prototype
npm install
npm install antd@6.6.5
npm run dev -- --host 127.0.0.1
```

The Agent writes the components from the design record. Do not install two main UI component libraries to support everything.

## 7. Optional Tools

- **Official shadcn skill / MCP**: helps to find and add components but is no precondition. It was not written into user configuration. Install it when needed by the [skill documentation](https://ui.shadcn.com/docs/skills) or [MCP documentation](https://ui.shadcn.com/docs/mcp) and check the scope of the configuration.
- **Other UI/UX tools**: existing suitable ones can support style exploration and design review. They do not replace scenarios, design of key pages and review of the actual experience.

## 8. What Was Verified, and Sources

The earlier React route was checked on macOS: environment, adding components, build and basic browser interaction. Checks of the HTML default route are recorded separately in the [verification record](references/validation.md). Technical checks do not prove that a customer prototype communicates clearly or was approved. No customer prototype was generated again for this version, and Windows and optional tools not marked as run remain to be verified.

- [Codex project skills and discovery](https://developers.openai.com/codex/skills/)
- Skills section of the official Claude Code documentation (discovery of project-level `.claude/skills/` and user-level `~/.claude/skills/`)
- [shadcn/ui with Vite](https://ui.shadcn.com/docs/installation/vite)
- [Vite requirements](https://vite.dev/guide/)
- [Python static server](https://docs.python.org/3/library/http.server.html)
- [MDN: JavaScript modules and local preview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- [Ant Design with Vite](https://ant.design/docs/react/use-with-vite/)
- [Emil's original project and the local copy](references/provenance.md)
- [Product design method](references/product-design.md)
