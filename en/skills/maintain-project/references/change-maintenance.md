# Changes and Document Maintenance

## Arrange Documents by Impact and Discussion

Use the current state, impact and trade-offs from the main procedure first; the Agent then locates the documents. The table below helps decide ownership after the discussion. It is not a questionnaire the user must complete first.

- When the existing place is found, name the file, entry or stable ID and what changes this time. Keep rules that did not change; a defect fix must not change expectations to match a wrong implementation.
- One change may affect several Features. An existing plan or a necessary design note for this round ties it together, while each Feature describes only its own part and refers to the others. Do not copy the whole requirement and do not add a Feature just because several modules are involved.
- Suggest a new or adjusted boundary only when the existing Feature cannot hold the responsibility and verifiable result. Explain evidence and dependencies and confirm according to project conventions and authorization. A longer document, a new session or another development round is no reason for a new Feature.
- When the project requires confirmation and readiness of PRD, Product Spec, architecture and Features, keep following that; a missing file is no permission to skip it. Older projects with another structure keep their equivalent contract; do not add the standard folder set.

## Locate by the Highest Affected Level

| What changes | Existing file, located by role | Not extended automatically |
| --- | --- | --- |
| Product goal, scope or acceptance | Current requirement and acceptance agreement, and affected design or function descriptions | Unrelated requirements are not rewritten |
| Shared behavior or data meaning across functions | Shared design or interface agreement and directly affected function descriptions | Independent functions are not changed because names look alike |
| Local function, page or operation | Matching design, function description or interface agreement; usage instructions when usage changes | The whole document chain is not repeated |
| Prototype feedback and experience changes | Existing prototype design, source code and review record; judge the requirement board and instructions by impact | Demo solutions, simulated rules or feedback under discussion do not become approved business rules |
| Fix or implementation change without behavior change | Implementation notes or task records that really changed, and the actual verification record | Unaffected requirements, designs or agreements are not touched to make a check pass |

Project conventions decide the actual role of each file. When a kind of document is missing, look for an existing equivalent first. When this round needs a new description of behavior and there is truly no place for it, create one minimal record; do not create a parallel source of facts.

When the project uses PRD, Product Spec, Feature Map, Feature Spec, Plan/Tasks and so on, synchronize affected content by their levels and ownership. This is an adaptable project contract, not a precondition of this skill; projects without it do not get it added.

## Keep Design Notes as Needed

- When the design of unfinished work changes, revise the existing design or Plan and keep necessary reasons and sources. Do not write a complete new proposal for each round of feedback.
- When the approach is clear and there is no trade-off to compare, the existing task and a short explanation are enough. An incremental improvement that needs discussion can use a short design note; do not force a complex template.
- Create a minimal note in the project's design location only when an important question needs its own discussion or a new choice differs from an earlier decision. Link to it from the related spec or design. A new design document does not imply a new Feature, and a link does not replace updating text that is no longer valid.
- When an important decision is replaced, keep its background and reason and state the new valid decision and the relation. Follow existing ADR, version or archive conventions; do not introduce a second mechanism.

## Current Agreements and History

- Update current designs, requirements and specs in place so that the text states confirmed valid requirements. Do not accumulate chats, old proposals and process notes. Keep using existing IDs. Deleting or replacing behavior has a clear scope, and related entries and migration effects are handled together. State target requirements, progress and verified results separately; a rule still to be implemented is not delivered.
- Original requirements and customer originals are read-only. Put new input into the current design, spec or existing revision area with its real source, such as "user request this round" or "test assumption".
- Existing plans and tasks keep recording progress, deviations, unfinished items and evidence locations. Later work gets new task IDs; completed tasks and evidence are not erased or reset. When behavior changes, revise the current spec and state what old evidence still covers. Distinguish current work from finished records in the project's usual way; daily takeovers read valid rules and current tasks first and go back to history only when needed.
- When history must be tidied or split for readability, keep stable IDs, valid references, important reasons and unique evidence, and check the project's validators and delivery entry. Without an existing convention or authorization, do not create an archive tree, move required files or copy dated versions.
- Verification records contain the object checked, the actual command or operation, the result and unverified items. A modification time, a touched file or the word PASS in some output does not replace evidence of behavior.
- AGENTS holds project entries and long-term rules, the skill holds the reusable procedure. Progress of a single round does not become a new global rule.

## Takeover and Reuse of Evidence

Identify the project and function -> read the relevant current files -> compare with the source code and existing results -> continue from unfinished items.

Run records only support the checks of this round; a takeover must still work from the project documents after they are deleted. When code, related configuration, check scripts or input change, only evidence that depends on them expires. Expired results cannot be reused, and unaffected checks are not repeated just for reassurance.

## Examples for Different Projects

- **Prototype feedback**: update the related experience design and the same demo project, and review the affected operations. Judge separately whether background and board change; feedback under discussion keeps its status.
- **Interface change**: update the code, the existing interface agreement and the notes of directly affected callers, and verify with real requests, responses and calls.
- **Command-line tool or processing script**: update the code, synchronize parameters, input/output or instructions as affected, and verify results and exit code with representative input.

These explain file roles and verification. They are not a fixed list of files, and not every scenario has been tested. Use the paths and valid agreements of the current project and center acceptance on observable behavior, related documents and real evidence of this round.

## Where Behavior Is Documented for Small Functions Without Specs

When a project has no PRD / Spec / Feature documents, do not add the whole chain for one small function, but give the agreement on new behavior a fixed place:

- Write it into the existing instructions users read (README, command help, interface document) next to the entry of the function;
- List enumerable content one by one (states, values, exit codes, error messages) with meaning and source, for example how raw status words of an external system map to what this tool shows;
- The verification record covers these values one by one and gives a reason for values that could not be triggered;
- When the project gets specs later, move the agreements there and leave a reference; do not maintain two copies.

## Front-End Changes

When pages, business names or navigation are involved:

- Check where the names of the main objects come from and the user's task, then go through "entry -> object/page/tab -> result -> return". When a business name exists, do not show only an internal code. Never guess a missing name; keep business numbers and originals.
- Do not change one title and forget the directly related list, detail, selector or result. Choose tabs or split view for details by task; do not force simple operations apart.
- Use existing design records. When the sibling prototype skill is available, read its [product design method](../../build-frontend-prototype/references/product-design.md) as needed; reuse only the relevant method, without a new prototype or a site-wide redesign.
- For verification, compare business names with a representative source, then follow the changed entry to the object or tab, the result after saving and the place to return to. Check target viewport, locating in lists and comparing information as designed. When existing links are affected, check where they lead now.
- Changing a displayed name does not rewrite original records and does not merge different business states such as waiting for approval, approved and executed.

| Change this round | Places to check together | Verification |
| --- | --- | --- |
| List column "Ticket no." becomes "Service no." | detail page title, filter label, export header | open a detail from the list and return, export one file and check the header |

## Projects That Use evals

- When the project has `evals/`, or the user asks to derive acceptance from the PRD / Spec, update affected cases and bindings with `project-evals` when it is available, and include suites, sources, test data and scripts through `run-check --input`. Projects without this format keep their existing acceptance; installing another skill or adding documents is not a precondition for maintenance.
- Use the check ID for the run receipt and link the eval ID in the verification record. When one command covers several cases, still check that each assertion really ran.
- Old evidence is marked as expired when sources, cases or data change. Manual acceptance records the actual operation; an empty successful command does not replace it. Report structure checks and behavior acceptance separately.

## Sample Confirmation for an Irreversible Operation

Done before asking: retention agreement read, dry run, backup. The message lists only facts and open decisions:

```markdown
To be executed: delete attachments of service tickets closed before 2025-12-31 (dry run: 1,284 files, 3.2 GB; list in backup/2026-12-02/to_delete.txt)
Business agreement: section 4 of the data retention policy requires 12 months, this scope complies; open tickets are not included (dry run found 0)
Preparation done: 1,284 files backed up to .fde/backups/before-cleanup/ (checksums verified)
Recovery: python "<SKILL_DIR>/scripts/maintenance.py" restore --project "<root>" --name before-cleanup
Cannot be undone: nothing (when sending is included: "notification e-mails cannot be recalled once sent")
Please confirm whether to execute. The confirmation covers this one deletion only.
```

When the customer's own delete or send script is faulty, describe the problem and the proposed change (or the path of a corrected copy) in the confirmation; do not edit the original before consent.

## Other Maintenance Details

- When updating architecture or implementation plans, replace sample paths such as `frontend/` and `backend/` that do not apply with verified real paths; keep the document structure and source folders.
- When several Features are involved, explain how they belong to the same change and do not copy requirements. When responsibilities, results or dependencies must change, give reasons according to the project's splitting agreement, then synchronize the Map and related specs. When Feature planning is needed and `feature-spec-planning` is available, use it and reuse the impact and decisions already discussed.
- Reference identical existing content; do not make the user choose a document type first.
- When the file scope of this round changes, check the baseline again; a modified file is not the state before the change.
- Deliver status and query functions with a command sequence others can re-check (see [verification records and delivery evidence](verification-record.md)).
