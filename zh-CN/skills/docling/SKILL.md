---
name: docling
description: 用 Docling 读取、解析、转换、抽取或切块任意受支持格式的文档：PDF（电子版或扫描件）、DOCX、PPTX、XLSX、HTML、Markdown、AsciiDoc、CSV、图片、音频和 XML，统一转成 DoclingDocument（Markdown 或结构化 JSON）。遇到无法直接读取的文件时使用，例如“这个 PDF 里写了什么”“转成 Markdown”“提取表格”“切块给 RAG 用”“读这份扫描件”。涵盖 docling 命令行、Python SDK、远程服务客户端（docling-serve）和 docling-slim 的按需安装。
license: MIT
compatibility: 需要 Python 3.10 以上
metadata:
  author: docling-project
  version: "1.0"
  upstream: https://github.com/docling-project/docling
allowed-tools: Bash(docling:*) Bash(docling-tools:*) Bash(python3:*) Bash(python:*) Bash(uvx:*) Bash(uv:*) Bash(pip:*)
---

<!-- 译自上游 docling-project/docling（MIT，见 UPSTREAM-LICENSE）。代码、命令和参数保持原样。 -->

# Docling

Docling 把 PDF、DOCX、PPTX、XLSX、HTML、Markdown、AsciiDoc、CSV、图片、音频和 XML 等文档转成统一的表示 **`DoclingDocument`**，可以导出为 **Markdown**（便于阅读）或 **JSON**（有结构、无损）。需要理解一个无法直接读取的文件时就用 Docling，尤其是 PDF（包括扫描件，可用 OCR 或视觉语言模型处理）。

## 最快能用的方式：命令行

只是想读文档内容时，运行命令行即可。它随 `docling` 包安装，接受本地路径**或** URL：

```bash
docling report.pdf --to md --output /tmp/        # → /tmp/report.md
docling https://example.com/paper.pdf --to json --output /tmp/
```

输出文件以输入命名（`report.pdf` → `report.md`），默认输出到当前目录。多数“这个文件里写了什么”的请求用它就够了。处理管线（标准 / VLM / 原生）、OCR 引擎、表格、扫描件、密码和全部参数见 **[references/cli.md](references/cli.md)**。

## 选择使用方式

| 你需要…… | 用 | 参考 |
|---|---|---|
| 在终端里读取/转换一次文件 | **命令行**（`docling …`） | [references/cli.md](references/cli.md) |
| 在程序里转换、调整管线、批处理、语音转写、导出图片/表格 | **Python SDK**（`DocumentConverter` + `PipelineOptions`） | [references/python-sdk.md](references/python-sdk.md) |
| 从文档中取出指定的、有类型的字段（不是整份文档） | **DocumentExtractor**（结构化抽取，测试版） | [references/extraction.md](references/extraction.md) |
| 把文档切块用于检索 / 送入 RAG 索引 | **切块 + 框架加载器** | [references/rag.md](references/rag.md) |
| 把转换交给远程服务：低延迟、可扩展，本机不需要机器学习依赖或 GPU | **服务客户端**（自建或托管的 docling-serve） | [references/service-client.md](references/service-client.md) |
| 只安装实际用到的依赖 | **docling-slim** 的可选依赖 | [references/slim-packaging.md](references/slim-packaging.md) |

经验做法：

- **本地、一次性、不写代码** → 命令行。
- **自定义管线、切块、结构分析、嵌入应用** → Python SDK。
- **文档很多、要低延迟、不想管理 GPU/机器学习安装、按需扩展** → 用服务客户端连接 `docling-serve` 端点（自建，或托管的 **Docling for IBM watsonx** 服务）。
- **减小安装体积 / 不想装用不到的 torch 和 OCR 引擎** → docling-slim 加指定的可选依赖。

## 不安装直接运行（uvx）

可以不做持久安装，直接运行命令行：

```bash
uvx --from docling docling report.pdf --to md --output /tmp/
```

## 输出约定

- 始终报告转换状态；PDF 还要报告页数。
- 用户没有指定格式时，询问要 **Markdown**（便于阅读）还是 **JSON / DoclingDocument**（有结构、无损）。
- 表格优先用表格对象的 `export_to_markdown()` / `export_to_dataframe()`（Python），见 [references/python-sdk.md](references/python-sdk.md)。
- PDF 转换结果几乎为空、内容重复或满是 `�` 时，原件多半是扫描件或复杂版式，用 OCR 或 `--pipeline vlm` 重试（见 [references/cli.md](references/cli.md)）。
