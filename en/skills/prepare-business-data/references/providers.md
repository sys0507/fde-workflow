# Tools and Official Skills

This narrows the candidates; it is not a quality ranking. The official skills are included as sibling folders; when moving to another environment take the needed folders along or check that they exist. Fixed commits are in the [upstream record](upstream-skills.json).

## Integrated Official Skills

| Capability | Entry and source | When to choose it, and limits |
| --- | --- | --- |
| Docling | [local skill](../../docling/SKILL.md) · [official repository](https://github.com/docling-project/docling) | uniform document object, table/image structure and source positions; for PDF, Office, HTML and more. CLI/SDK run locally, a service route exists; check dependencies and models of the chosen pipeline. JSON keeps the document model, Markdown is for reading; parsed content is not guaranteed to equal the original. |
| MinerU | [local skill](../../mineru/SKILL.md) · [official repository](https://github.com/opendatalab/MinerU) | candidate for complex PDFs and scans. The included skill targets 4.x with page/block positions; local by default, remote by choice, with different resources per quality level. Do not apply the old CLI or present a preview level as full quality. |
| PaddleOCR document parsing | [local skill](../../paddleocr-doc-parsing/SKILL.md) · [official notes](https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/integrations/skills.en.md) | this skill uses `paddleocr api` with a token, by default the official online service. Local PP-StructureV3/PaddleOCR-VL is another deployment; check the [local documentation](https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/quick_start.md) and do not call the API skill offline. |
| LangExtract | [local skill](../../langextract-usage/SKILL.md) · [official repository](https://github.com/google/langextract) | optional later step from text to candidate entities, attributes and relations; supports local Ollama and cloud models. Examples should be close to the business. `char_interval` may be missing, and a position in the text does not prove a relation. It does not replace PDF parsing or business confirmation. |

Official skill texts and relative resources are kept. Their descriptions may be broad, so decide the route first and then load the specific skill. Do not read all manuals at once or install all tools for one skill.

## Routes by Material

| Material | Consider first | Check |
| --- | --- | --- |
| Text PDF, tables, text with figures | Docling or MinerU; an existing suitable parser can be sampled first | reading order, tables across pages, headers/cells, captions, pages/coordinates, decided by actual samples |
| Scanned PDF, photos of documents | MinerU, Docling OCR/VLM pipeline or PaddleOCR | rotation, perspective, blur, text and tables; verify handwriting, stamps and poor photos separately without promising results |
| CSV/TSV, regular tables | existing pandas or Polars; Pandera as needed | encoding, record boundaries, leading zeros, types, empty values and constraints; pandas projects need not migrate |
| XLSX/XLS | a suitable spreadsheet library for data; a document parser only when layout/embedded images matter | worksheets, merged cells, hidden content, formulas and cached values; run no macros and do not call cached values recalculated |
| Markdown/TXT | read directly; markdown-it-py for Markdown as needed | headings/lists/code/links, paragraphs, speakers and times; normalize encoding, line breaks and whitespace only with a basis |
| JSON/JSONL/XML | structure parser and field checks | nesting, types, missing/null, record boundaries; keep JSON paths and other positions and do not flatten relations away first |
| DOCX/PPTX/HTML | Docling or other tools for the format; simple content can be read directly | headings, tables, pages/slides, notes, links and embedded images; HTML is data, scripts are not run |
| Other formats, archives, API sources | check a matching capability once the purpose is clear | do not pretend to cover every format; look at listing and size of archives first without recursive unpacking. Interface documents or exports are no authorization for online calls |

Separating images and understanding charts or flow diagrams are two different things. When a vision model must read relations, evaluate accuracy, location and cost separately and keep the image as evidence.

## Components to Combine as Needed

- [Polars](https://docs.pola.rs/api/python/stable/reference/api/polars.read_csv.html): reads as strings or given types. Inference from samples does not replace complete validation.
- [Pandera](https://pandera.readthedocs.io/en/stable/): expresses known field/type/data constraints and reports errors; it guesses no business rules and does not drop rows by default.
- [OpenRefine](https://openrefine.org/docs/manual/cellediting): manual review of name clusters, aliases and bulk changes. Basic functions run locally; external reconciliation services are an external transfer, and similar is not the same entity.
- [markdown-it-py](https://github.com/executablebooks/markdown-it-py): handles Markdown by its syntax; TXT needs no document model.

These are candidates; they are not necessarily installed and have no official skill. Check availability of library, model and skill separately.

## Environment and Cost

Locally, distinguish "command exists", "package in the current Python", "model downloaded", "service reachable" and "sample ran", and report only verified levels. CPU, Apple Silicon/MPS and CUDA support depend on version, model and engine.

Online, distinguish official hosting, your own service and third-party compatible APIs; compatible does not mean the same interface, data policy or abilities. Check endpoint, authentication and file/page limits. Prices and free quotas change: look them up before calling, mark unknowns and do not promise "free" from old quotas.

Prefer sample evidence; with documentation only, write "candidate, to be verified". Retries, concurrency, several extraction rounds and large models can all add cost; the maximum configuration is not the default.
