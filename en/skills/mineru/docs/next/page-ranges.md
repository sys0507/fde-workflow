<!-- Translated from the Chinese upstream document of opendatalab/MinerU for this workflow package; the content is unchanged. -->

# PDF Page Range Specification

Status: Implemented

`--pages` of the CLI, `page_range` of Python/Doclib/API and the page parameter of the Gradio conversion event use the same syntax; the Gradio interface creates a continuous selection with a double slider.
Page numbers mean the order of pages inside the PDF file, starting at 1. Printed page numbers and PDF page labels are not used.
Internally `page_idx` / `page_indices` still start at 0, and original page indexes are kept after pages are extracted.

## Input Syntax

| Expression | Meaning |
|---|---|
| `5` | page five |
| `1-5` | pages one to five, both included |
| `1-3,7,10-12` | several ranges and single pages |
| `all` | all pages |
| `r1` | the last page |
| `r5-r1` | the last five pages |
| `3-r1` | page three to the last page |

End points are ASCII positive integers (`[1-9][0-9]*`) or lower-case `r` followed by such an integer. `all` can only be used alone.
Whitespace is allowed at the beginning and end and around commas and hyphens, for example ` 1 - 3 , r1 `. Leading zeros, signs, Chinese separators, upper-case `R` / `ALL`, empty items and missing end points are not accepted; `1:5` is not supported slice syntax.

`rN` is resolved with the total number of pages first, then the direction of each range is checked; any reversed range is an error.
`5-3` and `r1-r5` are invalid; `4-r3` is also invalid for a five-page document, and other valid items do not hide it.

Valid pages are the intersection of the ranges with the document, then deduplicated, sorted and merged:

- `8-15` in a ten-page document gives `8-10`.
- `r20-r8` in a ten-page document gives `1-3`.
- `3,1-3,2` gives `1-3`; pages are neither reordered nor copied.
- When the whole expression selects no page, such as `20` in a ten-page document, `page_range_invalid` is returned.

## Unspecified and All

An empty string, pure whitespace and `null` where the interface allows it all mean unspecified. The entry chooses the default:

| Entry | When PDF pages are not specified |
|---|---|
| `mineru parse` / Doclib parsing | first 10 pages the first time, or all when there are fewer |
| Doclib reading content | first 10 pages the first time; keeps the existing window with a continuation cursor |
| Doclib exporting content | exports cached content |
| Python `parse` / `parse_async` | all |
| V1 Parse Jobs / `MinerUApiParser` | all |
| `mineru-kit parse` | all |
| Gradio PDF | all by default; with `--max-pages M` the first M pages, or all when there are fewer |

An explicit `all` selects all PDF pages; reading/exporting content is still limited by the cache that is actually available.
Limits for non-PDF parsing are unchanged: pages (including `all`) cannot be set explicitly; Gradio clears and hides this control for non-PDF files.
Gradio shows the page control only for uploaded PDFs, the same for all levels including Flash. The configured page limit also applies to direct calls of the Gradio conversion event; an explicit selection above it reports `page_range_invalid`.

## Input and Output

```bash
mineru parse report.pdf --pages "1-3,7,r2-r1"
mineru parse report.pdf --pages all
mineru-kit parse report.pdf -o result.md --pages "r5-r1"
```

```python
from mineru.parser import parse

result = parse("report.pdf", tier="flash", page_range="1,3,r1")
```

```json
{
  "tier": "flash",
  "files": [{"source": {"type": "file_id", "file_id": "file-example"}, "page_range": "1-3,r1"}],
  "output_formats": ["middle_json"]
}
```

Resolved API/Doclib ranges, coverage, continuation commands, parse records and new cache file names use positive integers with hyphens.
For example, `1-3,r1` in a ten-page document is output as `1-3,10`, `5-5` as `5`, and an empty coverage as an empty string.
Parsing rules and queued V1 requests may keep `rN` / `all` while the total number of pages is unknown; they are resolved during actual parsing.

## Errors and Implementation

The common error code is `page_range_invalid` with type `invalid_request_error`. Python raises `InvalidRequestError`; CLI and Gradio keep the meaning of the error. A syntax error when creating a V1 job returns HTTP 400 with `error.param` pointing to `files.<index>.page_range`. Errors found when resolving against the total number of pages are returned as file-level errors of the asynchronous job.

The shared implementation in `mineru/parser/page_range.py` handles syntax, resolution, formatting and page counts. An empty range inside the cache means an empty set, not the user's "unspecified". Exporting cached content with an unknown total can use absolute pages or the whole cache; `r1` must not be inferred from the largest cached page.

## Compatibility with Old Results

Old Doclib result ranges of positive integers with the ASCII `~` (for example `1~5,8`) can be read directly and coexist with results in the new format. Reading content, cache hits, coverage and compaction share this rule; a changed page separator does not require rebuilding the database, parsing again or changing the data folder.

Old cache files are still read with the original range and file name in the database record, for example `1~5_timestamp.json`. Ranges returned to callers, new parse records and normal compaction output use hyphens, for example `1-5,8`. Reading and displaying results neither changes old records in place nor renames old cache files.

The compatibility applies only to resolved historical results and metadata. It does not relax input of new requests or extend to old parsing rules or pending jobs. New requests still use `1-5`, `r1` and `all`. The full-width tilde and negative page numbers such as `-1` / `-5~-1` are not supported, and resolved results must not contain an unresolved `rN` or `all`.
