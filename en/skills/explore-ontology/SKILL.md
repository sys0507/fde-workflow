---
name: explore-ontology
description: Explore ontology questions, grounded concepts, evidence, actual task results and evolution outcomes in a read-only interactive version explorer.
---

# Explore Ontology

Render all ontology versions as one standalone, offline, single-file interactive
HTML explorer (Results & questions / Content / Schema / Tool views), with in-page version switching
and side-by-side comparison across all three layers. Difference highlighting can
be toggled without changing the compared versions. The operation is strictly
read-only.

## Workflow

1. Resolve the workspace input: default is the current project's
   `.evoontology/`; use an explicit path when the user provides one. The Core
   accepts an exact workspace, a `.evoontology` container, or a project root.
   It uses the requested version to discover one matching nested workspace at
   any depth. If multiple workspaces match, report the candidates and ask for
   the exact path instead of guessing.
2. Resolve the initially shown version: default `active` (the version referenced
   by `active.json`). An explicit `ontology_vN` changes only the initial page
   selection and never changes `active.json`; every available version is embedded.
3. Call the `evo-semantic` MCP tool `visualize_ontology` (the single rendering
   entry point), passing the absolute workspace input and optionally `version`
   and `open_browser`. Do not run
   `python -m evoontology.visualization`.

4. `presentation:"codex"` (name kept from upstream) only starts a loopback
   preview server and returns html_path and browser_url; it never opens an
   external browser. In Codex desktop call visualize_ontology with
   presentation:"codex" and open_browser:false, then open browser_url with the
   available open_in_codex tool using target:{type:"browser",url:browser_url},
   placement:"right". In Claude Code (or another host) use the same call and open
   browser_url with the host's browser tool (desktop browser pane, Chrome extension
   or a browser MCP). Reuse the preview tab when available. If no browser tool is
   available, return the URL and HTML path explicitly; do not claim the page
   opened. For an explicitly requested external browser use
   presentation:"external". No browser is opened twice.

The `evo-semantic` MCP server ships in `vendor/evoontology/`; registration for
Codex and Claude Code is described in `vendor/evoontology/INSTALL.md` of this
workflow package.

## Boundaries

- Do not implement HTML generation inside this skill; all rendering lives in
  EvoOntology Core (`evoontology.visualization`).
- Never modify Build, Evolve, Runtime, `active.json`, `versions/`, or any
  other ontology/evolution state.
- Errors stay explicit: workspace not initialized, no active version, the
  requested version does not exist, or multiple nested workspaces match.
  Broken references only produce warnings; graph objects are never fabricated.
- Content edges follow the semantic model: solid Semantic Relations connect
  Terms, while dotted Structural References attach Mapping, Constraint, and
  Evidence records according to schema reference rules.

The Results & questions page distinguishes semantic coverage, observed execution
and independent evaluation. Click a question to highlight its associated semantic
objects. Terminal run summaries show provenance-labelled metrics and public task
replays; no reserved validation cases are exposed. Missing reports or executions
remain explicit empty states. Never fabricate examples to fill the page.
