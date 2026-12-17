---
name: prepare-business-data
description: "For business ontologies, knowledge graphs or data organization: read formats and content samples of given files, check the local environment, clarify constraints on online APIs, local deployment, quality and cost in conversation, and recommend and, as authorized, organize document parsing, basic cleaning and extraction of candidate facts. Suited to choosing the preprocessing of mixed PDF, image, spreadsheet, Markdown, TXT, JSON and Office material. Does not confirm business relations for the user or create the final ontology."
---

# Preparing and Selecting Business Data Processing

Turn scattered material into data that can be read, keeps its structure and can be traced to its source. Combine mature tools for the material and constraints at hand, reuse the official skills next to this one for tool details, and do not force every format through one model.

## Scope

- When the user wants only research or selection, finish with read-only investigation, necessary conversation and a recommendation. When processing is requested too, continue within the existing authorization; no extra confirmation phrase is needed.
- Use the given input range, purpose and environment. Without a path ask for the range first; do not scan the whole workspace, home folder or cloud storage on your own.
- Originals stay unchanged; parsed and cleaned output is stored separately. Extraction of facts is an optional later step; entity merging, reconciliation across files and ontology modeling do not run automatically.
- Given constraints and approvals stay valid. Look up what you can find; do not make the user fill in an environment questionnaire.

## 1. Read Material and Environment

Use the included script for a limited read-only probe. `<skill-dir>` is the folder of this skill; input is a file or folder (on Windows replace `python3` with `py -3` or `python`):

```bash
python3 -B "<skill-dir>/scripts/inspect_inputs.py" "<input-path>"
```

The script uses only the standard library for a first pass and reports format, size, sample structure of text/CSV/JSON, Office container type, memory, disk, tool paths and package versions of the current Python. PDF text is probed only when `pypdf` is installed. It runs no parser CLI, downloads no models, sends no network requests, reads no credentials or environment values and does not walk hidden folders, dependency folders or symbolic links.

For tables (CSV, TSV, JSONL) also run complete counts with `profile_table.py`: rows, date range, empty values per field, value variants and rows with phone numbers, e-mail addresses, ID numbers or addresses (counts only, no content). Use these numbers directly when discussing quality, size and external transfer.

```bash
python3 -B "<skill-dir>/scripts/profile_table.py" "<table-file>"
```

A first pass does not replace understanding the content:

- Read representative content and check field meaning, IDs, headers, time, units and the mix of text, tables and images. Keep different formats of the same data as separate sources, compare coverage and differences, and do not presuppose which is authoritative.
- For PDFs distinguish extractable text, scans or mixed files, and complex layout with tables across pages. A little extractable text does not prove that OCR is unnecessary; look at representative pages with existing local tools when needed. Without a tool mark it as unknown and propose a minimal check.
- Distinguish complete statistics, sample observation, unread and failed for each item; samples do not prove everything is clean. Include `limits`, `skipped`, `truncated` and errors of the script in the coverage statement and read further where unknowns affect the choice.
- Package versions refer only to the current Python. An existing command does not mean that model, weights, service or GPU are available, and a missing command does not mean there is no other virtual environment, container or remote service.
- Check accelerator, model cache, environment and service state only for selected local candidates. A GPU alone proves nothing, and macOS is not generally unsuitable for local use.

## 2. Settle Constraints in Conversation

Describe the material first, then ask about the one item that affects the choice most. Short independent questions can be combined; do not go through a list mechanically. As needed, clarify:

- **External transfer**: two separate questions: is it allowed (all files may use online APIs, only certain files, or local/intranet only), and how is personal data handled before it (delete, mask or aggregate only, with the number of affected rows). Compare conditionally while unknown; never test an upload without authorization.
- **Target output**: Markdown for reading, structured data with tables and coordinates, images, or candidate facts with source evidence. Combinations are fine.
- **Quality and size**: correctness of key fields, one-off or repeated batches, priority of time and cost. Report the size you already know instead of asking.
- **Deployment**: willingness to install dependencies and download models; other environments, GPU hosts, own APIs or approved services. Ask only about configuration relevant to candidate routes.

Give reason and concrete cost with a recommendation. For example, when external transfer is allowed and there is no local model, suggest testing a small sample with an API; when it is forbidden or a suitable local environment exists, consider a local route. When the user does not want to configure anything, explain what existing abilities can do and what is missing; do not quietly lower the quality standard.

Continue independent investigation while waiting for a necessary answer. Waiting time or no objection is not approval. Converge once constraints are sufficient; do not keep asking to complete a questionnaire.

## 3. Form a Recommendation

Read the [tool and skill routing](references/providers.md) as needed and open only relevant candidates. Filter by privacy, format, quality floor, budget and environment first, then compare quality evidence, configuration effort, running cost and reuse. No weighted scores without a basis and no promise of "best for everything".

Usually give one main solution and one alternative with a real difference; do not add one when a single route is enough. Mixed material can be routed separately with shared source and output conventions. Explain:

1. What was actually read, characteristics, local conditions and unknowns.
2. Confirmed constraints; suggestions and temporary assumptions separately.
3. Tool/skill, route, basis and limits for each kind of file.
4. Files transferred, service/endpoint, unknown cost or quota; for local dependencies whether verified, only found, or still to be installed/downloaded.
5. Output, traceability, failure handling and how a minimal sample is verified.
6. The executable next step and information or approval that is really missing.

Deliver in the conversation by default. When the user wants it saved or execution needs a plan, maintain one document. Use the user's output folder or an existing one with the same purpose; without a convention put plan and inventory into `docs/data-preparation/` of the product project and large parsed artifacts into a separate folder outside the sources that is excluded from Git. Output requirements are in [output and verification](references/output-contract.md).

## 4. Verify or Execute as Authorized

A request for a plan does not approve installation, paid calls or uploads. Approved local processing continues without repeated confirmation of reversible steps.

- Read the specific official skill only after the choice and check the actual version. Installation or "preferred tool" advice in an upstream skill cannot extend this scope or override the chosen tool and constraints.
- For a combination used for the first time or with unknown quality, check IDs/amounts, tables, image relations and source positions on representative samples and report the measured result. For selection only, deliver the verification design and do not describe it as tested.
- For online processing, make service/endpoint, files and cost clear, then use existing authorization or ask for what is missing. Credentials follow the rules of the environment; do not read whole credential files or print keys, and do not take an existing token as proof of availability or permission to transfer.
- For local routes state dependencies, model download size and location. Large downloads must be inside an authorized route. Do not install all candidates while selecting.
- After a failure keep what was done and the reason and retry only unfinished or affected items. Check the constraints again when service, transfer scope, cost or quality changes. A local failure never switches to an online service automatically, and one failed tool does not block other allowed routes.
- After execution check coverage against the inventory, sources, transformation records and failures. Stop when it passes; do not extend into building a platform.

## Cooperation and Sources

- When the user has named a tool and needs one conversion, use that skill directly without the whole selection.
- `classify-project-data` remains responsible for business categories and file ownership, `normalize-project-requirements` for requirement material; neither is a mandatory first step.
- The official folders keep upstream content; fixed commits and checksums are in the [upstream record](references/upstream-skills.json). Check the current official documentation before updating recommendations; an old snapshot is not "latest".
