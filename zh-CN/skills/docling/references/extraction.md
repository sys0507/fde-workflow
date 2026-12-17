<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# 结构化抽取（DocumentExtractor）

测试版功能。转换（`DocumentConverter`）把文档变成完整的 `DoclingDocument`。**抽取**（`DocumentExtractor`）做的是另一件事：按模板从文档中取出**指定的、有类型的字段**，例如扫描发票上的发票号和总额，或一组合同字段。用户要的是*值*而不是整份文档时使用。

需要 `extract-core` 可选依赖（见 [slim-packaging.md](slim-packaging.md)）：

```bash
pip install "docling-slim[extract-core,format-pdf,models-vlm-inline]"
# (included in the full `docling` package)
```

## 入口

```python
from docling.document_extractor import DocumentExtractor
from docling.datamodel.base_models import InputFormat

extractor = DocumentExtractor(allowed_formats=[InputFormat.PDF, InputFormat.IMAGE])
```

`extract(source, template, ...)` 返回一个 `ExtractionResult`；`extract_all(sources, template, ...)` 返回它们的迭代器。`source` 是路径、URL 或 `DocumentStream`。

## 模板：四种说明要取什么的方式

`template` 参数接受字符串、字典、Pydantic 模型**类**或 Pydantic 模型**实例**（`Union[str, dict, BaseModel, Type[BaseModel]]`）。

```python
# 1. JSON-ish string
result = extractor.extract(source="invoice.pdf",
                           template='{"bill_no": "string", "total": "float"}')

# 2. dict template
result = extractor.extract(source="invoice.pdf",
                           template={"bill_no": "string", "total": "float"})

# 3. Pydantic model class (recommended — typed, self-documenting)
from pydantic import BaseModel

class Invoice(BaseModel):
    bill_no: str
    total: float

result = extractor.extract(source="invoice.pdf", template=Invoice)

# 4. Pydantic instance (fields double as examples / defaults)
result = extractor.extract(source="invoice.pdf",
                           template=Invoice(bill_no="INV-0001", total=0.0))
```

长期使用的结构优先用 **Pydantic 模型类**：它能说明意图，并在输出时做校验。

## 读取结果

`ExtractionResult` 有 `status`（一个 `ConversionStatus`）、`errors` 和 `pages`（每页一个 `ExtractedPageData`）。每页带有 `extracted_data`（取出字段的字典）、`raw_text` 和该页的 `errors`。

```python
from docling.datamodel.base_models import ConversionStatus

result = extractor.extract(source="invoice.pdf", template=Invoice)

if result.status in (ConversionStatus.SUCCESS, ConversionStatus.PARTIAL_SUCCESS):
    for page in result.pages:
        print(page.page_no, page.extracted_data)   # e.g. {"bill_no": "...", "total": 42.0}
else:
    print("extraction failed:", result.errors)
```

## 多份文档

```python
for result in extractor.extract_all(
    source=["a.pdf", "b.pdf", "https://example.com/c.pdf"],
    template=Invoice,
    raises_on_error=False,     # keep going past individual failures
):
    print(result.input.file.name, result.status)
```

转换一侧同样的状态/错误处理方式见 [python-sdk.md](python-sdk.md)；要在远程服务上跑抽取类任务，见 [service-client.md](service-client.md)。
