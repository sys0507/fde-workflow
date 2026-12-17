<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# Docling 命令行参考

要了解任意受支持文档的内容，`docling` 命令行最快。它随 `docling` 包提供（`pip install docling`），不需要写代码。凡是 Agent 无法直接打开的文件，需要读取、转换或提取内容时都可以用：首先是 PDF，也包括 DOCX、PPTX、XLSX、HTML、Markdown、AsciiDoc、CSV、图片、音频和 XML。

权威的参数列表：<https://docling-project.github.io/docling/reference/cli/>（或 `docling --help`）。本文是按任务整理的摘要。

## 基本用法

```bash
docling <source> [--to md|json|html|text|doctags] [--output DIR]
```

- `<source>` 可以是**本地路径或 http(s) URL**，两者都能直接用。
- 输出文件以输入命名（`report.pdf` → `report.md`）。
- `--output` 默认是当前目录，用 `--output /tmp/` 改到别处。
- 只有一个输入和一种输出格式时，可以用 `--output-file PATH` 写到指定文件名，而不按输入命名。
- `--to` 可以重复，一次输出多种格式。

```bash
docling report.pdf --to md --output /tmp/              # Markdown (readable)
docling report.pdf --to json --output /tmp/            # DoclingDocument JSON (lossless)
docling https://arxiv.org/pdf/2408.09869 --to md       # convert a URL
docling report.pdf --to md --to json --output /tmp/    # both at once
docling report.pdf --to dclx --output-file /tmp/named-result.dclx
```

支持的输入格式包括：`pdf`、`docx`/`doc`、`pptx`/`ppt`、`xlsx`/`xls`、`html`、`md`、`asciidoc`、`csv`、`odt`/`ods`/`odp`、图片、`audio` 和几种 XML。用 `--from`（可重复）限制或强制识别格式，例如 `--from pdf --from docx ./inbox` 批量转换一个目录。

## 选择处理管线（PDF / 图片）

对 PDF 和图片，Docling 有三类管线，用 `--pipeline` 选择。

| 管线 | 参数 | 最适合 | 取舍 |
|---|---|---|---|
| **标准**（默认） | `--pipeline standard` | 电子版 PDF、追求速度 | 只用 CPU 也可以；扫描页由 OCR 处理 |
| **VLM** | `--pipeline vlm` | 复杂版式、手写、公式、带文字的图 | 需要 GPU（或 Apple MPS）；较慢 |
| **原生** | `--pipeline native --from pdf` | 最快地取出电子版 PDF 中已有的文字和图片 | 完全不用模型：没有阅读顺序、标题或表格；只支持 PDF |

```bash
docling report.pdf --pipeline vlm --output /tmp/
docling report.pdf --pipeline vlm --vlm-model granite_docling --output /tmp/
docling report.pdf --pipeline vlm --vlm-model smoldocling --output /tmp/
docling report.pdf --pipeline vlm --vlm-model nemotron_parse_v2 --output /tmp/
docling report.pdf --pipeline native --from pdf --output /tmp/
```

PDF 中可见的横线和竖线默认作为阅读顺序的信号。要和不用线条的排序作比较时，可以关闭：

```bash
docling report.pdf --from pdf --no-reading-order-separators --output /tmp/
```

排查 VLM 解析问题时，加 `--debug-vlm-native-output`，把每页未解析的模型响应保存到共用的 `debug_<document>/` 目录。

选择指南：

| 文档 | 使用 |
|---|---|
| 电子版 PDF（文字可选中） | 标准（快，不需要 GPU） |
| 扫描件 / 只有图像的 PDF | 标准加 OCR；要最好质量用 `--pipeline vlm` |
| 复杂/多栏版式、密集表格 | `--pipeline vlm` |
| 手写或公式 | `--pipeline vlm`（标准 OCR 处理不了） |
| 隔离网络 / 没有 GPU | 标准 |
| 速度优先、准确度其次 | 标准加 `--no-ocr` 和/或 `--no-tables` |
| 只要电子版 PDF 的原始文字/图片，不需要结构 | `--pipeline native --from pdf` |

## OCR（扫描 PDF 和图片）

标准管线默认开启 OCR，可以这样控制：

```bash
docling scan.pdf --ocr-engine easyocr --output /tmp/     # default engine
docling scan.pdf --ocr-engine rapidocr --output /tmp/    # lightweight
docling scan.pdf --ocr-engine tesserocr --output /tmp/   # needs system Tesseract
docling scan.pdf --ocr-engine ocrmac --output /tmp/      # macOS Vision (mac only)
docling scan.pdf --force-ocr --output /tmp/              # re-OCR even extractable text
docling report.pdf --no-ocr --output /tmp/               # skip OCR (faster)
docling scan.pdf --ocr-lang eng,deu --output /tmp/       # the engine's own codes
docling scan.pdf --ocr-lang iso:en,iso:de --output /tmp/ # BCP-47 tags behind `iso:`
```

OCR 引擎是可选依赖，`feat-ocr-*` 见 [slim-packaging.md](slim-packaging.md)。

## 表格、内容增强和其他

```bash
docling report.pdf --no-tables --output /tmp/            # skip table structure (faster)
docling report.pdf --table-mode accurate --output /tmp/  # vs. fast
docling report.pdf --layout-engine docling_layout_default --output /tmp/  # choose layout engine
docling report.pdf --table-structure-engine docling_tableformer_v2 --output /tmp/  # choose table engine
docling report.pdf --enrich-code --output /tmp/          # code understanding
docling report.pdf --enrich-formula --output /tmp/       # formula understanding
docling report.pdf --enrich-picture-classes --output /tmp/
docling report.pdf --enrich-picture-description --output /tmp/
```

## 常见情况

| 情况 | 处理 |
|---|---|
| 扫描件 / 只有图像的 PDF | 标准加 OCR，或 `--pipeline vlm` |
| 有密码的 PDF | `--pdf-password PASSWORD`（密码错误时抛出 `ConversionError`） |
| 很大的文档（500 页以上） | 标准，加 `--no-tables` 提速；设置 `--device` / `--num-threads` |
| 只需要文档的一部分 | `--page-range 1-4`（或单页 `--page-range 4`）；页码从 1 开始 |
| 复杂 / 多栏版式 | `--pipeline vlm`（标准管线可能排错阅读顺序） |
| 手写或公式 | 只能用 `--pipeline vlm` |
| 输出几乎为空 | 开启 OCR，或改用 `--pipeline vlm` |
| 出现 `�` 替换字符 | 换一个 `--ocr-engine`，或用 `--pipeline vlm` |
| 同一行重复很多次 | `--pipeline vlm`（或混合模式 `force_backend_text`，仅 Python SDK） |
| 明确选择 GPU/CPU | `--device cuda` / `--device cpu` / `--device mps` |
| HTML 里的图片在远程主机上 | `--html-image-fetch remote`；需要认证时加 `--html-image-headers '{"Authorization": "Bearer T"}'`（只发给源页面所在的源，或发给每个 `--html-image-headers-origin https://cdn.example.com`） |

## 从命令行使用远程 VLM 服务

命令行可以用 `--pipeline vlm --enable-remote-services` 把页面交给远程 VLM，但端点 URL、模型名和 API 密钥必须通过 **Python SDK**（`ApiVlmOptions`）配置，见 [python-sdk.md](python-sdk.md)。没有设置 `--enable-remote-services` 时，Docling 会阻止对外的 HTTP 请求。

> 不要和把**整个**转换交给 `docling-serve` 端点混淆，那是 `docling convert-remote` 和服务客户端，见 [service-client.md](service-client.md)。

## 离线模型

在隔离网络中运行时，先下载模型，再让命令行指向它们：

```bash
docling-tools models download --output-dir /models   # fetch model artifacts
docling report.pdf --artifacts-path /models --output /tmp/
```

`--artifacts-path` 会覆盖默认的 Hugging Face 缓存；也可以设置 `HF_HOME` 来移动该缓存。

## 快速核对清单

对保真度有要求的转换，完成后检查输出：

- 页数与原件大致相符（不符时用 `--pipeline vlm` 重跑）。
- Markdown 不是几乎为空（为空时开启 OCR / VLM）。
- 应有的表格都在（去掉 `--no-tables`；试试 `--pipeline vlm`）。
- 没有成片的 `�` 或无休止重复的行（换 OCR 引擎或管线）。
