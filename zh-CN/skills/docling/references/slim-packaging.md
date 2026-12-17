<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# docling-slim 打包与可选依赖

`docling-slim` 与 `docling` 是同一份代码，但**没有默认依赖**：通过可选依赖，只选需要的格式、OCR 引擎、模型和功能。这样环境更小，也不会装上用不到的大包（torch、OCR 引擎、VLM 相关）。

- `pip install docling` → 什么都带的元包（等同 `docling-slim[standard]`）。
- `pip install docling-slim[...]` → 自己决定装什么。

## 按目标选择

| 目标 | 安装 |
|---|---|
| PDF → Markdown/JSON，不用机器学习，带命令行 | `docling-slim[format-pdf,cli]` |
| 只连接远程服务（没有本地模型） | `docling-slim[service-client]` |
| Office 文件（DOCX/PPTX/XLSX） | `docling-slim[format-office]` |
| 网页（HTML + Markdown） | `docling-slim[format-web]` |
| 扫描 PDF，用轻量 OCR 引擎 | `docling-slim[format-pdf,feat-ocr-rapidocr]` |
| 本地版面/表格/OCR 模型 | `docling-slim[models-local]` |
| 本地 VLM 管线 | `docling-slim[models-vlm-inline]` |
| 为 RAG 切块 | `docling-slim[feat-chunking]` |
| 默认包的全部内容 | `docling-slim[standard]` |
| 全部可选功能 | `docling-slim[all]` |

可选依赖可以组合，用逗号分开：`pip install "docling-slim[format-pdf,models-local,feat-ocr-rapidocr,feat-chunking,cli]"`。

## 可选依赖清单

**核心**
- `convert-core`：numpy/pillow/rtree/scipy（多数格式依赖的基础）
- `extract-core`：结构化抽取支持

**格式**
- `format-pdf` (`format-pdf-pypdfium2`, `format-pdf-docling`)
- `format-office` (`format-docx`, `format-pptx`, `format-xlsx`)
- `format-web` (`format-html`, `format-markdown`)
- `format-opendocument`（ODT/ODS/ODP）
- `format-latex`, `format-email`
- `format-xml-jats`, `format-xml-uspto`, `format-xml-xbrl`
- `format-html-render`（用 Playwright 处理由 JS 渲染的 HTML）
- `format-audio`（语音转写）、`format-video`（语音转写 + 说话人区分；需要 C 编译器）

**OCR 引擎**：只装用到的
- `feat-ocr-rapidocr`（轻量）、`feat-ocr-rapidocr-onnx`
- `feat-ocr-easyocr`
- `feat-ocr-tesserocr`（需要系统安装 Tesseract）
- `feat-ocr-mac` (macOS Vision)
- `feat-ocr-nemotron`

**模型**
- `models-local`：torch + docling-ibm-models（本地版面/表格/OCR 模型）
- `models-vlm-inline`：本地视觉语言模型
- `models-remote`：远程模型服务的 Triton 客户端
- `models-onnxruntime`：ONNX 运行时后端

**功能与工具**
- `feat-chunking`：HybridChunker / RAG 切块
- `service-client`：远程 `docling-serve` 客户端 + `docling convert-remote`
- `cli`：`docling` / `docling-tools` 命令行入口

**组合包**
- `standard`：默认的 `docling` 内容：`format-pdf`、`models-local`、`feat-ocr-rapidocr`、`format-office`、`format-web`、`format-latex`、`format-email`、`feat-chunking`、`extract-core`、`service-client`、`cli`。
- `all`：`standard` 加上 VLM、音频、HTML 渲染、全部 XML、远程/onnx 模型和其他 OCR 引擎。（不含需要编译器的 `format-video`。）

> 最终以项目 `pyproject.toml` 的 `[project.optional-dependencies]` 为准。这里的名称无法解析时，去那里查当前写法。

## 说明

- `docling` 命令行需要 `cli` 可选依赖（`standard`/`docling` 已包含）。
- `models-local` 体积最大（会装 torch）；只转换非 PDF 格式或使用远程服务时可以不装。
- 完全不用本地模型转换时，用 `service-client` 并指向 `docling-serve` 端点，见 [service-client.md](service-client.md)。
