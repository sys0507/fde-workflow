<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# Docling Python SDK 参考

需要的不只是一次性转换时使用 Python SDK：调整管线、为 RAG 切块、查看文档结构，或把 Docling 嵌入应用。入口是 `DocumentConverter`，行为由按输入格式传入的 **`PipelineOptions`** 子类控制。

## 最小转换

```python
from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("report.pdf")   # local path or http(s) URL

doc = result.document                       # a DoclingDocument
print(doc.export_to_markdown())
data = doc.export_to_dict()                 # structured / lossless
```

`result.status` 说明成功或失败；`result.document` 始终是 `DoclingDocument`。

## 用 PipelineOptions 配置管线

`DocumentConverter(format_options=...)` 把 **`InputFormat`** 映射到 **`FormatOption`**，后者携带该格式的管线选项。

> **API 说明（Docling 2.81+）：** `format_options` 的键必须是 `InputFormat` 枚举成员，值是对应的 `FormatOption`，例如 `{InputFormat.PDF: PdfFormatOption(pipeline_options=PdfPipelineOptions(...))}`。使用 `{"pdf": PdfPipelineOptions(...)}` 这样的字符串键，运行时会报 `AttributeError: 'PdfPipelineOptions' object has no attribute 'backend'`。

### 标准 PDF 管线

```python
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions

pipeline_options = PdfPipelineOptions(
    do_ocr=True,                  # OCR scanned/image regions (False to skip)
    do_table_structure=True,      # detect table structure (False = faster)
    do_code_enrichment=False,     # code understanding
    do_formula_enrichment=False,  # formula understanding
    generate_page_images=False,   # keep page raster images on the document
)

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options),
    }
)
result = converter.convert("report.pdf")
```

常用的 `PdfPipelineOptions` / 基础字段：

| 字段 | 作用 |
|---|---|
| `do_ocr` | 运行 OCR（默认引擎 EasyOCR） |
| `do_table_structure` | 识别表格结构 |
| `do_code_enrichment` / `do_formula_enrichment` | 增强代码 / 公式 |
| `code_formula_options` | 代码/公式模型、裁剪边距（`expansion_factor`），以及停止重复输出（`stop_on_repetition`，默认开启） |
| `ocr_options` | 选择 OCR 引擎及其参数（见下） |
| `table_structure_options` | 例如 `TableFormerMode.ACCURATE` 与 `FAST` |
| `heading_hierarchy_options` | 推断章节标题层级；默认关闭（见下） |
| `use_reading_order_separators` | 把可见的 PDF 线条作为阅读顺序信号；默认开启 |
| `images_scale` / `generate_page_images` | 控制栅格化 |
| `accelerator_options` | 选择设备 / 线程数 |
| `artifacts_path` | 使用预先下载的模型文件（离线） |
| `enable_remote_services` | 控制所有对外 HTTP（使用任何远程模型都必须开启） |

### 选择 OCR 引擎

```python
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions, RapidOcrOptions, TesseractOcrOptions, OcrMacOptions,
)

# Default is EasyOCR:
opts = PdfPipelineOptions(do_ocr=True)
# Alternatives:
opts = PdfPipelineOptions(do_ocr=True, ocr_options=RapidOcrOptions())    # lightweight
opts = PdfPipelineOptions(do_ocr=True, ocr_options=TesseractOcrOptions())# system Tesseract
opts = PdfPipelineOptions(do_ocr=True, ocr_options=OcrMacOptions())      # macOS only
```

每个引擎都是可选依赖，见 [slim-packaging.md](slim-packaging.md)。

OCR 也可以在远程 KServe v2 / Triton 服务上运行。页面裁片会发到该服务，因此必须设置 `enable_remote_services=True`：

```python
from docling.datamodel.pipeline_options import KserveV2OcrOptions

opts = PdfPipelineOptions(
    do_ocr=True,
    enable_remote_services=True,   # REQUIRED for KserveV2OcrOptions
    ocr_options=KserveV2OcrOptions(url="localhost:8001", model_name="rapidocr"),
)
```

### 恢复标题层级

不开启这一步时，PDF 标题全部是 `level=1`。它按以下优先顺序推断层级：PDF 书签、大纲编号（`PART I` / `1.` / `1.1` / `(a)`）和字体样式。

```python
from docling.datamodel.pipeline_options import (
    HeadingHierarchyOptions,
    PdfPipelineOptions,
)

opts = PdfPipelineOptions(
    heading_hierarchy_options=HeadingHierarchyOptions(enabled=True),
    generate_parsed_pages=True,  # required by the font-style signal only
)
```

服务端对应的选项是 `do_pdf_heading_hierarchy` 加 `pdf_heading_hierarchy_options`。

### 选择加速设备

```python
from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
from docling.datamodel.pipeline_options import PdfPipelineOptions

opts = PdfPipelineOptions(
    accelerator_options=AcceleratorOptions(device=AcceleratorDevice.CUDA, num_threads=8),
)
```

## 原生 PDF 管线（不用模型）

只用 docling-parse 取出 PDF 中已有的内容：每个原生文本单元对应一个文本项，每张嵌入位图对应一张图片。非常快，但结果没有阅读顺序、标题或表格。只支持 PDF 输入。

```python
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import NativePdfPipelineOptions
from docling.document_converter import DocumentConverter, NativePdfFormatOption
from docling_core.types.doc.page import TextCellUnit

pipeline_options = NativePdfPipelineOptions(
    text_cell_unit=TextCellUnit.LINE,  # or WORD / CHAR
    generate_page_images=True,  # parse *and* render each page; False = parse only
    images_scale=2.0,  # 144 DPI page images
    generate_picture_images=True,  # decode the embedded bitmaps
    # parser_threads defaults to all but one CPU thread (no model runs here, so
    # accelerator_options.num_threads does not apply)
)

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: NativePdfFormatOption(pipeline_options=pipeline_options)
    }
)
result = converter.convert("report.pdf")
```

命令行写法：`docling report.pdf --pipeline native --from pdf`。

## VLM 管线（本地推理）

把每页作为图像交给视觉语言模型处理，取代版面加 OCR 的组合。最适合复杂版式、手写和公式。

```python
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import VlmPipelineOptions
from docling.datamodel import vlm_model_specs
from docling.pipeline.vlm_pipeline import VlmPipeline

pipeline_options = VlmPipelineOptions(
    vlm_options=vlm_model_specs.GRANITEDOCLING_TRANSFORMERS,
    generate_page_images=True,
)
converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_cls=VlmPipeline,
            pipeline_options=pipeline_options,
        )
    }
)
result = converter.convert("report.pdf")
```

模型预设（`docling.datamodel.vlm_model_specs`）：

| 预设 | 后端 | 设备 | 说明 |
|---|---|---|---|
| `GRANITEDOCLING_TRANSFORMERS` | HF Transformers | CPU/GPU | 默认（命令行 `--vlm-model granite_docling`） |
| `SMOLDOCLING_TRANSFORMERS` | HF Transformers | CPU/GPU | 更轻（命令行 `--vlm-model smoldocling`） |
| `GRANITEDOCLING_VLLM` | vLLM | GPU | 高吞吐批处理 |
| `GRANITEDOCLING_MLX` | MLX | Apple MPS | M 系列 Mac |

### 混合模式（`force_backend_text`）：仅 SDK

文字区域用确定性的 PDF 文本提取，图片和表格交给 VLM。可以减少文字较多的页面上的幻觉。

```python
pipeline_options = VlmPipelineOptions(
    vlm_options=vlm_model_specs.GRANITEDOCLING_TRANSFORMERS,
    force_backend_text=True,     # hybrid
    generate_page_images=True,
)
```

## VLM 管线（远程 API）：仅 SDK

把页面图像发给任意兼容 OpenAI 的端点（vLLM、LM Studio、Ollama 或托管 API）。端点 URL / 模型 / 密钥只能在这里配置，命令行不支持。

```python
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import VlmPipelineOptions
from docling.datamodel.pipeline_options_vlm_model import ApiVlmOptions, ResponseFormat
from docling.pipeline.vlm_pipeline import VlmPipeline

vlm_opts = ApiVlmOptions(
    url="http://localhost:8000/v1/chat/completions",
    params=dict(model="ibm-granite/granite-docling-258M", max_tokens=4096),
    headers={"Authorization": "Bearer YOUR_KEY"},  # omit if not needed
    prompt="Convert this page to docling.",
    response_format=ResponseFormat.DOCTAGS,
    timeout=120,
)
pipeline_options = VlmPipelineOptions(
    vlm_options=vlm_opts,
    generate_page_images=True,
    enable_remote_services=True,   # REQUIRED — gates all outbound HTTP
)
converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_cls=VlmPipeline, pipeline_options=pipeline_options
        )
    }
)
result = converter.convert("report.pdf")
```

使用任何远程模型都必须设置 `enable_remote_services=True`；Docling 默认阻止对外 HTTP。

> 要把*整个*转换（而不只是 VLM 步骤）交给远程服务，用服务客户端，见 [service-client.md](service-client.md)。

## 为 RAG 切块

切块只能用 SDK。**混合切块器**先按标题层级切分，再按 token 数细分过大的章节。要传入 `BaseTokenizer` 对象（分词器 API 在 docling-core 2.8.0 变更，不再接受原始字符串）。

```python
from docling.chunking import HybridChunker
from docling_core.transforms.chunker.tokenizer.huggingface import HuggingFaceTokenizer

tokenizer = HuggingFaceTokenizer.from_pretrained(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    max_tokens=512,
)
chunker = HybridChunker(tokenizer=tokenizer, merge_peers=True)

for chunk in chunker.chunk(result.document):
    embed_text = chunker.contextualize(chunk)   # heading-prefixed text to embed
    print(chunk.meta.headings)                  # heading breadcrumb
    print(chunk.meta.origin.page_no)            # source page
```

OpenAI 分词器（需要 `pip install 'docling-core[chunking-openai]'`）：

```python
import tiktoken
from docling_core.transforms.chunker.tokenizer.openai import OpenAITokenizer

tokenizer = OpenAITokenizer(
    tokenizer=tiktoken.encoding_for_model("text-embedding-3-small"),
    max_tokens=8192,
)
```

切块需要 `feat-chunking` 可选依赖，见 [slim-packaging.md](slim-packaging.md)。

## 查看文档结构

```python
doc = result.document

for item, level in doc.iterate_items():
    if item.label.name == "SECTION_HEADER":
        print(f"{'#' * level} {item.text}")

for table in doc.tables:
    print(table.export_to_dataframe())   # pandas DataFrame
    print(table.export_to_markdown())

for picture in doc.pictures:
    print(picture.caption_text(doc))     # caption if present
```

## 批量转换与错误处理

用 `convert_all` 转换多个来源，不让一个坏文件中断整批。逐份检查 `result.status`（一个 `ConversionStatus`）。

```python
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import ConversionStatus, InputFormat

converter = DocumentConverter(
    allowed_formats=[InputFormat.PDF, InputFormat.DOCX],   # reject everything else
)

sources = ["a.pdf", "b.docx", "https://example.com/c.pdf"]
for result in converter.convert_all(sources, raises_on_error=False):
    if result.status == ConversionStatus.SUCCESS:
        print(result.input.file.name, "->", len(result.document.pages), "pages")
    elif result.status == ConversionStatus.PARTIAL_SUCCESS:
        print(result.input.file.name, "partial:", result.errors)
    else:  # FAILURE / SKIPPED
        print(result.input.file.name, "failed:", result.errors)
```

- `raises_on_error=True`（默认）在第一次失败时抛出异常；设为 `False` 则收集每个输入的结果。
- `ConversionStatus` 的取值：`SUCCESS`、`PARTIAL_SUCCESS`、`FAILURE`、`SKIPPED`、`PENDING`、`STARTED`。
- `allowed_formats=` 限制转换器接受的输入格式。

## 音频 / 视频（语音转写）

Docling 通过 ASR 管线把音频（和视频）转写成 `DoclingDocument`。需要 `format-audio`（或 `format-video`）可选依赖。

```python
from docling.datamodel import asr_model_specs
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import AsrPipelineOptions
from docling.document_converter import AudioFormatOption, DocumentConverter
from docling.pipeline.asr_pipeline import AsrPipeline

pipeline_options = AsrPipelineOptions()
pipeline_options.asr_options = asr_model_specs.WHISPER_TURBO

converter = DocumentConverter(
    format_options={
        InputFormat.AUDIO: AudioFormatOption(
            pipeline_cls=AsrPipeline,
            pipeline_options=pipeline_options,
        )
    }
)
result = converter.convert("interview.wav")
print(result.document.export_to_markdown())   # timestamped transcript
```

命令行也可以转写：`docling interview.wav --to md --output /tmp/`。

视频文件（`.mp4`、`.mov`、`.mkv`、`.webm`、`.avi`）使用 `VideoPipeline` 和 `VideoPipelineOptions`，还会抽取画面帧。`max_sampled_frames` 默认 `200`（设为 `None` 不限制）。设置了 `document_timeout` 时，所有 FFmpeg 调用共用这个时间预算；用完时返回 `PARTIAL_SUCCESS` 和一个 `TIMEOUT` 错误（`result.has_timeout_errors()`）。

## 导出图片和表格

要保留并导出页面/插图图像，先让管线生成它们，再选择导出时怎样引用图像。

```python
from docling.datamodel.pipeline_options import PdfPipelineOptions

opts = PdfPipelineOptions(
    generate_page_images=True,
    generate_picture_images=True,
    images_scale=2.0,            # higher-resolution rasters
)
```

```python
from docling_core.types.doc import ImageRefMode

doc = result.document

# Save Markdown/HTML with images embedded (base64) or referenced (separate files)
doc.save_as_markdown("out.md", image_mode=ImageRefMode.EMBEDDED)
doc.save_as_markdown("out.md", image_mode=ImageRefMode.REFERENCED)
doc.save_as_html("out.html", image_mode=ImageRefMode.REFERENCED)

# Tables → pandas / CSV
for table in doc.tables:
    df = table.export_to_dataframe(doc=doc)
    df.to_csv("table.csv", index=False)

# Figures → PNG files (needs generate_picture_images=True)
for i, pic in enumerate(doc.pictures):
    img = pic.get_image(doc)
    if img is not None:
        img.save(f"figure_{i}.png")
```

### 再次转换已保存的 DoclingDocument JSON

再次转换 `.json` 格式的 DoclingDocument（例如重新导出）时，会忽略指向本地文件的图片引用（路径、`file:` URI）并给出警告；嵌入的 `data:` 图片和 `http(s)` URL 会保留。因此用 `ImageRefMode.REFERENCED` 保存的文档再转换后没有图片。对可信的文件可以主动开启（仅 SDK；命令行始终忽略）：

```python
from docling.datamodel.backend_options import DeclarativeBackendOptions
from docling.datamodel.base_models import InputFormat
from docling.document_converter import DocumentConverter, DoclingJSONFormatOption

converter = DocumentConverter(format_options={
    InputFormat.JSON_DOCLING: DoclingJSONFormatOption(
        backend_options=DeclarativeBackendOptions(enable_local_fetch=True)
    ),
})
```

或者用 `ImageRefMode.EMBEDDED` 保存，让 JSON 自带图片。

## HTML：远程主机上的图片

HTML 图片下载默认关闭。在 HTML 后端选项中开启；下载只连接公共地址，每次重定向都重新检查，并在达到 `max_remote_image_bytes` 时停止。

```python
from docling.datamodel.backend_options import HTMLBackendOptions
from docling.datamodel.base_models import InputFormat
from docling.document_converter import DocumentConverter, HTMLFormatOption

html_options = HTMLBackendOptions(
    fetch_images=True,
    enable_remote_fetch=True,
    headers={"Authorization": "Bearer TOKEN"},  # optional
    # Origins that receive `headers`. Default (None): only the source page's
    # origin; local files/streams then get no headers.
    headers_allowed_origins=["https://example.com", "https://cdn.example.com"],
)
converter = DocumentConverter(
    format_options={InputFormat.HTML: HTMLFormatOption(backend_options=html_options)}
)
```
## 离线 / 隔离网络的模型

先下载模型文件，再让转换指向它们，这样运行时不需要网络。

```bash
docling-tools models download --output-dir /models   # fetch artifacts
```

```python
from pathlib import Path
from docling.datamodel.pipeline_options import PdfPipelineOptions

opts = PdfPipelineOptions(artifacts_path=Path("/models"))
```

`artifacts_path`（所有 `PipelineOptions` 都有）会覆盖默认的 Hugging Face 缓存。也可以设置 `HF_HOME` 移动该缓存。命令行写法是 `docling report.pdf --artifacts-path /models`。

## 查看版本

```python
from importlib.metadata import version
print(version("docling"), version("docling-core"))
```
