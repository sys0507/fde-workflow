<!-- 译自上游 google/langextract（Apache-2.0，见 ../UPSTREAM-LICENSE），正文已改为中文。 -->

# 模型服务参考

LangExtract 内置三种模型服务（Gemini、OpenAI、Ollama），并通过插件机制支持自定义服务。

## Gemini（默认，推荐）

```python
result = lx.extract(
    text_or_documents=text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemini-2.5-flash",  # or "gemini-2.5-pro" for complex reasoning
)
```

环境变量：`GEMINI_API_KEY`（没有时用 `LANGEXTRACT_API_KEY`）。

## OpenAI

```python
result = lx.extract(
    text_or_documents=text,
    examples=examples,
    prompt_description=prompt,
    model_id="gpt-4o",
)
```

环境变量：`OPENAI_API_KEY`（没有时用 `LANGEXTRACT_API_KEY`）。

OpenAI 服务默认使用 JSON Schema 约束。对不支持 JSON Schema 的模型（例如 `gpt-3.5-turbo`），设置 `use_schema_constraints=False` 使用 JSON 模式（`response_format={"type":"json_object"}`）。不要设置 `fence_output`，`extract()` 和工厂/服务层会根据服务的 schema 自动决定围栏行为。`max_workers > 1` 时，OpenAI 服务用 `ThreadPoolExecutor` 并行处理成批的提示词。

**自动路由范围：** 内置的 OpenAI 服务匹配 GPT-3.5、GPT-4、GPT-5 和 o 系列模型 ID（`^gpt-3\.5`、`^gpt-4`、`^gpt4\.`、`^gpt-5`、`^gpt5\.`、`^o[1-9]`）。GPT 和 o 系列都使用上面的环境变量密钥。能路由不代表模型支持每个请求选项：o 系列模型目前需要省略 `max_output_tokens`，因为本服务会把它映射成不受支持的 `max_tokens` 参数。

使用**兼容 OpenAI 的端点**（LiteLLM、本地服务、自定义 base URL）或上述系列之外的模型 ID 时，用 `ModelConfig` 明确指定服务和参数：

```python
from langextract.factory import ModelConfig

result = lx.extract(
    text_or_documents=text,
    examples=examples,
    prompt_description=prompt,
    config=ModelConfig(
        model_id="my-openai-compatible-model",
        provider="openai",
        provider_kwargs={"api_key": "sk-...", "base_url": "https://..."},
    ),
)
```

## Ollama（本地）

不需要 API 密钥，但要有正在运行的 Ollama 服务。

```python
result = lx.extract(
    text_or_documents=text,
    examples=examples,
    prompt_description=prompt,
    model_id="gemma2:2b",
    model_url="http://localhost:11434",
)
```

Ollama 服务为 JSON 模式提供 `FormatModeSchema`。不要设置 `fence_output` 和 `use_schema_constraints`，`extract()` 和工厂/服务层会根据服务的 schema 自动配置。Ollama 按顺序处理成批的提示词，`max_workers > 1` 不会让它并行。

## ModelConfig（高级）

传入某个服务专用的参数（自定义 base_url、明确的 api_key 等）：

```python
from langextract.factory import ModelConfig

result = lx.extract(
    text_or_documents=text,
    examples=examples,
    config=ModelConfig(
        model_id="gpt-4o",
        provider_kwargs={"api_key": "your_key", "base_url": "https://..."},
    ),
)
```

ModelConfig 的字段：`model_id`、`provider`（多个服务匹配同一 model_id 模式时用来区分）、`provider_kwargs`。

## 自定义服务插件

继承 `BaseLanguageModel`，并为该服务要处理的 model_id 注册一个正则模式：

```python
from langextract.core.base_model import BaseLanguageModel
from langextract.providers import router

@router.register(r"^my-model")
class MyProvider(BaseLanguageModel):
    ...
```

外部包在 `pyproject.toml` 中声明入口点，LangExtract 会在创建模型时发现该服务：

```toml
[project.entry-points."langextract.providers"]
my-model = "my_package.provider:MyProvider"
```

插件是**延迟加载**的：`load_plugins_once()` 在第一次通过工厂创建模型时运行，而不是在导入包时。加载之后，模式匹配所请求 `model_id` 的已注册服务会被自动选中。

`langextract.inference` 和 `langextract.providers.registry` 仍作为向后兼容的别名存在，但新代码应如上所示从 `langextract.core.base_model` 和 `langextract.providers.router` 导入。完整可运行的示例在上游仓库的 `examples/custom_provider_plugin/`。
