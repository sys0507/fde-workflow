<!-- 译自上游 google/langextract（Apache-2.0，见 ../UPSTREAM-LICENSE），正文已改为中文。 -->

# 提示词校验参考

提示词校验在开始昂贵的抽取之前，尽早发现示例问题（不是逐字文本、对齐不符）。

## 级别

```python
from langextract.prompt_validation import PromptValidationLevel

result = lx.extract(
    text_or_documents=text,
    examples=examples,
    prompt_description=prompt,
    model_id="gemini-2.5-flash",
    prompt_validation_level=PromptValidationLevel.ERROR,
    prompt_validation_strict=True,
)
```

- **`OFF`**：完全跳过校验。
- **`WARNING`**（默认）：记录问题，继续运行。
- **`ERROR`**：校验失败时抛出异常。

## 严格模式

`prompt_validation_strict=True` 时，非精确匹配（模糊对齐、`accept_match_lesser`）在 `ERROR` 模式下也会失败。不开严格模式时，只有完全无法对齐的抽取项才会失败。

## 与 resolver_params 的关系

提示词校验使用 `resolver_params` 中同样的对齐设置。如果调整过 `fuzzy_alignment_threshold` 或 `fuzzy_alignment_algorithm`，校验判断示例是否对齐时也采用这些值。

## 什么时候用哪个级别

- **开发**：`ERROR` + `strict=True`，迫使你写出干净、逐字的示例。
- **预发布/CI**：`ERROR`（非严格）能发现真正有问题的示例，又不会因轻微的模糊匹配而失败。
- **生产**：`WARNING` 或 `OFF`。已经离线校验过，不希望因示例偏差在运行时失败。

## 常见修正

- **"Extraction text not found in example text"**（示例文本中找不到抽取文本）：`extraction_text` 没有逐字出现在示例的 `text` 中。复制粘贴准确的子串，不要改写。
- **"Extraction text aligned fuzzily"**（抽取文本只是模糊对齐，仅严格模式）：同样的问题，但只差空白/标点。把示例改成完全一致。
