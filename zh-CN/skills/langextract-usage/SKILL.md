---
name: langextract-usage
description: 怎样用 LangExtract 从文本中抽取结构化信息。编写调用 lx.extract() 的代码、搭建抽取流程、编写示例，或排查抽取结果与原文对不上的问题时使用。
---

<!-- 译自上游 google/langextract（Apache-2.0，见 UPSTREAM-LICENSE），正文已改为中文。代码、参数和英文示例数据保持原样。 -->

# LangExtract 用法

LangExtract 用大模型从非结构化文本中抽取结构化信息。主入口是 `lx.extract()`。每次抽取至少需要一个示例和输入文本。`prompt_description` 可选，但建议提供。

## 安装

```bash
pip install langextract

# For OpenAI model support:
pip install langextract[openai]
```

## API 密钥

```bash
# Gemini (checks GEMINI_API_KEY then LANGEXTRACT_API_KEY)
export GEMINI_API_KEY="your_key"

# OpenAI (checks OPENAI_API_KEY then LANGEXTRACT_API_KEY)
export OPENAI_API_KEY="your_key"

# Ollama: no API key needed, just a running Ollama server
```

自动路由和环境变量默认值是按 GPT 类模型 ID（`gpt-4*`、`gpt-5*`）设计的。使用兼容 OpenAI 的端点或非 GPT 的模型 ID 时，明确传入 `ModelConfig`，见 `references/providers.md`。

## 基本抽取

```python
import langextract as lx

examples = [
    lx.data.ExampleData(
        text="Patient takes lisinopril 10mg daily for hypertension.",
        extractions=[
            lx.data.Extraction(
                extraction_class="medication",
                extraction_text="lisinopril",
                attributes={"dose": "10mg", "frequency": "daily"},
            ),
            lx.data.Extraction(
                extraction_class="condition",
                extraction_text="hypertension",
                attributes={"status": "active"},
            ),
        ],
    )
]

result = lx.extract(
    text_or_documents="Patient is prescribed metformin 500mg twice daily.",
    prompt_description="Extract medications and conditions with attributes.",
    examples=examples,
    model_id="gemini-2.5-flash",
)

for e in result.extractions:
    print(e.extraction_class, e.extraction_text)
    print(f"  char_interval: {e.char_interval}")
    print(f"  attributes: {e.attributes}")
```

可运行的版本见 `examples/basic_extraction.py`；用 `extraction_class` + `attributes` 表示实体之间关系的做法见 `examples/relationship_extraction.py`。

## 写好示例

示例决定模型的行为。遵守这些规则：

1. `extraction_text` 必须逐字来自示例文本，不能改写
2. 按在文本中出现的顺序列出抽取项
3. 每个 `extraction_class` 在各示例间保持一致
4. 属性要和运行时想抽取的一致

示例中的 `extraction_text` 与示例的 `text` 不能很好对齐时（对齐失败，或只是模糊/部分匹配而不是精确匹配），LangExtract 会给出提示词对齐警告。校验器不检查上面第 2–4 条，它们用来引导模型输出，不是被检查的约束。

开发时想让对齐问题尽早失败，可以把这些参数直接传给 `lx.extract()`（两者默认都比较宽松）：

```python
from langextract.prompt_validation import PromptValidationLevel

result = lx.extract(
    ...,
    prompt_validation_level=PromptValidationLevel.ERROR,  # default: WARNING
    prompt_validation_strict=True,                          # default: False
)
```

各级别的含义和严格模式的行为见 `references/prompt-validation.md`。

## 主要参数

```python
result = lx.extract(
    text_or_documents=text,          # str, URL, or list of Documents
    prompt_description=prompt,        # what to extract (optional)
    examples=examples,                # few-shot examples (required)
    model_id="gemini-2.5-flash",     # model to use
    extraction_passes=1,              # >1 for higher recall (costs more)
    max_char_buffer=1000,             # chunk size
    batch_length=10,                  # chunks per batch
    max_workers=10,                   # parallel workers (provider-dependent)
    context_window_chars=None,        # cross-chunk context for coreference
)
```

- `text_or_documents` 可以是 URL 字符串（默认 fetch_urls=True）。
- 要充分并行，保持 `batch_length >= max_workers`。`max_workers` 能否并行取决于服务：有的会并行处理成批的提示词，有的（例如当前的 Ollama）按顺序处理。
- `context_window_chars` 把上一块的部分字符作为当前块的上下文，有助于跨块的指代和实体连续。
- 多份文档时，传入 `lx.data.Document` 列表，见 `examples/multiple_documents.py`。

## 使用结果

```python
# Filter to grounded extractions only (have source positions)
grounded = [e for e in result.extractions if e.char_interval]

# Access source position
for e in grounded:
    start = e.char_interval.start_pos
    end = e.char_interval.end_pos
    matched_text = result.text[start:end]

# Save to JSONL
lx.io.save_annotated_documents(
    [result], output_name="results.jsonl", output_dir="."
)

# Visualize from JSONL (shows first document)
html = lx.visualize("results.jsonl")
with open("visualization.html", "w") as f:
    if hasattr(html, "data"):
        f.write(html.data)  # Jupyter/Colab
    else:
        f.write(html)

# Or visualize an AnnotatedDocument directly
html = lx.visualize(result)
```

## 选择模型服务

默认是 Gemini。其他服务见 `references/providers.md`，内容包括：

- OpenAI（JSON 模式；围栏行为自动配置）
- Ollama（本地模型，`model_url`）
- 用 `ModelConfig` 传入高级的 provider_kwargs（自定义 `base_url` 等）
- 通过 `router.register()` 自定义服务插件

## 常见问题

**抽取项的 `char_interval=None`**：在原文中找不到这条抽取。常见原因有输出被改写、对齐失败或实体是编造的。用 `[e for e in result.extractions if e.char_interval]` 过滤。调整对齐见 `references/resolver-params.md`。

**提示词对齐警告**：示例中的 `extraction_text` 与示例文本不是逐字一致。修正示例，或按 `references/prompt-validation.md` 在开发时尽早失败。

**长文档很慢**：`extraction_passes > 1` 会成倍增加处理时间。从 1 开始，召回不够时再增加。

**选择模型**：多数任务推荐 `gemini-2.5-flash`；复杂推理用 `gemini-2.5-pro`。

## 延伸阅读

- `references/providers.md`：OpenAI、Ollama、ModelConfig、自定义插件
- `references/resolver-params.md`：调整模糊对齐
- `references/prompt-validation.md`：尽早发现示例问题
- `examples/`：以上各场景的可运行脚本
