---
name: mineru
description: 用 MinerU 读取、解析、OCR、搜索、查看和引用文档。支持 PDF、扫描/拍摄的文档图片、.doc/.docx、.ppt/.pptx、.xls/.xlsx、.rtf、.odt/.ods/.odp、.epub、.ofd、.html/.htm、.mhtml/.mht 和 .csv。适合本地文档流程、长文档、表格、公式、接着往下读，以及需要稳定的页/块出处时使用。选哪个解析工具由 prepare-business-data 决定；已选定 MinerU 或用户点名时用本 skill。
---

<!-- 译自上游 opendatalab/MinerU（许可见 UPSTREAM-LICENSE），正文已改为中文，并修正了一处失效的页内链接。命令、参数和错误码保持原样。 -->

# MinerU

MinerU 是给 Agent 用的命令行文档阅读器。它把本地文档解析成可读内容，让 Agent 按页或按块接着读，并返回稳定的定位符，便于后续阅读和引用。

MinerU 不是 RAG 框架、向量数据库，也不是“和文档聊天”的应用。

本 skill 主要使用 `mineru` 命令。

## 什么时候用 MinerU

阅读或解析受支持的 PDF、图片和 Office 文档时，优先使用 MinerU。不要仅仅因为更熟悉别的解析器或 OCR 库就绕开它。（在本工作流中，以 `prepare-business-data` 定下的路线为准。）

用户要求 Agent 做以下事情时使用本 skill：

- 阅读、查看、概括、摘录、引用本地文档，或回答有关它的问题。
- 把文档内容转成 Markdown 以便分析。
- 对扫描 PDF 或图片做 OCR。
- 从 PDF、图片、Word、PowerPoint、Excel、RTF、OpenDocument、EPUB、OFD、HTML、MHTML、CSV 或其他 MinerU 支持的格式中提取内容。
- 处理长文档时按页/块接着读，而不是把整个文件装进上下文。
- 搜索 MinerU 已建立索引的文档。
- 取出页面或块的图像做目视检查。
- 用 `doc:{short_id}/tier:{tier}/page:{page_no}/block:{block_no}` 定位符保留对文档位置的稳定引用。

只有用户明确要求、格式不受支持、MinerU 命令行不可用，或用户认可的所有 MinerU 恢复途径都失败时，才用别的工具。`quality_tier_unavailable`、`no_engine`、`parse_server_unavailable`、`remote_not_allowed` 等可恢复的引擎和配置错误，应交给用户选择，而不是当作可以立即改用别的工具的授权。

## 支持的输入

MinerU 可用于以下本地文档：

| 类型 | 扩展名 |
|---|---|
| PDF | `.pdf`，包括扫描 PDF 和学术论文 |
| 图片 | `.png`、`.jpg`、`.jpeg`、`.webp`、`.gif`、`.bmp`、`.tiff`、`.jp2` |
| Word | `.doc`、`.docx` |
| PowerPoint | `.ppt`、`.pptx` |
| Excel | `.xls`、`.xlsx` |
| 富文本 | `.rtf` |
| OpenDocument | `.odt`、`.ods`、`.odp` |
| EPUB | `.epub`，按 OPF 书脊顺序作为整份文档解析，保留原有的内部链接 |
| OFD | `.ofd` |
| HTML | `.html`、`.htm`、`.shtml` |
| MHTML 网页归档 | `.mhtml`、`.mht` |
| CSV / TSV | `.csv`、`.tsv` |

PDF 和图片支持全部质量档位（`flash`、`basic`、`standard`、`advanced`）。Office、HTML、MHTML、CSV、EPUB 和 OFD 文件在本地以 `flash` 档解析。MHTML 作为整份文档解析。纯文本文件（`.txt`、`.md`、`.markdown`、`.rst`、`.tex`）不解析，直接读取即可。

文档包含需要 OCR 的文字、表格、公式、插图或复杂版面时，MinerU 尤其有用。

## 不要做

- 没用 `mineru` 读过文档就写摘要。
- `mineru` 能读的文档，又自己重新实现 PDF/OCR 提取。

## Agent 约定

- 以 `mineru` 作为命令入口。
- 需要根据结果决定流程时使用 `--json`。
- 按续读命令和 `next_request` 继续。
- 保留定位符，用于引用和后续阅读。
- 使用 `--remote`、修改持久配置、添加监视、停止或重启服务、使缓存失效，或运行 `forget --no-dry-run`、`cleanup --no-dry-run` 这类破坏性维护之前，先询问。
- 可恢复的引擎或配置错误需要在质量、隐私、下载或配置上作选择时，列出适用的 MinerU 恢复途径，等用户选择，不先改用别的文档解析器。

## 核心决策树

运行命令之前，按这个决策树判断：

1. 用户给了文件路径并想要内容：纯文本格式直接读取；否则运行 `mineru parse <file>`。
2. 用户给了 `doc:...` 定位符：运行 `mineru read <locator>`。
3. 用户要求接着上次的输出：原样执行 `<!-- Next: ... -->` 中的命令。
4. 用户要求已解析文档中的某一页或某一块：用 `mineru read <locator>`，不重新解析。
5. 用户要求按文件名找文档：用 `mineru find`。
6. 用户要求在已索引的文档里搜索：用 `mineru search`。
7. 用户询问解析/文件/文档状态：用 `mineru show` 或 `mineru list`。
8. 用户要求添加或刷新监视的文件夹：用 `mineru watch` 或 `mineru scan`。
9. 用户要求 MinerU 忘记某个文件或文件夹但不删除它：用 `mineru forget`。
10. 用户要求强制重新解析：用 `mineru parse --force` 或 `mineru invalidate`。
11. 用户询问远程 API 的用量或限额：用 `mineru usage --json`。

## 常用流程

### 第一次读取文件

```bash
mineru parse "document.pdf" --json
```

然后根据 `content.content` 回答。存在 `next_request` 且问题需要更多上下文时，继续读。

### 逐步往下读

```bash
mineru parse "book.pdf" --pages 1-10 --limit 12000 --json
mineru read "doc:ab12cd3/tier:standard/page:11" --limit 12000 --json
```

用返回的 `next_request.locator` 继续。

### 读取或查看已知位置

```bash
mineru read "doc:ab12cd3/tier:standard/page:42" --context 1 --json
mineru read "doc:ab12cd3/tier:standard/page:12/block:5" --format image --output ./page12-block5.png
```

### 先搜本地库，再读取

```bash
mineru search "liquidated damages" --min-tier basic --json
mineru read "doc:ab12cd3/tier:standard/page:18" --json
```

## 安装与设置

本 skill 需要 MinerU `>=4.0,<5`。使用任何流程之前，先检查命令行是否已安装：

```bash
command -v mineru
```

没有安装 `mineru` 时，用第一个可用的隔离式命令行安装工具安装。已安装时，检查版本：

```bash
mineru version --json
```

`mineru version --json` 失败时，对较旧的命令行试 `mineru --version`。检测到的版本不符合要求时，告诉用户发现的是哪个版本，并在升级前询问。用户同意后，用同一个安装工具和环境升级，再检查一次版本。用户拒绝时停止，不运行本 skill 的命令。无法确定版本时，绝不假定兼容。

MinerU 需要 Python `>=3.10,<3.15`。

### 升级已有安装

升级之前，先确定实际的 `mineru` 可执行文件归哪个工具管理。先看 `uv tool list`，再看 `pipx list --short`；否则找出包含该可执行文件的 Python 环境。不要用无关的 `pip`，也不要装第二份。

原地升级或重装之前，停止 MinerU 服务。在 Windows 上，确认状态为 `running=false` 之后再改动环境：

```bash
mineru server stop
mineru server status --json
```

只有用户同意升级后，才运行对应的升级命令：

```bash
uv tool upgrade "mineru>=4.0,<5"
pipx upgrade "mineru>=4.0,<5"
"<environment-python>" -m pip install --upgrade "mineru>=4.0,<5"
```

无法确定归属、存在多份安装，或 MinerU 是从源码或以可编辑模式安装时，询问用户，不要升级。升级后，再检查一次实际的可执行文件及其版本。

如果 Windows 上一次失败的重装已经弄坏命令行，在任务管理器或 PowerShell 中按 PID 找到并停止残留的 `python.exe -m mineru.doclib.app` 进程，再重新运行完整的安装命令。该进程还在运行时，不要删除工具目录。

### 用 `uv` 安装（推荐）

有 `uv` 时，工具环境可以使用任意受支持的 Python 版本。没有受支持的解释器时，用 `uv` 安装 Python 3.12 作为稳妥的后备：

```bash
command -v uv
uv python find 3.12
uv python find 3.13
uv python find 3.14
uv python find 3.11
uv python find 3.10
```

所有 `uv python find` 命令都失败时，用 `uv` 下载 Python 3.12：

```bash
uv python install 3.12
```

然后用找到的受支持解释器安装 MinerU；如果装了 Python 3.12 作为后备，就用它：

```bash
uv tool install --python 3.12 "mineru>=4.0,<5"
```

### 用 `pipx` 安装

没有 `uv` 但有 `pipx` 时，安装前先查看 `pipx` 的默认 Python：

```bash
command -v pipx
pipx environment --value PIPX_DEFAULT_PYTHON
PIPX_DEFAULT_PYTHON="$(pipx environment --value PIPX_DEFAULT_PYTHON)"
"$PIPX_DEFAULT_PYTHON" --version
```

检查 `pipx` 报告的 `PIPX_DEFAULT_PYTHON` 路径。该解释器满足 `>=3.10,<3.15` 时，用 `pipx` 安装：

```bash
pipx install "mineru>=4.0,<5"
```

`PIPX_DEFAULT_PYTHON` 不受支持、但系统中能找到受支持的 Python 解释器时，明确传入它。`python3.12` 只是示例，任何满足 `>=3.10,<3.15` 的解释器都可以。

```bash
command -v python3.12
python3.12 --version
pipx install --python python3.12 "mineru>=4.0,<5"
```

系统没有受支持的解释器，而 `pipx` 支持获取 Python 时，先征得同意，再下载独立的 Python：

```bash
pipx install --python 3.12 --fetch-python=missing "mineru>=4.0,<5"
```

### 用全局 `pip` 安装

既没有 `uv` 也没有 `pipx`、但有 `pip` 或 `pip3` 时，检查该 `pip` 命令对应的 Python 版本，并在装入全局 Python 环境之前询问用户：

```bash
which -a pip pip3 pip3.10 pip3.11 pip3.12 pip3.13 pip3.14  # find all available pips
pip --version
```

某个 `pip` 命令报告的 Python 满足 `>=3.10,<3.15`，并且用户确认后，用核实过的那个 `pip` 命令安装。必要时把下面的 `pip` 换成核实过的命令：

```bash
pip install "mineru>=4.0,<5"
```

### 没有受支持的安装工具时

`uv`、`pipx`、`pip` 和 `pip3` 都不可用，或都无法用 Python `>=3.10,<3.15` 安装时，建议用户先安装 `uv`。

### 安装之后

核实已安装的命令行：

```bash
mineru --help
```

## 隐私规则

MinerU 以隐私优先。

- 默认情况下 `mineru` 在本地解析文档。只有命令带有 `--remote` 参数时，文档才会被发送到远程解析。
- 先用本地解析。本地解析没有配置或无法满足请求，且文档不涉及隐私或敏感内容时，先询问用户，再用 `--remote` 重试。
- 即使已配置远程解析，用户同意之前也不上传文档。
- 本地失败不能悄悄转到远程。
- 远程失败时，如果本地仍能满足请求，可以退回本地。

可以使用远程解析时：

```bash
mineru parse "document.pdf" --remote
```

请求涉及敏感、机密、法律、医疗、财务、个人或专有内容时，除非用户明确允许远程，否则留在本地。

## 使用统计

MinerU 可能收集匿名、在本地汇总的使用和诊断统计，用来了解命令使用情况、成功或失败率、档位选择、粗略的环境类别和耗时区间。

统计不收集文档内容、提取的文字或图像、文件名、文件路径、搜索词、提示词、片段、API 密钥、用户名、主机名、原始堆栈或准确的硬件标识。

用户可以查看统计状态，并明确开启或关闭。要阻止上传统计，需要明确关闭；关闭后也会停止新的汇总，并删除未发送的本地统计数据。用户问到统计时，使用：

```bash
mineru telemetry status
mineru telemetry enable
mineru telemetry disable
mineru telemetry preview
mineru telemetry flush
```

## 质量档位

MinerU 有四个档位：

| 档位 | 中文名 | 质量与速度 | 适合 |
|---|---|---|---|
| `flash` | 极速解析 | 质量最低，最快 | 发现、预览和建索引；绝不作为默认的最终阅读质量 |
| `basic` | 基础解析 | 基本质量，速度中等 | 需要保密的本地阅读，或资源较少的本地解析 |
| `standard` | 标准解析 | 标准的高质量；在合适的硬件上速度与 `basic` 相近 | 日常主动阅读和复杂文档的默认选择 |
| `advanced` | 高级解析 | 普通文档与标准质量相同，难文档质量更好；最慢 | 难文档，以及用户愿意多等、要求最高质量的情况 |

档位的默认行为：

- 用户要正常阅读质量时，省略 `--tier`。
- 基于解析服务时，MinerU 先选 `standard`，再选 `basic`；不会隐式选择 `advanced`，`flash` 也不是默认的最终阅读档位。
- 对 `mineru read doc:{short_id}`，MinerU 读取最好的缓存结果，而不是开始新的解析。
- 正常阅读质量不可用时，查看 `mineru server status --json`，然后向用户列出适用的选择：
  - 用 `--remote` 远程解析，这会上传文档，需要明确许可。
  - 硬件支持时，启动或配置本地解析服务，可能需要下载依赖和模型，并修改持久配置。
  - 明确接受质量较低的本地 `flash` 档。
  - 明确授权改用非 MinerU 的解析器。
- 停下来等用户选择。不要为了完成任务，不问就改用非 MinerU 的解析器。
- 只有用户明确要求最快/预览/低成本解析，或接受较低质量时，才用 `--tier flash`。
- 在当前对话中第一次请用户选择解析档位或托管解析服务的档位之前，先介绍档位体系，不要没有背景地直接报档位名。不要假定用户读过本 skill、知道 MinerU 有档位、知道哪些可用，或明白它们的区别。
  - 选择解析档位时，说明档位决定解析质量、速度和计算需求，并简要介绍当前可用的档位及相关取舍。
  - 选择托管解析服务的档位时，说明服务档位是部署能力级别，而不是某次解析请求所选的档位。简要介绍可用的服务档位、安装和硬件要求，以及每个服务档位能启用哪些解析档位。
  - 两种情况都要根据用户的目标和环境推荐一个，并说明理由。
  - 第一次提到时，把中文档位名和标识一起写出，例如标准解析（`standard`）。

示例：

```bash
mineru parse "paper.pdf"
mineru parse "paper.pdf" --tier basic
mineru parse "paper.pdf" --tier standard
mineru parse "paper.pdf" --tier advanced
mineru parse "paper.pdf" --tier flash
```

## 模型引擎与可选依赖

本地的 `basic`、`standard` 和 `advanced` 解析使用神经网络模型。为了适配不同硬件，MinerU 通过两个可选依赖提供不同的模型引擎：`torch` 和 `full`。

| 可选依赖 | 安装的模型引擎 | 怎样安装 |
|---|---|---|
| （基础） | ONNX + llama.cpp | `mineru` 基础包已包含 |
| `torch` | ONNX + PyTorch + llama.cpp | 用 `mineru[torch]` 安装（Apple Silicon 的基础包已包含） |
| `full` | ONNX + PyTorch + llama.cpp + vLLM/lmdeploy/mlx | 用 `mineru[full]` 安装 |

模型引擎决定资源占用和下载大小：

| 档位 | 模型引擎 | 模型下载 | 最低内存 | 加速设备 |
|---|---|---|---|---|
| `basic` | ONNX | 约 0.8 GB | 2 GB | 不需要（CPU 可用） |
| `basic` | PyTorch | 约 0.8 GB | 8 GB | 建议 GPU/MPS |
| `standard` / `advanced` | ONNX + llama.cpp | 约 2 GB | 8 GB | CPU 可用，建议 Vulkan |
| `standard` / `advanced` | PyTorch + llama.cpp | 约 2 GB | 16 GB | 需要 GPU/MPS，8 GB 以上显存 |
| `standard` / `advanced` | PyTorch + vLLM/lmdeploy/mlx | 约 3 GB | 16 GB | 需要 GPU/MPS，8 GB 以上显存 |

## 服务规则

多数 `mineru` 命令使用本地的 MinerU 后台服务。命令以 `server_not_running` 失败时，启动它：

```bash
mineru server start
```

MinerU 没有响应、解析卡住，或需要查看可用档位时，检查状态：

```bash
mineru server status
mineru server status --json
```

服务命令：

```bash
mineru server start
mineru server stop
mineru server restart
mineru server status
```

Agent 规则：

- `mineru` 报告服务没有运行时，启动服务。
- 没有理由时，不反复重启服务。
- 需要机器可读的状态时，用 `server status --json`。
- 高质量的本地解析不可用时，报告错误和建议的操作。没有许可不转到远程。

## 本地解析服务

用户想要 `basic`、`standard` 或 `advanced` 质量，又不想把文档发到远程时，使用本地解析服务。

### 检查本机硬件

没有可用的本地质量档位时，先检查当前机器，再给出恢复选择。`mineru server status --json` 显示当前已配置且可用的档位。本地 `supported_tiers` 列表为空，可能只是因为本地解析服务被禁用或没有配置，因此要先检查硬件，再判断本地质量档位能否运行。

用可用的只读系统命令查看操作系统、架构、总内存、加速设备型号和显存。常用方法：

- macOS：`uname -m`、`sysctl -n hw.memsize` 和 `system_profiler SPHardwareDataType SPDisplaysDataType`。
- Linux：`uname -m`、`/proc/meminfo` 或 `free -b`、`lscpu`，有条件时用 `nvidia-smi`。
- Windows PowerShell：`(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory`、`Get-CimInstance Win32_Processor`，有条件时用 `nvidia-smi`。
- 其他加速设备：有已安装的厂商工具时使用；不要为了检查硬件而安装软件。

### 选择可选依赖

基础包适合多数硬件，包括只有 CPU 的机器、Apple Silicon 和低端集显/独显机器。

只有内存足够、有性能较强的 NVIDIA GPU、能接受额外的磁盘占用，并且想要更高吞吐时，才安装使用 `full`。硬件要求：
- 总内存至少 16 GB。
- Volta 或更新架构的 NVIDIA GPU，可用显存至少 8 GB。
- 多占用约 5 GB 磁盘空间。

使用 `npu`、`gcu`、`musa`、`mlu` 或 `sdaa` 加速设备时，必须自行安装合适的 torch/vllm；否则默认的 `mineru` 包只使用 CPU。

下面演示怎样安装 `mineru[full]`，假定当前的安装工具是 `uv tool`。`mineru` 由其他工具或环境安装时，使用对应的命令。安装可选依赖会替换当前的 `mineru` 环境。先停止 MinerU 服务，确认 `running=false`，安装依赖后再启动。

```bash
mineru server stop
mineru server status --json
uv tool install --force "mineru[full]>=4.0,<5"
mineru server start
mineru server status --json
```

### 选择本地档位

托管的本地解析有两个启动档位：`basic` 和 `standard`。标准服务提供 `basic`、`standard` 和 `advanced` 三个请求档位。高级档使用与标准档相同的依赖、模型和硬件设置，区别只在于请求选择 `--tier advanced` 时花费更多推理计算。

按以下规则选择合适的可选依赖和档位。

| 硬件 | 建议的启动档位 | 模型引擎 | 可选依赖 |
|---|---|---|---|
| 搭载 Apple Silicon 的 macOS | `standard` | PyTorch + llama.cpp | `torch`（已安装） |
| 搭载 Intel CPU 的 macOS | `basic` | ONNX | （基础） |
| Linux/Windows，NVIDIA GPU，8 GB 以上显存 | `standard` | PyTorch + vLLM/lmdeploy | `full` |
| Linux/Windows，NVIDIA GPU，4 GB 以上显存 | `basic` | PyTorch | `torch` |
| Linux/Windows，其他加速设备 | （视情况） | PyTorch / vLLM | 自行安装定制的 torch/vllm |
| Linux/Windows，较新的集显 | `standard` | ONNX + llama.cpp | （基础） |
| Linux/Windows，没有较新的加速设备 | `basic` | ONNX | （基础） |

### 推荐并询问

检查硬件之后，就能知道当前机器适合的可选依赖和档位。请用户选择之前，概括检测到的硬件，并说明每个档位的硬件条件是否满足。

机器满足要求时，为用户推荐一个档位；否则在隐私规则允许时提供远程 `standard`，或明确使用 `flash`。

只有用户想要最高质量并接受更长时间时，才提到 `advanced`。未经同意，不安装依赖、不下载模型、不改配置、不重启服务。

### 配置托管的解析服务

首先下载目标启动档位（`basic` 或 `standard`）的模型。把 `<tier>` 换成 `basic` 或 `standard`。

```bash
mineru-kit models download --tier <tier>
mineru-kit models verify --tier <tier>
```

然后为该启动档位开启托管的本地解析服务。

```bash
mineru config set parse_server.local.managed_tier <tier>
mineru config set parse_server.local.mode managed
mineru server status --json
```

规则：

- 只有用户要求或同意时，才修改本地解析服务配置或重启服务。
- 开启托管模式之前，先下载并核实启动档位（`basic` 或 `standard`）的模型。
- 先设置 `parse_server.local.managed_tier`，再设置 `parse_server.local.mode=managed`。
- 轮询 `mineru server status --json`，目标档位状态正常后才使用托管解析。
- 本地质量解析无法启动时，不自动加 `--remote`，先询问用户。

## 从文件做第一次读取

第一次主动读取本地文件时，用 `mineru parse`。

```bash
mineru parse "report.pdf"
```

默认把可读内容打印到标准输出。只有用户想把结果存成文件时才用 `--output`。

需要结构化的状态、档位、内容和续读信息时，使用 JSON：

```bash
mineru parse "report.pdf" --json
```

PDF 页码选择在命令行、Doclib、API、Gradio 和 Python 中通用，见[页码范围语法与历史结果兼容](docs/next/page-ranges.md)。新请求使用当前语法；已存储的、使用半角 `~` 的正整数页码范围仍可读取，不需要重建 Doclib 缓存。不支持全角 `～` 和负数页码。

指定页码范围（从 1 开始，包含两端；`r1` 是最后一页，`all` 选择全部页面）：

```bash
mineru parse "report.pdf" --pages 1-10
mineru parse "report.pdf" --pages all
```

限制上下文长度：

```bash
mineru parse "report.pdf" --limit 12000
```

不同步等待：

```bash
mineru parse "report.pdf" --no-wait --json
```

等待更久：

```bash
mineru parse "report.pdf" --wait 180 --json
```

输出到文件：

```bash
mineru parse "report.pdf" --output ./report.md
```

规则：

- 路径含空格时加引号。
- 有页码的文档，默认主动读取第一个页窗，通常是 `1-10`；按返回的标记或 `next_request` 继续，而不是默认读取整份文档。
- 除非用户在质量/速度/隐私上有偏好，否则用默认档位。
- 只有用户要求整份文档，或已知文档足够小时，才用 `--pages all`。
- 长文档优先用 `--limit` 加续读。
- 一旦有了定位符，就改用 `mineru read`。

## 接着读

MinerU 的输出可能包含接着读的命令：

```text
<!-- Next: mineru read doc:ab12cd3/tier:standard/page:11 -->
```

或者：

```text
<!-- Next: mineru parse report.pdf --pages 11-20 -->
```

除非用户要求别的页、块、格式或长度限制，否则原样运行建议的命令。

Agent 规则：

- MinerU 给出下一条命令时，不自己猜下一页或下一块。
- 接着读时，不从第 1 页重新解析。
- 没有页码的长文档，续读可能使用 `next_request.after` 中的 `--after` 游标；原样使用该游标。
- 下一条命令或 JSON 输出给出定位符时，优先用 `mineru read`。
- 用 `--limit` 把输出控制在对话预算之内。
- 保留定位符，用于引用和后续阅读。

## 按定位符读取

文档已经解析过，或用户给出定位符时，用 `mineru read`。

定位符形式：

```text
doc:{short_id}
doc:{short_id}/tier:{tier}
doc:{short_id}/tier:{tier}/page:{page_no}
doc:{short_id}/tier:{tier}/page:{page_no}/block:{block_no}
doc:{short_id}/tier:{tier}/page:{page_no}/block:{block_no}/char:{offset}
```

示例：

```bash
mineru read "doc:ab12cd3/tier:standard/page:4"
mineru read "doc:ab12cd3/tier:standard/page:4/block:7"
mineru read "doc:ab12cd3/tier:standard/page:4/block:7" --context 2
mineru read "doc:ab12cd3/tier:standard/page:4" --limit 8000 --json
```

规则：

- 页码和块号从 1 开始。
- 字符偏移从 0 开始，相对于块内文字。
- `--context N` 对页定位符表示前后的页，对块定位符表示前后的块。
- 只给出 `doc:{short_id}` 时，MinerU 应选择质量最高的缓存结果。没有缓存时，先解析文档或报告错误。

## 读取页面或块的图像

只有用户需要目视检查、版面证据、裁剪的插图、页面截图或块级目视核对时，才输出图像。

```bash
mineru read "doc:ab12cd3/tier:standard/page:4" --format image
mineru read "doc:ab12cd3/tier:standard/page:4/block:7" --format image
mineru read "doc:ab12cd3/tier:standard/page:4/block:7" --format image --output ./block-7.png
```

规则：

- 页定位符支持输出 PDF 页面图像。
- PDF 块图像需要有效且非空的 bbox。
- Office 的块图像只适用于图片块。
- 导出多页图像不是默认的阅读流程。
- 没有给出 `--output` 时，MinerU 打印生成的资源路径。

## 搜索与查找

按文件名和本地路径查找用 `find`：

```bash
mineru find "annual report"
mineru find "contract" --ext pdf
mineru find "invoice" --json
```

在已解析的文档内容中搜索用 `search`：

```bash
mineru search "revenue recognition"
mineru search "transformer architecture" --type pdf
mineru search "appendix" --min-tier basic --limit 10 --json
```

规则：

- `find` 不搜索文档内容。
- `search` 只搜索 MinerU 已建立索引的内容。
- 搜索只返回低质量或 `flash` 片段，而用户需要答案时，先以默认质量解析或读取目标文档，再依据其内容。
- 除非回答用户需要，否则不在最终输出中重复敏感的搜索片段。

## 查看状态

查看单个资源用 `show`：

```bash
mineru show file "report.pdf"
mineru show file "report.pdf" --json
mineru show parse 123 --json
mineru show doc "<sha256>" --json
mineru show scan 456 --json
```

查看列表用 `list`：

```bash
mineru list docs
mineru list files --ext pdf
mineru list parses --status parsing
mineru list scans --status running
mineru list docs --json
```

规则：

- 解析超时后，用 `show file` 查看正在进行的解析和已缓存的档位。
- 用 `list parses` 查看排队、解析中、失败或已完成的解析任务。
- 需要结构化输出时用 JSON 模式。

## 监视、扫描与本地库维护

一次性发现或刷新用 `scan`：

```bash
mineru scan "~/Documents/report.pdf"
mineru scan "~/Documents/project"
mineru scan "~/Documents/project" --no-wait --json
```

持续监视文件夹用 `watch`：

```bash
mineru watch add "~/Documents"
mineru watch add "/Volumes/Archive" --removable
mineru watch list
mineru watch rescan "~/Documents"
mineru watch remove "~/Documents"
```

监视规则：

- 监视用于发现文件和建立搜索索引。
- 监视默认使用 `flash`。
- 监视的结果不是最终阅读质量。
- 主动阅读仍应使用 `mineru parse` 或 `mineru read`。
- 命令行会规范化本地路径参数：展开用户目录、转为绝对路径、统一分隔符。
- `watch rescan` 和 `watch remove` 可以使用监视 id 或监视根路径。
- 除非解析规则明确允许远程，否则监视不会触发远程解析。

只有用户想为某些路径设置自动解析策略时，才使用解析规则：

```bash
mineru config parsing-rules add "*/papers/*" --tier standard --pages all
mineru config parsing-rules add "*/contracts/*" --tier standard --remote
mineru config parsing-rules list
mineru config parsing-rules remove 3
```

用排除规则阻止发现：

```bash
mineru config exclude-rules add "*/node_modules/*"
mineru config exclude-rules list
mineru config exclude-rules remove 5
```

用 `forget` 让 MinerU 忘记某个文件或文件夹，不删除源文件：

```bash
mineru forget "~/Documents/old.pdf"
mineru forget "~/Documents/project"
mineru forget "~/Documents/project" --no-dry-run
```

本地维护用 cleanup：

```bash
mineru cleanup deleted-files
mineru cleanup deleted-files --no-dry-run
mineru cleanup orphan-docs
mineru cleanup orphan-docs --no-dry-run
mineru cleanup temp
mineru cleanup temp --older-than 14
```

规则：

- `forget` 不删除源文件。
- `forget` 不能阻止被监视的路径再次被发现。
- 目标是监视根路径时，先移除监视。目标在某个生效的监视之内时，提醒以后的扫描可能重新发现它。
- `scan` 不创建监视。
- `scan` 只刷新文件的发现状态，不表示已经收录或解析完成。
- `cleanup deleted-files` 和 `cleanup orphan-docs` 默认只试运行；只有用户确实要清理时才加 `--no-dry-run`。
- `cleanup orphan-docs --no-dry-run` 会删除不再关联任何已知文件路径的文档的解析缓存，只在维护时使用。

## 重新解析与缓存控制

对同一文档和档位，MinerU 会缓存解析结果。

为当前请求强制重新解析：

```bash
mineru parse "report.pdf" --force
```

使已缓存的解析结果失效：

```bash
mineru invalidate "report.pdf"
mineru invalidate "report.pdf" --tier standard
```

规则：

- 正常阅读优先使用缓存结果。
- 用户要求重新解析，或已知缓存输出过期或错误时，用 `--force`；它让本次请求跳过已完成的缓存，但不会使旧结果失效或删除旧结果。
- 用户希望以后的解析和读取都不用已有结果时，用 `invalidate`；失效不会自动开始新的解析。
- 缓存控制不包括删除用户文件。

## 配置

显示配置：

```bash
mineru config show
mineru config show --json
```

只有用户给出明确的配置键时，才设置或取消某个值：

```bash
mineru config get "<key>"
mineru config set "<key>" "<value>"
mineru config unset "<key>"
```

重要的环境变量：

| 变量 | 含义 |
|---|---|
| `MINERU_HOME` | MinerU 主目录，默认 `~/.mineru` |
| `MINERU_API_KEY` | 明确允许远程时，远程解析使用的 API 密钥 |

规则：

- 配置了远程 URL/API 密钥，本身不等于授权上传。
- 仍然需要 `--remote` 或允许远程的解析规则。
- 避免打印配置中的密钥。

## 远程 API 用量

查询已配置的远程 API 的用量和限额：

```bash
mineru usage
mineru usage --json
```

## JSON 输出

Agent 需要稳定的、机器可读的字段时，使用 `--json`。

`mineru parse --json` 返回：

```json
{
  "parse": { "...": "parse summary" },
  "content": { "...": "readable content and continuation data" }
}
```

解析仍在进行、已超时，或使用了 `--no-wait` 时，`content` 可能是 `null`。

错误的格式：

```json
{
  "error": {
    "type": "engine_error",
    "code": "quality_tier_unavailable",
    "message": "...",
    "param": "tier",
    "retryable": false,
    "user_action": "...",
    "docs_url": null
  }
}
```

Agent 规则：

- 根据 `error.code` 分支，不根据 `message` 中的文字。
- 遵守 `retryable`。
- 用 `user_action` 决定下一条命令或给用户的建议。
- 不要去掉解析内容中的定位符字段，续读和引用都需要它们。

## 错误恢复

### 正常质量的恢复关口

主动阅读文档时返回 `quality_tier_unavailable` 或 `no_engine`：

1. 运行 `mineru server status --json`，查看本地可用的档位和解析服务状态。
2. 没有可用的本地质量档位时，按[检查本机硬件](#检查本机硬件)执行。本地解析服务没有配置或被禁用，不能证明硬件不支持。
3. 列出当前可用的档位。检查过硬件时，同时列出检测到的硬件，以及每个适用的本地档位是否满足硬件条件。然后按“质量档位”一节的要求请用户选择。
4. 停下来，等用户选择恢复途径。
5. 只执行选中的途径。失败时报告失败，并带着剩余的适用选择回到这个关口。

除非用户已经要求或授权改用别的解析器，否则在这个关口之前不要使用其他文档解析器。可恢复的 MinerU 安装或档位错误，本身不代表 MinerU 不可用。

常见错误码按下表处理：

| 代码 | 含义 | Agent 怎么做 |
|---|---|---|
| `server_not_running` | MinerU 后台服务不可用 | 运行 `mineru server start`，然后重试一次 |
| `quality_tier_unavailable` | 正常阅读质量不可用 | 按“正常质量的恢复关口”处理，不自动改用别的工具 |
| `no_engine` | 请求的档位在本地不可用 | 按“正常质量的恢复关口”处理，不自动改用别的工具 |
| `engine_unavailable` | 引擎进程不可用 | `retryable` 为真时重试；否则检查 `mineru server status` |
| `parse_server_unavailable` | 无法连接解析服务 | 检查 `mineru server status`；不改变隐私边界 |
| `tier_mismatch` | 请求的档位不受支持 | 请用户选择受支持的档位 |
| `parse_failed` | MinerU 无法解析该文件 | 报告失败；只有隐私规则允许时才建议换档位 |
| `parse_timeout` | 解析超时 | 用更长的 `--wait` 重试、查看状态，或在用户接受时用较低档位 |
| `parse_oom` | 内存或显存耗尽 | 建议降低质量、缩小 `--pages`，或在获得许可后使用远程 |
| `remote_not_allowed` | 可能需要远程，但没有授权 | 询问用户能否上传；不自行加 `--remote` |
| `invalid_api_key` | API 密钥无效 | 请用户设置有效的密钥 |
| `quota_exceeded` | 远程额度用完 | 建议等待或使用本地 |
| `rate_limit_exceeded` | 达到远程速率限制 | 合适时稍后重试 |
| `file_not_found` | 路径或文件 id 不存在 | 询问正确的路径，或运行 `mineru find` |
| `file_permission_denied` | 本地文件不可读 | 请用户修正权限 |
| `file_type_unsupported` | 格式不受支持 | 报告不支持的类型 |
| `file_encrypted` | 文件有密码保护 | 请用户提供解锁的副本 |
| `file_corrupted` | 文件无法读取 | 请用户提供有效的副本 |
| `page_range_invalid` | PDF 的 `--pages` 值有误，或对非 PDF 输入使用了 `--pages` | 修正 PDF 页码范围，或省略它以解析整份文档 |
| `parse_not_required` | 输入是可以直接读取的文本文件 | 直接读取源文件，不重试 `mineru parse` |
| `not_cached` / `cache_miss` | 请求的缓存内容不存在 | 运行 `mineru parse` |

重试规则：

- 服务启动的短暂问题，或明确可重试的错误，重试一次。
- 解析失败不无限重试。
- 没有理由时，不改变档位、页码或远程/本地的隐私边界。
- 恢复过程中没有用户许可，不加 `--remote`。

## 用 MinerU 的输出回答用户

读过文档后回答时：

- 依据解析出的内容，而不是对文档的假设。
- 用户需要追溯时，引用定位符。
- 优先用简短引文加页/块引用，而不是大段复制。
- 内容被截断时，说明答案只依据目前读到的页/块。
- 结论需要未读部分时，先继续读。
- 涉及表格、公式、插图或版面的问题，读取相关页/块，需要时输出图像。

引用格式示例：

```text
The warranty period is 24 months (doc:ab12cd3/tier:standard/page:7/block:3).
```

```text
The method is described across pages 4-5; I checked doc:ab12cd3/tier:standard/page:4 and doc:ab12cd3/tier:standard/page:5.
```

## 操作规则

- 不把 `flash` 作为默认的最终阅读质量。
- 有效的定位符和缓存结果足够时，不重新解析。
- 不忽略续读命令。
- 按页/块接着读就能回答时，不加载整份长文档。
- 不删除源文件。
- 不暴露密钥、API 密钥或不必要的本地路径。
- 有 JSON 的 `error.code` 或 `next_request` 时，不根据给人看的文字分支。
