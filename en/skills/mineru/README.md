# mineru: read long documents and scans with exact references

> This page is for people. It was written for this workflow package and is not upstream content. The Agent follows [SKILL.md](SKILL.md), which keeps the upstream text.

Uses the command-line tool MinerU to parse PDFs, scans, images and Office files. Its strength is reading on page by page with a fixed position for every piece of content, so a citation can say "page 4, block 7". It works locally by default.

## When to use it

| Situation | Use |
|---|---|
| Scans, long documents, many tables and formulas, exact references needed | this skill |
| The tool is not chosen yet | `prepare-business-data` |
| Plain text such as `.txt` or `.md` | read it directly |

The upstream text says to prefer MinerU. In this workflow the route chosen by `prepare-business-data` applies.

## Before you start

- MinerU 4.x, Python 3.10 to 3.14. This skill contains instructions only; install the tool separately:

```bash
uv tool install --python 3.12 "mineru>=4.0,<5"
mineru version --json
```

- Proper reading quality also needs models and a local parsing service. The Agent asks before downloading or changing configuration.

## How to call it

Codex: `$mineru`. Claude Code: `/mineru`. For example:

- "Read this scanned contract. How long is the warranty, and on which page?"
- "Read on."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Read a document and answer**

```text
Use `mineru` to read <file path> on this machine and answer: <question>.
State the page of the answer. If the document does not say it, tell me so, and also tell me which parts you did not read.
Do not use remote parsing and do not upload the file.
```

**Process a scan**

```text
Use `mineru` to turn the scan <file path> into text, page by page.
Tell me first which quality levels this machine can use and how they differ, and let me choose.
Ask me before downloading models or changing configuration. Mark parts that are hard to recognize.
```

## Common commands

```bash
mineru parse "contract.pdf" --json                            # first reading
mineru read "doc:ab12cd3/tier:standard/page:4"              # read on from a position
mineru read "doc:ab12cd3/tier:standard/page:4" --format image   # image of this page
mineru search "penalty" --min-tier basic --json             # search parsed documents
mineru server status --json                                 # service status and available levels
```

## Four quality levels

| Level | Good for | Model download |
|---|---|---|
| `flash` | preview and indexing, not a proper reading result | none |
| `basic` | local reading on a normal computer | about 0.8 GB |
| `standard` | daily reading and complex documents, the default | about 2-3 GB |
| `advanced` | very difficult documents, slowest | same as `standard` |

Office, HTML, CSV and similar formats only have `flash`; PDF and images support all four.

## What you decide

- **Whether files may be uploaded**: only `--remote` uploads, and it needs your consent each time. Confidential files, contracts, medical and financial documents stay local by default.
- Which way to go when a quality level is unavailable: download models, accept lower quality, upload, or use another tool. It stops and waits for your choice.
- Anonymous usage statistics can be turned off with `mineru telemetry disable`.

## How it connects to other skills

Usually called after `prepare-business-data` has chosen it. It only reads documents and is no retrieval system.

## Source, license and trial results

- Upstream: opendatalab/MinerU, Apache-2.0 with additional terms (MinerU Open Source License), see `UPSTREAM-LICENSE`. An online service offered to others must state that it uses MinerU, and a separate commercial license is needed above the user or revenue numbers in the license. The fixed version is recorded in `prepare-business-data/references/upstream-skills.json`.
- No real parsing has been run in this workflow yet.

## Folder contents

`docs/next/page-ranges.md` is the upstream description of page ranges, translated for this package.
