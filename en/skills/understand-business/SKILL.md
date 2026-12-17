---
name: understand-business
description: When the user says "I only have interview notes", "the requirement is unclear" or "help me understand the problem first", call this skill before looking for material (list the folders first, then read Raw/ and docs/). Asks one question at a time about roles, process, pain points and boundaries and produces a business understanding that can be traced to its sources; writes no PRD and makes no prototype.
---

# Business Understanding and Questions

Help the FDE build an understanding of the business from existing material, and develop traceable business notes step by step through targeted explanations and questions. The conversation partner is the FDE. The FDE's understanding, the model's analysis and facts the customer has confirmed must be kept apart.

This skill runs on its own and includes the questioning method and document format. **It ends with an `index.md` and the business texts it points to, ready for a later playground.** It does not call `playground`, a board generator or other requirement workflows and creates no `index.html`, `board-data.json`, prototype or product spec. The user arranges later tools separately.

## Clarify the Background and Read the Material First

1. Read the target project's `AGENTS.md` and material entries and use the conversation to settle business background, current stage, existing material and what still has to be understood. Use what the user has already said; ask only when the target project or key background still cannot be determined.
2. Look in the agreed places first: `Raw/` of the workspace and `docs/` of the product project (when listing folders, exclude installed skills such as `.claude/` and `.agents/`; truncated results of a whole-repository search do not prove "there is no material"). Read an existing business understanding index, material named by the user and related passages first. For data, look at fields and limited samples relevant to the question and read large files as needed; do not walk through or copy whole datasets to start a discussion. State which material could not be read or was not viewed. To judge whether tabular data (CSV, TSV, JSONL) is enough to start, run `scripts/profile_table.py <file>` of the sibling skill `prepare-business-data` first and report rows, time range, empty values per field, value variants (such as different spellings of the same label) and the number of rows with personal data. It prints counts only, never personal data. Without the script, use equivalent read-only statistics; do not estimate numbers from samples.
3. Distinguish what material can prove: fields and records support observations about data and events, but not roles, pain points, business causes or authorization by themselves. Originals are read-only; keep file and record positions for observations.
4. When data may go to an external model, service or company, list two separate decisions to confirm: **whether external transfer is allowed** (and who approves it), and **how personal data is handled before the transfer** (delete, mask or aggregate only, with the number of affected rows from above). Do not assume either for the user.
5. Briefly restate the current understanding and the most important gap, then start asking. Look up facts the material can answer yourself; do not hand that work back to the FDE.

## Choose the Angle by the Gap

These angles help to decide the next question. They are not a survey to complete:

| Angle | What to understand |
| --- | --- |
| Roles and goals | who does the work, for whom, what they want to achieve, who decides or confirms |
| Current work | trigger, business objects, main steps, handovers, current tools and workarounds |
| Data and evidence | where material is created, what it records, which judgments it supports, what is missing or conflicting |
| Pain points and impact | which step is difficult, how it affects the work, which judgments are still assumptions |
| Kind of support | what the system should help with, what people still have to judge, which evidence results need |
| Boundaries and expectations | scope of this round, responsibilities and constraints, expected improvement and points to verify |

Recognize industry differences from the material and conversation of this project. Cases from healthcare, manufacturing or e-commerce can change terms, rules, data and responsibilities, but not this way of understanding a business. Do not write the rules of one case as general rules.

## Coaching Questions

For the different branches see the [questioning method](references/questioning.md).

- Move one important question forward per round; explain what is already known and why you ask. When the user gives several pieces of information, take them all in and do not split them into repeated questions.
- When a premise is unclear, resolve the upstream question first, for example tell business objects apart before discussing their flow; do not ask for a technical architecture right away.
- When the FDE does not know a concept, explain it with everyday work. When they do not know a fact, look in the material first; if it is still unknown, record the gap and how to verify it. A few possible situations may help, but mark them as examples or assumptions.
- Knowledge can be explained, facts need evidence, and business trade-offs need people to state their intention. When the user asks for a recommendation, give reason and impact; a recommendation or silence is not confirmation.
- Update the understanding after every answer. When material and statements conflict, name sources and impact instead of silently choosing one. After the background changes, re-check only directly affected judgments.
- Stay with the problem and stage of this project. Complete development processes, scoring systems or technology selection from the reference methods do not enter this discussion automatically.
- When the user adds an explanation, pauses or changes direction, respond to that first and then continue with the open question. Do not keep asking to reach a number of rounds.

Record real findings and decisions step by step in the same material and keep their kind: original source, FDE statement, analysis assumption, proposal or point to verify. Never invent customer interviews that did not happen, expert opinions nobody gave or metrics nobody stated.

## Create the Material

Once the main roles, key work, difficulties and expectations can be explained and the remaining unknowns are clearly marked, write a version for the FDE to review. When the user asks for a draft earlier, write it from the available evidence; not every question has to be resolved. Continue asking only about gaps that would change the current understanding.

1. Read the built-in [structure and fields](references/output-contract.md) and determine the single output folder of this round. The default is `docs/01_business-understanding/` in the product project; update an existing entry for the same business in place. This exploration does not replace an index of confirmed requirements.
2. Organize requirement understanding, business agreements or open boundaries, and FDE communication records by actual content; do not create files for empty categories. Each text contains the result, its evidence, conditions and confirmation status; an empty template or list of links is not enough.
3. Write `index.md`: background and maturity, a link to each text, topics, questions it can answer and points to verify. A later Agent should find facts and original evidence from the index without the whole chat.
4. Add the actual entry to the target project's `AGENTS.md` with the note "FDE understanding, not confirmed by the customer", and state that customer originals are in `Raw/` (read-only). To an existing `AGENTS.md` (including one with the workspace routing block) **append one line** for the business understanding; do not overwrite or reorder anything. Create the file only when there is none. Keep valid existing entries; do not copy this skill or all business content into the project instructions.
5. Check item by item. When texts cite line numbers of originals, run `scripts/check_citations.py --source <original> <output folder>` and correct `wrong_line`, `not_found` and `out_of_range` until nothing is left but explained exceptions. Read the `CLAUDE.md` next to it and make sure it contains the line `@AGENTS.md` (create a file with only this line when there is none, append the line when it is missing; do not copy the text). Check file links, entry IDs, source positions and status. Make sure the requirement text supports later work on "pain point -> proposed feature -> expected effect". Do not render a board or create internal data files for later tools.

When material is insufficient, state the gaps exactly and keep unproven pain points or solutions as "to verify / suggestion". Do not pretend that requirements were confirmed to make the folder look complete.

## Deliver, Review and Iterate

Deliver a clickable index, the key texts and one sentence on how to use them: a later playground uses this index as its entry and reads files by topic. The reply always contains:

- **Three points for the FDE to review**: (1) are roles and workflow understood correctly; (2) do pain points and proposed support match; (3) do boundaries and expectations fit your idea and the existing business.
- **Points to verify**: each with one sentence that can be put to the customer directly (the same applies to points in the index). When the user says "list the assumptions", add a separate list of default assumptions.
- A clear request to review before moving on; no playground or solution design before that.

After feedback, revise the affected texts, status and index and keep stable IDs and real sources; do not create a new set of material each round.

When use reveals a problem in the skill's definitions or questions, describe the deviation and a suggestion. Change the general rules only when the user asks to update the skill; project-specific facts stay in the business material. Sources of the method and what was adopted are in [method sources](references/method-sources.md); these external skills need not be installed or called.
