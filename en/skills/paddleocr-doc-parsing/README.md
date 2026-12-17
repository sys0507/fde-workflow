# paddleocr-doc-parsing: parse complex layouts online

> This page is for people. It was written for this workflow package and is not upstream content. The Agent follows [SKILL.md](SKILL.md), which keeps the upstream text.

Uses the official PaddleOCR interface to parse PDFs and images. It is good at tables, formulas, stamps, charts and several columns, and outputs Markdown and JSON.

**It sends files to an online service.** This is not an offline solution.

## When to use it

| Situation | Use |
|---|---|
| Invoices, financial reports, papers and other complex layouts that may be uploaded | this skill |
| Files must not leave your environment | local `mineru` or `docling` |
| The tool is not chosen yet | `prepare-business-data` |

PaddleOCR can also be deployed locally, but that is another route and not part of this skill.

## Before you start

1. Make sure these files **may be sent out** and it is settled how personal data is handled.
2. Install the `paddleocr` command line.
3. Set the environment variable `PADDLEOCR_ACCESS_TOKEN` yourself. Never paste the token into the conversation.

## How to call it

Codex: `$paddleocr-doc-parsing`. Claude Code: `/paddleocr-doc-parsing`. For example:

- "This invoice may be uploaded. Please extract the table."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Parse a complex layout**

```text
Use `paddleocr-doc-parsing` to parse <file path>, extract tables, formulas and text,
and save the result in <output folder>.
This file is approved for upload to the online service. Upload only this file and do not process others.
The token is set in an environment variable. Do not display it.
```

**Only some pages**

```text
Use `paddleocr-doc-parsing` to parse only pages <page range> of <file path>.
Tell me what will be sent before the upload and execute after I confirm.
```

## Common commands

```bash
paddleocr api --model_type doc_parsing --file_path "./report.pdf" --output result.json --save_resources ./resources
paddleocr api --model_type doc_parsing --file_path "./large.pdf" --page_ranges "1-5,10"
```

For flat, clear scans or screenshots `--use_doc_unwarping False --use_doc_orientation_classify False` is faster. Do not use it for photos, curved pages or unknown orientation.

## What you get

Markdown text, image links and layout images of each page, saved as JSON.

## Common problems

| Symptom | Cause |
|---|---|
| Authentication failed | the token is missing or expired |
| Quota exceeded, too many requests | a limit of the interface was reached |
| No content recognized | a blank page, or no recognizable text in the image |

## How it connects to other skills

Called after `prepare-business-data` has chosen it. Price and quota change; check the official information before use.

## Source, license and trial results

- Upstream: PaddlePaddle/PaddleOCR, Apache-2.0 license, see `UPSTREAM-LICENSE`. The fixed version is recorded in `prepare-business-data/references/upstream-skills.json`.
- It has not been called in this workflow yet.
