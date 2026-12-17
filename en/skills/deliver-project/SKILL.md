---
name: deliver-project
description: After development or iteration of an existing software project, assemble the delivery overview, acceptance report, operations manual, usage and training material and handover record from the current code, valid specs and real acceptance records, and check files and versions. Use for delivery preparation, stage handover and updates of delivery documents. Not for pre-development quotes, and complete material is not treated as business acceptance or customer sign-off.
---

# Project Delivery and Takeover

Let whoever takes over find the delivery scope, how to run and use the product, the acceptance evidence and the remaining responsibilities without reading the chat. Reuse existing project documents and add only what is missing. Documents describe the real current implementation and do not form another product specification.

## Scope and Sources of Fact

Read the applicable AGENTS, project entry and the scope given by the user first, and determine the actual application root, recipient and delivery version. The outer material folder is not the application. A prototype or partial result is delivered in its original scope and does not become a production system.

- In a standard project, read the PRD -> Product Spec (PSC) -> Feature Spec / Plan / Tasks, current code, `evals/` and `docs/verification/` that belong to this round.
- Other projects keep their requirement, test and document entries; do not add the document chain just to use this skill.
- Business agreements say what should be done, code says what is implemented, run records say what was verified. A file name, a ticked Task or one successful build does not replace acceptance.
- When the user only wants to plan the delivery, read and discuss. When delivery material is to be assembled or updated, complete the local documents and manifest. Sending, release, deployment and sign-off are irreversible external operations: even when the request mentions them, confirm separately before execution with object, content and impact. Writing documents does not add these permissions.

Describe scope and review method briefly first and make sure the overall acceptance by `project-evals` refers to the current code; when it was never done or is outdated, do it first. Use existing conventions for ordinary folders and file names. Ask only when missing information would change the delivery scope, recipient permissions or business conclusions, and continue with the rest meanwhile.

## 1. Check Results and Acceptance Evidence

Read [workflow and evidence](references/workflow-and-evidence.md) and map "scope item -> current spec -> implementation entry -> acceptance result/evidence -> delivery material". Keep existing IDs. Report product acceptance across functions separately from the results of single Features.

Check which code, spec, samples and environment the evidence applies to. Reuse valid results with unchanged input; missing, outdated, failed and not-run results keep their status. When acceptance has to be completed, use the project's native checks, and the cases and result format of `project-evals` when the project has them. Do not run a check twice to record the same result.

Handle problems within the existing authorization: correct errors in delivery documents in this round. **"Prepare the delivery material" does not authorize changes to product code, tests or cases.** When you find a code defect, stop and ask the user "fix it before delivery, or keep it and state it in the material", and explain the failed acceptance, the impact and the size of the change. Switch to `maintain-project` only after the user clearly agrees to the fix. Unaffected material can continue while waiting. Never lower acceptance conditions or describe planned functions as implemented for the sake of delivery.

## 2. Assemble Material Somebody Can Take Over

Read [delivery documents](references/delivery-documents.md). By default the delivery entry is maintained in `docs/delivery/` of the application; keep an existing folder with the same role. This is where current delivery documents live. Input comes from the project, and only affected content is updated with a new version; the project is not copied by date.

Provide five kinds of content according to the actual project: delivery overview and manifest, acceptance report, deployment and operations manual, usage and training material, handover record. When README, operations manual, test report or user documents already answer a question, reference and update them instead of copying the text. For a project without database, model or production operation, state that the item does not apply; do not invent configuration.

The default format is Markdown in the project's language. Use a matching document tool when the user wants another format and check the final result. Word, PDF, media or ZIP are not created by default. Record known problems, environments not provided, training not held and sign-off not given concretely; an empty template is not a completed item.

## 3. Check Takeover and File Versions

Commands in the instructions come from real project entries. **Check every document in the package, including the existing README**: referenced files exist and commands were really run in a copy. Correct outdated ones instead of being right only in the new document. Try commands that write data only on a copy. Write backup and recovery as commands that can be run directly. Reuse verified installation, start, operation and recovery records that still apply; when needed and authorized, add only the narrowest missing verification. Without a runtime environment, record unverified items and steps to reproduce; a written document is not a successful verification on another machine or in production.

Read [manifest and checks](references/manifest.md), list the files actually delivered and the inputs used to check versions, and create `delivery-manifest.json` in the same folder. Run `delivery_manifest.py snapshot` to store the current fingerprints, then `check`. The script reads only listed files. It does not collect folders, run project commands or decide that the business passed.

The source code entry is the existing project or a source package with a definite version; documents in the manifest do not mean that all source code was packaged. Only when the user asks for a separate copy or archive, assemble runnable source code, necessary assets and dependency notes for the recipient, exclude credentials, unrelated originals, caches and dependency trees, and check relative links and run entries in the target. Internal material must not travel with the customer package. Tell the user about excluded internal files only in the conversation; their names and locations do not appear in customer material.

## 4. Report Back

State the delivery entry, version and scope, what was actually checked, known limits and what the next person has to do. Report completeness of material, business acceptance, takeover verification and user sign-off separately; do not merge them into "all done".

When evidence is insufficient, still deliver the usable material and list missing items, impact, responsible role and next step; do not invent owners or dates. Later feedback continues in the same project: maintenance corrects code and specs, acceptance updates affected results, and this skill synchronizes delivery notes and manifest.

Finish when the material in scope is assembled, references and versions are checked and all unfinished items are disclosed. Do not extend the functional scope to create more documents, and do not call this delivery of material an acceptance by the customer.
