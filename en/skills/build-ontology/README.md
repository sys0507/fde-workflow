# build-ontology: one shared description of business concepts

> This page is for people and was written for this workflow package. The Agent follows [SKILL.md](SKILL.md), which mainly keeps the upstream text.

Think of an ontology as a business dictionary a machine can query: which concepts exist, which table and field they match in the data, how they relate, under which conditions they apply and on what evidence. This skill starts from your analysis questions and real data and builds the first version.

## When to use it

| Situation | Use |
|---|---|
| The same word means different things in different systems and the Agent keeps using the wrong definition | this skill |
| There is no ontology and you want a first version | this skill |
| A version exists and you want to look at it | `explore-ontology` |
| A version exists and you want to improve it | `evolve-ontology` |
| You only need a retrieval solution | `select-rag-architecture` |

When only a few fields must be matched, a mapping table is enough.

## Before you start

1. **Connect the `evo-semantic` service** (required). The steps are in `vendor/evoontology/INSTALL.md` of the package, with separate instructions for Codex and Claude Code. Open a new session afterwards and check that tools such as `publish_ontology_build` are listed. Without them this skill cannot be used.
2. Data with read-only access: a database or structured files.
3. Analysis questions you want answered. Without a list it works them out from requirements, history and data.

## How to call it

Codex: `$build-ontology`. Claude Code: `/build-ontology`. For example:

- "Build an ontology for our order fulfillment data, mainly to analyze causes of delay."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Build the first version**

```text
Use `build-ontology` to build a first ontology from <data source> for <analysis goal>.
The main questions are: <question one, question two, question three>.
Data is read-only. Every concept needs evidence in the data; record it as a gap when there is none.
Ask me first when a business definition is unclear. Open the result page when you are done.
```

**Check environment and scope first**

```text
Use `build-ontology` to check whether this session has the evo-semantic tools
and whether the project already has an ontology version, then tell me which data you plan to use and which questions it covers.
Do not start building yet.
```

## What it does

1. Settles data sources and goal and writes them into the project configuration.
2. Derives the concepts from the questions instead of translating the table structure.
3. Looks for evidence in the data. When several fields look right, it compares them instead of taking the first.
4. Writes five kinds of content: Term, Mapping, Relation, Constraint and Evidence.
5. Validates, publishes the first version and opens the result page.

Anything without evidence is recorded as a gap, not invented.

## What you get

A `.evoontology/` folder in the project with the first version `ontology_v0` and a page that opens offline.

An active version is never rebuilt or overwritten; you are referred to `evolve-ontology`.

## What you decide

- Business definitions, such as when "in transit" starts. A field name does not replace your confirmation.
- Which data may be accessed.

## How it connects to other skills

- Before: `prepare-business-data` (the data can be read correctly).
- After: `explore-ontology` to view it; `evolve-ontology` once there are real usage records.
- Write conclusions back into the architecture document or Feature Plan.

## Source, license and trial results

- Upstream: ruc-datalab/EvoOntology, MIT license, see `UPSTREAM-LICENSE`.
- On 2026-11-30 the service was started on Windows and listed 29 tools. No complete ontology has been built in Codex or Claude Code yet.
- A passed structure check does not mean analysis results are accurate.

## Folder contents

| File | Content |
|---|---|
| `references/ontology-schema.md` | format of the five kinds of content |
| `references/workload-experience.md` | preparing questions and recording runs |
| `references/project-context.md` | project configuration |
| `references/ontology-layer-data-boundary.md` | how data is split so that test questions are not used for training |
| `references/ontology-interaction-protocol.md` | how to query an ontology |
