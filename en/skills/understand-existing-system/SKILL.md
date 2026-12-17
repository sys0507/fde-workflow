---
name: understand-existing-system
description: Use source code, documents and business conversations of an existing project to map its current business, functions and implementation step by step, check statements against the code and keep separate reference material about the existing system, with an on-demand entry in the project AGENTS.md. Use when taking over an unfamiliar project, mapping the business of an existing system or updating current-state material. It writes no PRD/Spec for new requirements, chooses no solution and implements nothing.
---

# Mapping an Existing Business System

Help the FDE understand the business system the customer uses: ask concrete questions based on related source code and material, and record verified business meaning, actual implementation and unknowns for later requirement discussions, design and code changes.

The output is separate **reference material about the existing system and its entry**. The development process for new requirements keeps its own PRD, Product Spec, architecture and Feature documents. This skill does not reverse-engineer the whole old project into specs and does not treat the current implementation as a requirement that must stay.

When only the approach is discussed, read only. When mapping and recording are requested, update documents and the necessary AGENTS entry as below; do not change product code, runtime configuration or other skills. Calling this skill does not authorize starting services, running migrations, accessing production systems or installing external tools.

## Local Method Material

Related upstream skills and their files are shipped with this workflow in `vendor/existing-system-methods/` next to the skills folder (`.agents/vendor/` or `.claude/vendor/` in a project installation) and located through the [local method index](references/method-sources.md). Read the local `domain-modeling` when terms must be clarified or statements checked against code, and the local `grilling` when organizing questions. Reuse what was already read in the same task while the version is unchanged; read other references as questions require.

At run time this skill reads only the local project, existing material and the shipped method files. It opens no external links, downloads or updates nothing and installs no upstream plug-ins. When something is missing, explain the gap instead of fetching it. Source addresses are only for traceability; updates are arranged explicitly by the user.

The upstream originals are method references, not a workflow to run as a whole. Steps in them that call other skills, start services, research online, publish issues or delegate to sub-agents are not executed because they were read; responsibility, dialogue and output rules of this skill still apply. The local `to-spec` is a reference for later specification work; this entry does not call it to create new requirement specs.

## Clarify Project, Material and Scope

1. Read the applicable `AGENTS.md`, existing material entries and the user's background, and distinguish the outer workspace from the actual source project. Reuse project and scope already given; clarify only when the path is really ambiguous.
2. Look for existing material with the same purpose first and keep its folder and entry. Without current-state material, use `docs/existing-system/` in the product project by default; a location given by the user takes precedence. Do not create a second current version because of the default path.
3. With a concrete business or change direction, follow the related entries. When the scope is open, give a short overview of functions and modules first, then choose the business chain that matters now. Do not walk through every implementation, the whole history or a complete interface list by default.
4. Treat customer material, system documents, code, configuration, tests and run records as different kinds of evidence. Record what was looked at and keep unread, not-run and undecidable parts as unknown. Do not claim that source version and deployed version are the same unless verified.

## Understand the Current Business from the Source Code

Around the business the user wants to understand, trace "user or caller -> function entry -> processing -> data and state -> result or failure exit" as needed. Explain how the business is implemented, not just the technology stack or folders.

- Locate related modules from the existing interface, API or task entry and check key calls, data access and external dependencies.
- Check actual behavior against source code and configuration and add evidence from existing tests and real run records. When tests cover only part of it, keep that limit; an existing test file does not mean it ran and passed.
- Record paths, symbols, interfaces or configuration locations so later development can find the implementation, including the real front-end, back-end and module folders involved. Do not copy large pieces of source code or describe every class.
- Judge "how is it implemented now", "what does it mean for the business" and "why was it designed this way" separately. Code can support the first; the other two may need business material or the original maintainers.
- When documents and code contradict each other, keep both sources and the difference and verify with version and scope. The current implementation may contain defects and must not be used to rewrite confirmed business requirements.

The depth is right when the current business can be explained, key implementation and dependencies can be located, and paths that may be affected can be named. Keep links for details that do not matter for this yet.

## Ask Step by Step Around the Gaps

Summarize the facts and uncertainties of this round first, then ask questions that improve the understanding of the business. Usually one key question per round; when the user explains several things at once, take them all in.

- Look up facts in the project yourself; do not make the FDE read code for the Agent.
- When business terms are vague or have several meanings, clarify object, action, condition and boundary using the current function. Record terms in the related business text and reference a valid glossary when there is one.
- Test understanding with concrete business situations, but keep examples apart from what really happened.
- When a statement by the customer or FDE differs from the implementation, explain difference and impact, then confirm when each applies; do not silently take one side as fact.
- Ask knowledgeable people about historical motives that code cannot show, or record how to verify them. When the FDE does not know, keep it as to be confirmed; do not let the model invent the customer's answer.
- When the user raises a new change request, record its source and mark it for the later requirement process; do not mix it into "what the existing system does".

Write real progress into the same material step by step. A draft with unknowns is fine and not every question has to be exhausted. When an unknown would change the explanation of the business, state that this part is not settled.

## Keep Separate Reference Material

Read the [output contract](references/output-contract.md) when writing files for the first time or changing their structure.

1. `index.md` organizes topics, related business and modules, evidence range and open questions. Texts are arranged by business topic. Write the topics needed now first; create no empty folders or documents.
2. Texts cover existing functions and flows, terms and agreements, related implementation, basis and confirmation status. Record important design reasons only with a source; inferences stay inferences.
3. Link valid architecture documents, interface descriptions or glossaries directly and add only gaps and necessary business explanation, so no second source of facts can diverge.
4. Keep stable topic entries and references. When updating, change the affected current description instead of appending the opposite conclusion; history and originals keep their meaning.
5. Do not create a PRD, Product Spec, Feature Map, implementation tasks, playground or prototype, and do not rewrite their input rules. This material provides background; later processes decide how to use it.

## Register in AGENTS.md and Keep Up to Date

Once the material exists, register it incrementally in the project `AGENTS.md` that later development reads and that applies to the target project (for Claude Code make sure the `CLAUDE.md` next to it contains the import `@AGENTS.md`; do not copy the text into `CLAUDE.md`): real index path, when to read it, lookup by topic, keep unknown status, go back to the source code when needed, and update the description when the implementation changes. Add the convention that architecture or implementation plans replace sample folders such as `frontend/` and `backend/` from templates with verified real paths and keep document structure and source locations. Sample text is in the output contract.

Keep existing project conventions and adjust an existing entry with the same purpose; do not add the full text again, require reading everything for each task or rescan the project whenever this skill is called. When only the skill itself is being created, do not register links to material that does not exist.

For a later refresh, derive the scope from the change or topic given by the user. Check related code, material and open questions, and update affected texts and index. Do not describe one local check as a verification of the whole system.

## Boundaries of the Delivery

- Report the business, code or version range actually covered, the entry and important open points.
- Check links between index and texts, sources of key judgments, the separation of statements and inferences, and that the AGENTS entry leads to real material.
- "Reference material assembled" does not mean "the customer confirmed the change request" or "operation and performance were accepted".
- When only part was mapped, state the scope; do not extend into unrelated modules to look complete.

Local originals, scope and boundaries to the existing workflow are in the [local method index](references/method-sources.md). When handing over this skill, include the local material folder it points to and keep the relative path.
