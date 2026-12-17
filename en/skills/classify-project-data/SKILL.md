---
name: classify-project-data
description: "Organize project data in a step-by-step conversation: identify the form of the data (files or API), read the content, recommend a classification from the business background, discuss and review a concrete plan with the user, then build the result. For interactive data exploration and classification, not for modeling relations across files or designing a data platform."
---

# Interactive Data Classification

Help the user decide in conversation by which business meaning this material is organized. The order is **identify the form -> read each item separately -> recommend a business classification -> revise in conversation -> review the plan -> build the confirmed result**. Read material and make suggestions actively, and leave the decision on the classification to the user.

## Scope and Default Understanding

- Use the material range given by the user and the valid business background. When requirements, pain points and functions are described well enough, use them; look up entries through the project index only when facts are missing. Do not read all background by default or normalize requirements again.
- "File isolation" means by default that each file is read separately and keeps its own source and result. The first level identifies the form: PDF, CSV, TSV, Excel, JSON, e-mail, image, audio/video and so on. The second level sorts by content and business need. One business category may contain several files and forms.
- At this stage decide only categories and where files belong. Do not infer business relations between files, connect entities such as orders and stock, reconcile across files, deduplicate and merge, or design an ontology or knowledge graph.
- An API is a separate data source. Identify it from interface documents or response records the user provides; a JSON file is not automatically an API. Reading existing material does not include logging in, calling remote interfaces or changing remote state.
- Content and location of material stay as they are. By default a classification index refers to the original location. Moving, renaming, copying or creating parsed results is listed in the plan before it is done. "File isolation" is not permission to move files.

## Procedure

### 1. Settle the Scope and Identify Forms

When the scope is given, take stock directly without asking again. When key information that affects the scope is missing, ask only about that.

List sources and data forms. File extensions are a first hint; check the content when needed. Distinguish local files, interface material and sources that cannot be read yet, and give each item a stable list ID. Report a short distribution of types first and do not derive business categories from file names.

When the user only wants an inventory of types, deliver it here and do not extend it into analysis or sorting.

### 2. Read File by File as a Basis for Discussion

Use the reading abilities available for each form, such as fields and records of tables, text and layout of PDFs, body and attachments of e-mails, image content or segments of audio and video. Do not force one parser on all formats. For CSV, TSV and JSONL tables, `scripts/profile_table.py` of the sibling skill `prepare-business-data` gives rows, empty values, value variants and rows with personal data (counts only) as complete statistics instead of an impression from samples.

Record for each item what business content was read, how much was read and what is still unclear. Large files may start with a representative sample, but state the range. When the business nature is still unclear, read further or mark it as to be confirmed; a small sample is not a conclusion about everything. Record the concrete limit of unreadable content and do not guess from file names.

Several kinds of content inside one file can be recorded separately. Splitting into several outputs, changing file boundaries or merging across files must be explained in the plan. A local reading problem does not stop the discussion of material already read.

### 3. Discuss One Key Decision at a Time

Put what you read into the user's business background and make concrete suggestions that can be corrected. Do not just ask "how do you want to classify this", and do not present a complete scheme that is already decided for the user.

Each round:

1. Briefly say what the related material expresses, with one or two examples that can be checked. Look up facts in the material yourself; do not turn them into a questionnaire.
2. Recommend business categories with boundaries and reasons. Offer two or three options and their differences only when there are meaningful alternatives.
3. Ask only the one classification decision that matters most now. Questions that depend on the answer wait. Use the question tool of the environment when there is one, otherwise ask in the conversation. **Do not answer for the user or continue with work that depends on the decision before the answer arrives.** Reading material that does not depend on it may continue.
4. Briefly restate the settled meaning and adjust files and the next question. When the user changes an earlier decision, re-check only what is affected. Do not ask again about settled points.

Express facts, Agent suggestions and user decisions separately. When a definition conflicts with material already read, show the example and suggest an adjustment instead of agreeing automatically. "Leave it for now" is recorded as postponed, not as consent.

Questions cover granularity, category boundaries, files with several topics, exceptions and how to organize; they do not become an architecture review. Stop once an executable plan is possible. For examples read [dialogue examples](references/dialogue-examples.md).

### 4. Submit a Concrete Plan and Wait for Review

Maintain one `classification-plan.md` in the [classification plan and result format](references/classification-format.md). Update it when there is real progress with current definitions, confirmed decisions, open points and necessary reasons; do not record the whole chat or create a new file for each round.

The plan must be concrete: list of sources, category definitions, where each item belongs, reading limits, what will be created and where, and whether originals change. Summarize a long list in the conversation with a link to the complete one; do not ask for batch execution after showing a few examples.

**The user asked for "build after review".** Until the concrete plan is confirmed, stay in discussion and planning: read material, check facts and maintain the draft, but do not create classified copies or final parsed output in bulk. After asking for review, wait for the answer. Waiting time, no objection or approval of one category is not approval of the whole plan.

Understand confirmation in context; no fixed phrase is needed. When the complete plan was shown and the user clearly agrees to proceed, continue. When the conversation already authorizes the same scope, use it without asking again.

### 5. Build the Confirmed Plan and Check

Execute the confirmed categories, list, actions and output location. By default create a classification index by business category, with each source separate and linked to its original location. Create parsed results or folder copies only when the user confirmed them as well. Do not build a general parsing framework, database or data platform along the way.

Check that every item has a result or a reason, that categories follow the confirmed definitions and that index positions work. Parsed content keeps the meaning and uncertainty of the original. When copying, compare source and copy and keep the original.

When execution reveals something that affects the confirmed classification or method, bring only that part back to the discussion; other confirmed independent work continues. Unchanged decisions need no new approval.

Deliver the classification index and created output with actual coverage and open items. Postponed or unreadable files do not count as organized, and being in the same category does not establish a business relation.

## Storage and Other Skills

- A path given by the user takes precedence. The default for plan and result is `docs/data-classification/` in the product project (named by purpose; it does not use the numbers 01-04 from requirement to prototype). Keep an existing folder with the same purpose, including the older default `docs/04_classify-project-data/`. Keep source and output apart so output is never read as input.
- This skill discusses and organizes business data. Normalizing requirement material remains the job of `normalize-project-requirements`, the board of pain points and features that of `review-project-requirements`.
- This skill works on its own. The interaction refers to [brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) from Superpowers and [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) by Matt Pocock (the logic `grill-me` currently calls): find facts, discuss with suggestions, move on by answers, execute after confirmation. Installing or running them is not required.
