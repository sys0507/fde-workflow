<!-- 译自上游 google/langextract（Apache-2.0，见 ../UPSTREAM-LICENSE），正文已改为中文。 -->

# resolver_params 参考

`resolver_params` 是传给 `lx.extract()` 的字典，用来微调怎样解析模型输出并与原文对齐。不同版本的键可能变化，不确定时查看当前 `extract()` 的 docstring。

## 完整示例

```python
result = lx.extract(
    text_or_documents=text,
    examples=examples,
    prompt_description=prompt,
    model_id="gemini-2.5-flash",
    resolver_params={
        "suppress_parse_errors": True,
        "extraction_index_suffix": "_index",
        "enable_fuzzy_alignment": True,
        "fuzzy_alignment_threshold": 0.75,
        "fuzzy_alignment_algorithm": "lcs",
        "fuzzy_alignment_min_density": 1 / 3,
        "accept_match_lesser": True,
    },
)
```

## 各键说明

- **`suppress_parse_errors`**（在 `extract()` 中默认为 True）：某一块出现解析或 schema 错误时，记录警告并对该块返回 `[]`，而不是抛出异常。相当于丢弃该块，不会从有问题的响应中恢复部分输出。
- **`extraction_index_suffix`**：用来保留抽取顺序的属性名后缀（例如 `"_index"` 会查找 `medication_index` 这样的属性，并按其值排序）。
- **`enable_fuzzy_alignment`**（默认 True）：精确子串匹配失败时尝试模糊对齐。
- **`fuzzy_alignment_threshold`**（默认 0.75）：抽取项的 token 至少要有多大比例在原文片段中匹配。
- **`fuzzy_alignment_algorithm`**（默认 `"lcs"`）：模糊对齐的算法。`"lcs"` 使用最长公共子序列动态规划（O(n*m²)）；`"legacy"` 使用较早的基于 difflib 的方法，已弃用。
- **`fuzzy_alignment_min_density`**（默认 1/3）：匹配的 token 与片段长度的最小比例。用来过滤在很长的原文片段中只有几个 token 对上的稀疏匹配。
- **`accept_match_lesser`**：接受 `MATCH_LESSER` 对齐，即部分精确匹配：模型的 `extraction_text` 比原文中精确匹配的片段更长（例如模型在两端多返回了几个 token）。这与模糊对齐不同，匹配到的部分仍是精确子串。用于截断或多出 token 的情况，不能代替降低 `fuzzy_alignment_threshold`。

## 什么时候调整

- **`char_interval=None` 的抽取太多**：降低 `fuzzy_alignment_threshold`（例如 0.6）。只有模型返回的 extraction_text 包含精确的原文子串再加多余 token 时，才开启 `accept_match_lesser`。
- **模糊对齐匹配到错误片段**：提高 `fuzzy_alignment_min_density`（例如 0.5），要求匹配更密集。
- **长文档上对性能敏感的流程**：保持 `"lcs"`，并考虑减小 `max_char_buffer`，而不是完全关闭模糊对齐。
