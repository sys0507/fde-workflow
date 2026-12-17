---
name: build-ontology
description: 从数据和分析目标出发，初建业务本体（语义层）：根据已有需求和项目历史整理相关问题，到数据里找依据，建出第一版并自动展示有依据的结果。需要统一业务概念、口径和关系，而项目里还没有本体时使用。
---

<!-- 译自上游 ruc-datalab/EvoOntology（MIT，见 UPSTREAM-LICENSE），并按本工作流包做过适配。 -->

# 构建本体层

为目标工作负载构建第一版本体层。

目标是从问题和对数据环境的探索中，发现可复用、有证据支撑的分析知识。

语义 schema 规定本体层的结构；Builder Agent 在这个 schema 之下发现并填充语义内容。

---

# 开始之前

阅读：

- references/ontology-schema.md
- references/ontology-interaction-protocol.md
- references/ontology-layer-data-boundary.md
- references/project-context.md
- references/workload-experience.md

生成的本体层**必须**遵守 ontology-schema.md。

语义交互的假设**必须**遵守 ontology-interaction-protocol.md。

不要创造其他语义对象结构。

所有数据集访问、划分使用、冻结和评测边界，**必须**遵守 ontology-layer-data-boundary.md。

---

# 构建流程

## Step 0 — 初始化构建上下文

构建之前，先确定项目上下文和数据边界。

如果已有生效的语义版本，不要重建或覆盖。除非用户明确要求新建工作区或破坏性地重新初始化，否则引导用户使用演化（`evolve-ontology`）。

### 1. 确定上下文

如果 `.evoontology/project.json` 已存在，加载并复用其中的项目上下文。除非用户明确要求重新配置，否则不重新推断、不覆盖。

否则，确定项目模式：

- **固定划分模式（Fixed-Split Mode）**：有预先定义的数据集划分和外部 Evaluator。
- **滚动轨迹模式（Rolling-Trajectory Mode）**：先用种子工作负载初始化本体层，之后用积累的 Task 轨迹演化。

确定目标数据源和分析目标。按 references/workload-experience.md 的工作负载准备流程执行：先用用户给出的问题，再用相关的项目历史，最后用有证据支撑的生成问题补齐覆盖缺口。用户提供问题文件是可选的。确定工作负载来源和 Evaluator。存在标准答案（Ground Truth）时，只登记它的位置供 Evaluator 使用；Builder 和 Evolver 不得读取。

### 2. 确定数据边界

**固定划分模式**：

- 按 `references/ontology-layer-data-boundary.md` 创建或加载冻结的划分；
- 确认演化训练、验证和留出子集；
- 只向 Builder 开放允许用于构建/演化的工作负载。

**滚动轨迹模式**：

- 用已确定的种子工作负载和目标数据环境做初始构建；
- 初始构建时不创建 Fold A/B 或验证保留集。

### 3. 确认并保存

简要说明数据源、分析范围和评测边界。请求中已有的明确授权直接沿用；只有数据源或业务定义仍存在实质歧义时才询问。用 `configure_ontology_project` 保存上下文。不要求用户选择内部模式名。后续演化必须复用这份上下文，而不是重新推断。

**阶段产出**：已确定并保存的项目上下文和数据边界。

## Step 1 — 由工作负载引导的探查

### 理解工作负载的要求

只读取已保存的项目边界允许的工作负载：固定划分模式下是冻结的构建划分，滚动轨迹模式下是种子工作负载。

识别：

- 反复出现的分析维度；
- 推理需要的概念和指标；
- 概念之间需要的关系；
- 可靠回答问题所需的证据。

建立一份工作负载覆盖图。

覆盖图是构建过程的产物，不属于语义层。它的作用是保证重要的分析要求不会在构建中丢失。

语义构建从分析要求开始。冷启动时，可以先查看元数据来帮助提出有依据的分析问题，但不能把物理表结构变成没有依据的业务语义。

### 设计语义要求

把工作负载要求转成 ontology-schema.md 定义的语义对象。

确定：

- 需要的 Term；
- 需要的 Mapping；
- 有用的 Relation，使用 ontology-schema.md 定义的五个受控 `relation_type` 值之一：association / hierarchy / composition / equivalence / derivation；
- 必要的 Constraint。

每条 Relation 按 ontology-schema.md 中的判定优先级确定关系类型。不使用 `affects`、`belongs_to` 这类自由文本类型。

保持本体层最小、可复用。没有明确工作负载用途的对象不创建。

### 探索数据环境中的证据

用可用的只读工具查看目标数据环境，包括数据库、结构化文件、文档、元数据和其他支持的数据源。

对每项语义要求：

- 根据结构元数据、关系、工作负载用语和代表性内容，找出合理的候选数据源、结构和元素；
- 查看并比较各候选的粒度、标识符、字段、关系、元数据和代表性内容；
- 多个候选在语义上都说得通时，不在第一个像样的匹配处停下；
- 剩余候选在工作负载、数据结构、元数据、代表值或观察内容中都没有支持时，停止扩展；
- 核实所选落地的含义、范围和粒度；
- 记录支持证据；区分对分析很重要时，也记录为什么没选其他候选。

语义对象必须以目标数据环境中可复现的观察为依据。不从外部知识推断没有依据的概念。

多个数据源或元素都可能对应同一个分析概念时，记录它们各自的语义角色、粒度、范围和适用条件。

用 Mapping 把分析概念连到具体的数据源、结构或元素；用 Constraint 记录以数据为依据的适用条件、取值解释和业务规则；用 Relation 记录 Term 之间的语义联系；用 Evidence 记录支持这些语义主张的可复现观察。

**阶段产出**：候选语义对象及其数据依据。

---

## Step 2 — 以证据为依据的落定

### 生成本体层

按 ontology-schema.md 创建语义对象：

- Term；
- Mapping；
- Relation；
- Constraint；
- Evidence。

每个生效的语义对象都必须能追溯到：

- 一项工作负载要求；
- 数据环境中的证据。

本体层应保留工作负载覆盖图的要求，同时只存放经过验证的语义知识。

语义对象**只能**包含 ontology-schema.md 定义的字段。不要加入生成查询的指令、SQL 模板、过程式推理步骤或针对某道题的解法，也不要把这些禁止内容塞进 schema 的自由文本字段来绕过限制。

Relation 对象**必须**使用五个受控 `relation_type` 值之一，并从语义上描述联系，而不是写成查询模板。

Constraint 对象**必须**包含合适的 `trigger_keywords`，这样运行时才能找到相关约束。

### 验证本体层

验证：

- 覆盖图中每个重要分析维度，在存在有效依据的地方都有有依据的语义对象表示；
- Mapping 对应真实的数据结构；
- Relation 和 Constraint 把需要的语义关系、适用条件、取值解释或业务定义写明确；
- Evidence 可以复现；
- 语义对象可以通过语义交互协议访问；
- 语义对象只包含 schema 定义的字段。

覆盖验证确认的是语义可用且有依据，本身不保证任务能执行成功。

没有有效依据时，记录为覆盖缺口或已知限制。不要编造语义对象。

修订没有依据、有歧义、不完整或不符合 schema 的对象。

### 发布

发布本体层的初始版本，包含：

- 语义对象和证据；
- 已知限制；
- 构建元数据；
- 项目模式和数据边界元数据；
- 固定划分模式下的划分标识；
- 滚动轨迹模式下的种子工作负载来源。

通过 `evo-semantic` MCP 工具完成发布（把 `.evoontology/` 的绝对路径作为 `workspace` 传入；不要运行 `python -m evoontology...`），顺序如下：

1. `save_version` — 写入 `ontology_v0` 的五个记录文件；
2. `annotate_ontology_version` — 保存摘要、限制，以及问题与对象的关联；
3. `publish_ontology_build` — 校验、激活、初始化演化状态，并自动渲染/打开“结果与问题”浏览页。

用户要求做任务演示时，用任务记录工具运行有代表性的公开问题，之后刷新 `visualize_ontology`。不要把结构校验说成任务准确率的证明。展示失败时，报告发布已成功并重试渲染，不重建本体。

初始构建不是一次演化运行。在第一次演化运行完成之前，`last_evolution_trajectory`、`last_evolution_time` 等演化历史字段必须保持未设置。

**阶段产出**：已激活的初始本体层，以及已初始化的演化触发状态。

## 在 Codex 和 Claude Code 中展示

对 publish_ontology_build、finalize_evolution_run 和 visualize_ontology：

- `presentation:"codex"`（沿用上游名称）只是为生成的 HTML 启动本机回环预览服务，并返回 `presentation.browser_url`（visualize_ontology 返回 `browser_url`）；它不会打开外部浏览器。宿主有内置浏览器工具时，配合 `open_browser:false` 使用。
- **Codex 桌面版**：用可用的 open_in_codex 工具打开该 URL：target:{type:"browser",url:browser_url}，placement:"right"。
- **Claude Code（或其他宿主）**：用宿主的浏览器工具打开该 URL（桌面版浏览器面板、Chrome 扩展或浏览器 MCP）。没有浏览器工具时，传入 `presentation:"external"` 让系统浏览器打开文件，或返回 `html_path`。
- 尽量复用已有的预览标签页。没有浏览器工具时，返回可用的 URL 和文件路径，不声称已经打开。用户明确要求无界面运行时，跳过预览启动。

`evo-semantic` MCP 服务随包放在 `vendor/evoontology/`；在 Codex 和 Claude Code 中的登记方法见本工作流包的 `vendor/evoontology/INSTALL.md`。会话里没有 `evo-semantic` 工具，说明服务没有加载；如实说明，不要直接运行 Python 模块代替。
