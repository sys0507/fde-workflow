# docling: convert documents to Markdown or JSON

> This page is for people. It was written for this workflow package and is not upstream content. The Agent follows [SKILL.md](SKILL.md), which keeps the upstream text.

Uses the open-source tool Docling to read PDF (including scans), Word, PowerPoint, Excel, HTML, images, audio and more, and converts them to Markdown (easy to read) or JSON (keeps the structure). It can run entirely on your machine.

## When to use it

| Situation | Use |
|---|---|
| You have chosen Docling, or have a mix of Office and PDF formats | this skill |
| The tool is not chosen yet | `prepare-business-data` |
| You read a long document page by page and need page and paragraph references | `mineru` |
| Complex tables, formulas or stamps, and an online service is allowed | `paddleocr-doc-parsing` |

## Before you start

- Python 3.10 or later. This skill contains instructions only and **does not install Docling**.
- The first PDF conversion downloads models; keep an eye on disk space and network.

## How to call it

Codex: `$docling`. Claude Code: `/docling`. For example:

- "Convert report.pdf to Markdown."
- "Extract the tables from these Word files."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Convert a document**

```text
Use `docling` to convert <file path> to Markdown on this machine and save it in <output folder>.
Tell me whether it succeeded, how many pages there are and whether tables or images were lost.
If Docling is not installed, tell me first and do not install it automatically.
```

**Extract tables only**

```text
Use `docling` to extract all tables from <file path> into <output folder> and state the page of each table.
Spot-check headers, merged cells and numbers, and list doubtful ones separately.
```

## Most common commands

```bash
docling report.pdf --to md --output output-folder
docling report.pdf --to json --output output-folder

# run once without installing
uvx --from docling docling report.pdf --to md --output output-folder
```

## Choose by need

| Need | Use | Document |
|---|---|---|
| Convert once and read | command line | `references/cli.md` |
| Batches, tuning, use inside a program | Python SDK | `references/python-sdk.md` |
| Only a few fixed fields | structured extraction (beta) | `references/extraction.md` |
| Chunks for retrieval | chunking and framework integration | `references/rag.md` |
| Processing by a remote service | service client | `references/service-client.md` |
| As few dependencies as possible | docling-slim | `references/slim-packaging.md` |

## Notes

- Almost empty, repeated or garbled output usually means a scan or complex layout. Try again with OCR or `--pipeline vlm`.
- A remote service means the file leaves your machine; get permission first.
- The result is not guaranteed to match the original; spot-check amounts, IDs and tables.

## How it connects to other skills

Usually called after `prepare-business-data` has chosen it; the result goes to retrieval or the ontology.

## Source, license and trial results

- Upstream: docling-project/docling, MIT license, see `UPSTREAM-LICENSE`. The fixed version is recorded in `prepare-business-data/references/upstream-skills.json`.
- No real parsing has been run in this workflow yet.
