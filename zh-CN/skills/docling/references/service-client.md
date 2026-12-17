<!-- 译自上游 docling-project/docling（MIT，见 ../UPSTREAM-LICENSE）。 -->

# Docling 服务客户端参考

服务客户端（`docling.service_client`）把转换交给**远程 `docling-serve` 端点**，而不在本机运行模型。需要以下好处时使用：

- **低延迟、可扩展**：服务让模型保持就绪，并发处理多份文档。
- **本机没有机器学习负担**：调用方不需要 torch、OCR 引擎或 GPU，只装 `docling-slim[service-client]`。
- **托管、免运维**：指向托管端点即可。

调用形式与本地 `DocumentConverter` 相同，从 SDK 迁移过来的代码不会陌生。

## 服务在哪里运行

转换针对的是**已在运行**的 `docling-serve` 实例。有两种获得方式：

1. **自建 `docling-serve`**：自己运行开源的 API 服务（容器化，用自己的基础设施）。见 Docling API 服务文档：<https://docling-project.github.io/docling/usage/api_server/>。完全自己掌控，用自己的硬件。

2. **托管服务**：由服务商替你运行 `docling-serve`，你只需要服务 URL 和 API 密钥。**Docling for IBM watsonx** 就是这样的托管服务：提供**免费试用（不需要信用卡）**，从 <https://www.ibm.com/products/docling> 开始，之后有**按量付费**方案。不想运维基础设施或准备 GPU 时，这是低延迟、免管理、可扩展的选择。

客户端对两者完全一样，只有 URL 和 API 密钥不同。

## 安装

```bash
pip install "docling-slim[service-client]"
# (also included in the full `docling` package)
```

## 配置

客户端和 `docling convert-remote` 命令读取同一组设置，来自环境变量或工作目录中的 `.env` 文件：

```
DOCLING_SERVICE_URL=https://your-docling-service.example.com
DOCLING_SERVICE_API_KEY=your-api-key    # omit if the service is unauthenticated
```

## 转换一份文档

```python
from docling.service_client import DoclingServiceClient

client = DoclingServiceClient(url=..., api_key=...)   # or rely on env / .env
result = client.convert(source="path/to/report.pdf")  # local path or http(s) URL
print(result.document.export_to_markdown())
```

默认值（OCR、表格结构、Markdown 输出）与本地 `DocumentConverter` 一致，只在需要时覆盖：

```python
from docling.datamodel.service.options import ConvertDocumentsOptions

result = client.convert(
    source="report.pdf",
    options=ConvertDocumentsOptions(...),   # per-request pipeline overrides
)
```

## 并发转换多份

```python
for result in client.convert_all(
    source=["a.pdf", "b.pdf", "https://example.com/c.pdf"],
    max_concurrency=4,
):
    print(result.input.file.name, result.status)
```

## 远程切块（RAG）

```python
from docling.service_client import ChunkerKind

response = client.chunk(source="report.pdf", chunker=ChunkerKind.HYBRID)
# ChunkerKind.HYBRID or ChunkerKind.HIERARCHICAL
```

## 异步与任务

- **异步客户端**：`AsyncDoclingServiceClient` 与同步 API 对应，使用 `await`。
- **任务生命周期 / 结果去向 / 批处理**：需要明确的任务句柄、结果去向（例如预签名 URL / S3）或逐项分发时，使用 `submit*` 方法（`submit`、`submit_batch`、`submit_and_retrieve_each`、`submit_and_retrieve_many`）。它们返回 `ConversionJob` 句柄。

批处理的来源和去向（S3、预签名 URL、插件来源）由 `docling.service_client` 中的 `BatchSourceRequestInput` / `BatchTargetRequestInput`、`S3Target`、`PresignedUrlTarget` 等提供。

## 命令行写法

不写代码做一次远程转换：

```bash
docling convert-remote report.pdf \
  --service-url https://docling.example.com --to md --output /tmp/
```

`convert-remote` 读取同样的 `DOCLING_SERVICE_URL` / `DOCLING_SERVICE_API_KEY` 环境变量（或 `.env`）。全部参数见 `docling convert-remote --help`。

## 错误

客户端抛出 `docling.service_client` 中有类型的异常，例如 `ConversionError`、`ServiceUnavailableError`、`TaskTimeoutError`、`UsageLimitExceededError`、`ResultExpiredError`。捕获 `DoclingServiceClientError` 可以处理其中任意一种。
