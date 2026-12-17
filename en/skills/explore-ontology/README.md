# explore-ontology: look at an ontology without changing it

> This page is for people and was written for this workflow package. The Agent follows [SKILL.md](SKILL.md), which mainly keeps the upstream text.

Turns an existing ontology into a web page where you can see by question which concepts and evidence are used, switch versions and compare them side by side. It is read-only.

## When to use it

| Situation | Use |
|---|---|
| See what the ontology contains and on what evidence | this skill |
| Compare what changed between two versions | this skill |
| There is no ontology yet | `build-ontology` |
| You want to improve it | `evolve-ontology` |

## Before you start

- The `evo-semantic` service is connected; steps in `vendor/evoontology/INSTALL.md` of the package.
- The project has a `.evoontology/` folder with a published version.

## How to call it

Codex: `$explore-ontology`. Claude Code: `/explore-ontology`. For example:

- "Open the order ontology."
- "Compare v0 and v1, which concepts changed?"

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Open it**

```text
Use `explore-ontology` to open the ontology this project currently uses
and tell me which questions it covers and which concepts lack evidence. Only look, do not change anything.
```

**Compare versions**

```text
Use `explore-ontology` to compare <version one> and <version two>.
Explain which concepts were added, changed or removed and how the evidence changed.
Do not change the version in use.
```

## What you see

The page has four parts:

| Page | Content |
|---|---|
| Results & questions | concepts linked to each question, actual runs and evaluation results |
| Content | graph of concepts, mappings, constraints and evidence |
| Schema | structure of the content |
| Tool | available query tools |

All versions are in one offline HTML file. Without runs or evaluations these areas stay empty; nothing is made up.

## Common problems

| Message | Cause |
|---|---|
| The workspace is not initialized | nothing has been built with `build-ontology` yet |
| There is no active version | it was built but not published successfully |
| Several workspaces were found | name the exact path |
| The session has no such tools | the service is not connected, or no new session was opened afterwards |

## How it connects to other skills

Use `evolve-ontology` when you want to change something afterwards.

## Source, license and trial results

- Upstream: ruc-datalab/EvoOntology, MIT license, see `UPSTREAM-LICENSE`.
- It has not been used in a real session yet.

## Folder contents

Only `SKILL.md`, icons and the interface data for Codex. The page is created by the program in `vendor/evoontology/`.
