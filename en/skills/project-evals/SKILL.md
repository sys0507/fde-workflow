---
name: project-evals
description: Design acceptance cases from the project's PRD, Product Spec and Feature AC, bind existing tests or add missing checks, run them within the authorized scope and record the results. Use to design acceptance before development, verify during implementation and run the relevant regression after changes. It evaluates project behavior, not skill trigger rates or coding Agent rankings, and adds no business rules for the user.
---

# Project Acceptance and Evals

Turn an existing acceptance contract into concrete input, operation, judgment and evidence. PRD / Spec decide business behavior, cases refer to them, the project's native tests run the checks, and verification records keep the results.

## Entries and Scope

- **Design cases**: read the PRD, Product Spec, Feature Map and the Feature Spec of this round, and create or incrementally update cases. Code and test commands need not exist yet.
- **Bind and run**: within the authorized verification or development scope, read the actual project and existing tests, bind or add the narrowest checks, then run them and record the results.
- **Overall acceptance before delivery**: run the checks of every Feature again and do not reuse records older than the current code (compare versions or checksums in the record). Then run the cross-function cases in `evals/product.json`; bind those that are unbound, and state why when they cannot run.
- **Regression after a change**: keep the case IDs, update only affected definitions, data and checks, and reuse valid evidence whose input did not change.
- **Discussion only**: explain without writing; create no cases or runtime folders.

Determine the actual application root first; the outer folder with skills and customer material is not the product root. Read the applicable AGENTS and existing acceptance entries. When this project uses the format for the first time, do not overwrite existing test folders or report conventions.

The format continues the project's PRD -> PSC -> Feature AC chain. Confirmation of PRD, Product Spec and Map follows the existing process. Cases can be designed as soon as the Feature Spec has clear AC; Plan/Tasks need not be ready. When a contract or product decision is missing, name the gap. Never derive expectations from the current code and then claim that it meets the requirement. Projects without these documents reuse their existing acceptance first; do not add a PRD just to use this skill.

## 1. Design Cases from the Contract

Read [case format and example](references/eval-format.md). Create `evals/FNNN.json` in the actual project, and `evals/product.json` when overall acceptance across Features is really needed.

- Every Feature AC is covered by at least one case. One case may cover several AC that are accepted together; do not split cases mechanically by PRD paragraph.
- Sources keep their AC / PSC IDs and lead back to REQ/NFR through the upstream documents. Input, initial state, action and expected result must be concrete enough to tell a correct implementation from a wrong one.
- AC are defined only in the PRD or the matching Feature Spec, PSC only in the Product Spec. Examples or mentions in supporting material do not extend the formal acceptance scope.
- Cover the normal flow, exceptions and recovery required by the contract, shared invariants and directly affected old behavior. Do not grow this into a test matrix for the whole project.
- Look at the product-level gates in the Product Spec and decide which can only be proven by several Features together; put the selected PSC into the product suite. A passing Feature does not mean the whole journey passed.
- Thresholds for performance, accuracy or counts come from the confirmed contract. Without a basis mark them as to be decided; do not set 95% yourself.
- Check existing tests first and reuse a check that already proves the same condition. When cases share a check, it must really assert all of them.
- While there is no real entry point, `check_ref` is `null`. That means a design draft, neither failure nor pass; do not enter a fake command.

For a business front end, turn the confirmed journey and page design into operation checks; do not invent other acceptance IDs or a fixed page template:

- Take representative source objects and check business name and number, status and scope. Make sure the same object matches across directly related entries and that no name was made up from a code. Original evidence can still be looked up.
- Open the expected object and detail group from the real link or button, complete the operation, see the matching result and return to the original work. With tabs, check the default or specified tab and the refresh behavior the design promises; without tabs, check the structure actually used.
- Review main work area, key operations, locating in lists and comparison in the target viewport according to the task. Present text, a saved screenshot or HTTP 200 does not replace the experience. Special views such as diagrams are checked only for the interaction they promise; read-only viewing is not editing relations.

Select from these by the scope of this round and bind them to existing AC/PSC. A general example does not add business functions to the product. When one browser operation proves several items, reuse that evidence. Expectations for variable data come from the valid contract and the sources of this round; an accidental number of options is not a permanent rule, and the current value of an interface must not simply be copied as the expectation.

Run the structure check; repeat `--suite` for several suites (on Windows replace `python3` with `py -3` or `python`):

```sh
python3 <SKILL_DIR>/scripts/validate_evals.py <project root> --suite evals/F001.json
```

It checks sources, IDs, coverage and binding format. It does not judge whether expectations match the customer's intent and does not run tests. While designing, the Agent reviews the meaning of each case against its source; new product decisions go back upstream for confirmation. Making an existing contract concrete needs no second approval.

## 2. Bind Actual Checks

Choose the method from the Architecture, current source code and test entries:

- **command**: reuse or write native tests, interface checks or browser behavior tests. Exit code 0 must mean that all related assertions ran and passed; no collected tests, skipped necessary checks or missing dependencies must not return success. A successful build, HTTP 200 or an existing file does not replace the business result. With an existing or external system, at least one check uses the output of a real command or interface (for example, submit a task with the existing command, then check how the new function handles it), not only self-made input.
- **manual**: record repeatable steps, expectation and evidence to keep, for real experience checks without an automated entry. A person or the current Agent really performs and reviews it; `echo PASS` is not an automated check.
- Open-ended AI output can use the project's scoring script (still a command) or a human rubric. State samples, scoring rules, repetitions and the basis of the threshold, keep model and prompt versions, and calibrate the scoring with human samples. Without authorization, call neither paid models nor external write services.
- **Status and query functions** (task status, progress, enumerated results): design cases for each state the system really has, with the criterion, states it does not have and exceptional exits (what is shown when a process crashes or input is deleted). Exits the contract does not define are listed as gaps, without inventing expectations. At least one check uses the output of real commands or interfaces (submit a success and a failure sample with the existing command, then query) and covers normal, failed and not found. Claimed coverage follows the assertions; write "not tested" for states that were not asserted.

Checks that write data use a temporary data folder or copy, never real business data. If real data was touched, restore it first and record it honestly.

Test code and input samples go into the project's existing test folder; `evals/` in the root holds only case definitions. List the actual code, tests, data, configuration and necessary lockfiles in the `inputs` of a check, not logs, generated folders or the whole project root. Commands are argument arrays with paths relative to the project root; when another working directory is needed, use an existing parameter or project test script.

Run `--require-bound` to check source status, the binding of all cases and the existence of inputs. Manual checks are allowed; this does not mean that manual acceptance has happened. Planned checks may be recorded while planning; the binding must pass only after implementation and before execution.

## 3. Run, Record and Return to Development

Read [execution and maintenance](references/execution.md). Run the bound checks of this round. After a failure, fix within the existing development authorization and verify the affected items again. When only evaluation, acceptance or delivery was requested, there is no development authorization: report the failure and ask the user whether to fix it, and do not change product code, not even one line. Never delete cases, lower thresholds or rewrite expectations to make the code pass.

- The acceptance mapping in `plan.md` links eval IDs; verification and completion evidence in `tasks.md` cite actual checks and results without copying business rules.
- Results are `pass`, `fail`, `not_run` or `blocked`. Evidence that was run but whose input changed is `stale`; an infrastructure or command problem is `error`. An item that did not pass is not complete because "the AC is covered".
- Formal results go into the project's verification record (`docs/verification/` in a standard project): case, version/input, actual command or operation, assertion result, evidence location and unverified items. Add logs and large artifacts to the ignore rules first; do not commit them by default.
- Update the status of affected Tasks. Acceptance is complete only when all necessary cases of this round have valid passing evidence. Product acceptance across Features is completed separately.

## Completion Criteria

When only design was requested: deliver traceable cases, coverage, and what is unbound or still unclear. When runnable acceptance was requested: deliver the checks, actual results and evidence, and report structure checks and business results separately. A passing script cannot prove that the whole product meets its requirements; results apply only to this coverage and these conditions.
