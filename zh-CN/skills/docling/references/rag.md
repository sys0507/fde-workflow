<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# 把 Docling 用于 RAG（框架集成）

做检索增强生成时，通常需要两件事：转换文档，再切成可检索、保留元数据（标题、页码）的片段。可以直接用 SDK 的 `HybridChunker`（见 [python-sdk.md](python-sdk.md#为-rag-切块)），但多数框架已有**现成的加载器**，把转换和切块包在一起，不用自己写胶水代码。

## 框架加载器

| 框架 | 包 | 组件 |
|---|---|---|
| LangChain | `langchain-docling` | `DoclingLoader` |
| LlamaIndex | `llama-index-readers-docling`（加 `llama-index-node-parser-docling`） | `DoclingReader` + Docling 节点解析器 |
| Haystack | `docling-haystack` | Docling 转换组件 |

### LangChain

```bash
pip install langchain-docling
```

```python
from langchain_docling import DoclingLoader
from langchain_docling.loader import ExportType

loader = DoclingLoader(
    file_path=["report.pdf", "https://example.com/paper.pdf"],
    export_type=ExportType.DOC_CHUNKS,   # chunked; or ExportType.MARKDOWN
)
docs = loader.load()                     # list[langchain_core.documents.Document]
# each chunk keeps metadata: source, headings, page numbers
```

### LlamaIndex

```bash
pip install llama-index-readers-docling llama-index-node-parser-docling
```

```python
from llama_index.readers.docling import DoclingReader
from llama_index.node_parser.docling import DoclingNodeParser

reader = DoclingReader()
nodes = DoclingNodeParser().get_nodes_from_documents(
    reader.load_data(file_path="report.pdf")
)
```

### Haystack

```bash
pip install docling-haystack
```

在 Haystack 索引管线中使用 Docling 转换组件；它输出切好块的文档，可直接交给写入器/嵌入器。

## 什么时候不用加载器

如果已经用 `DocumentConverter` 转换（为了控制管线），只需要切块时，自己调用 `HybridChunker` 即可：它给出每个片段的标题和来源页，并允许选择与嵌入模型匹配的分词器。见 [python-sdk.md](python-sdk.md#为-rag-切块)。

远程/大规模转换并送入 RAG 索引时，服务客户端的 `chunk()` 直接返回可检索的片段，不需要任何本地模型，见 [service-client.md](service-client.md)。

> 第三方加载器的包名和 API 可能变化；当前的导入路径以各框架的 Docling 集成文档为准。
