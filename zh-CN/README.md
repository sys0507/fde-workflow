# FDE 工作流 Skills

一套给编程 Agent 用的工作方法，用来交付企业 AI 项目：从客户的一句需求，到需求对齐、开发、验证、交付和后续修改。共 27 个 skill，同时支持 **Codex** 和 **Claude Code**。

FDE 指驻场到客户业务里、把 AI 项目做到能用的工程师。这套 skills 就是给这个角色准备的，不含任何客户信息、品牌或 Logo，可以用在任何项目上。

它主要解决四个问题：

| 问题 | 做法 |
|---|---|
| 客户到底在做什么？ | 整理资料、逐个追问，分清“客户说的”和“我们猜的” |
| 我们承诺系统怎么工作？ | 写成需求和规格，每条都有编号和依据 |
| 哪个功能兑现这个承诺？ | 拆成功能和任务，从需求到代码能一路查到 |
| 怎么证明做到了？ | 真的运行检查，由脚本留下记录 |

**目录**：[快速开始](#快速开始) · [该怎么说](#该怎么说) · [完整流程](#完整流程) · [自然语言提示词](#自然语言提示词) · [27 个 skill](#27-个-skill) · [项目目录](#项目会变成什么样) · [固定规则](#始终遵守的规则) · [安装说明](#安装说明) · [可选功能](#可选功能) · [实测情况](#实测情况与已知限制) · [常见问题](#常见问题) · [维护](#维护本包) · [来源与许可](#来源与许可)

## 快速开始

**1. 准备**：Python 3.10 以上，以及 Codex 或 Claude Code。下面的命令写作 `python3`，Windows 上换成 `py -3` 或 `python`。

**2. 建一个工作区目录**，把客户资料放进里面的 `Raw/`：

```text
我的工作区/
└── Raw/          客户给的原始资料，只读
```

已有项目时，用项目所在的上一层目录作为工作区。

**3. 安装**。在本包的根目录运行：

```bash
python3 scripts/install_skills.py <工作区路径>
```

**4. 在工作区目录里启动 Codex 或 Claude Code**，直接说你的情况：

> 我有一份客户访谈纪要，从哪里开始？

不知道该用哪个 skill 时，用总入口 `fde-workflow`：Codex 写 `$fde-workflow`，Claude Code 写 `/fde-workflow`。

## 该怎么说

不用记 skill 名字，按平常的说法讲就行。

| 你的情况 | 可以这样说 | 会用到 | 做到哪里停 |
|---|---|---|---|
| 想先听建议 | “下一步该做什么？先别改任何东西。” | [fde-workflow](skills/fde-workflow/README.md) | 给出建议，不动文件 |
| 需求说不清 | “我只有一份访谈纪要，先帮我弄清问题。” | [understand-business](skills/understand-business/README.md) | 理解稿交你校验 |
| 新项目 | “从 Raw 里的资料开始，做到第一个功能验收通过。” | [build-fde-project](skills/build-fde-project/README.md) | 授权的功能验收通过 |
| 接手旧系统 | “先帮我看懂搜索是怎么实现的，别改代码。” | [understand-existing-system](skills/understand-existing-system/README.md) | 现状资料写好 |
| 改功能、修问题 | “客户说导出的日期少了一天，查一下并修好。” | [maintain-project](skills/maintain-project/README.md) | 验证完并留下记录 |
| 删数据、群发、上线 | “把过期账号删掉。” | [maintain-project](skills/maintain-project/README.md) | 列好名单、备好份，等你确认 |
| 交付 | “F001 做完了，整理交付材料。” | [deliver-project](skills/deliver-project/README.md) | 材料齐备，缺项写明 |
| 接着之前的做 | “接着另一个窗口昨天的工作。” | [read-session-context](skills/read-session-context/README.md) | 说清进度，回到原任务 |

说清两件事，效果会好很多：**做到哪一步为止**，以及**哪些不能动**。

想要更完整、能直接复制的说法，看[自然语言提示词](#自然语言提示词)。

## 完整流程

只有新项目才走完整流程。修一个问题不需要重做需求、看板或原型。

```mermaid
flowchart LR
    Z[Step 0<br/>安装与选起点] --> A[Step 1<br/>弄清问题]
    A --> B[Step 2<br/>写开发依据]
    B --> C[Step 3<br/>逐个功能开发与验证]
    C --> D[Step 4<br/>交付]
    D --> E[客户反馈]
    E -->|按影响范围回到对应步骤| B
    E -->|只影响一个功能| C
    C -->|下一个已授权的功能| C
```

| 步骤 | 主要顺序 | 进入下一步的条件 |
|---|---|---|
| Step 0 安装与入口 | 安装 → 看现状、选起点 →（按需）接续旧会话 | 知道从哪一步开始、做到哪里停 |
| Step 1 弄清问题 | 整理资料或追问业务 →（按需）自查看板 →（按需）给客户试的原型 | 做什么、怎么用、怎样算做到，已和客户说清 |
| Step 2 写开发依据 | PRD → 总规格 → 拆功能 → 技术选型 | 前一份文档确认后，才写下一份 |
| Step 3 开发与验证 | 展开一个功能 → 先写验收用例 → 实现 → 运行检查 | 必需的检查真的通过 |
| Step 4 交付 | 整体验收 → 整理交付材料 | 没通过、没验证的都如实写明 |

每一步用哪个 skill、哪些可以跳过，见[使用顺序流程图](skills/fde-workflow/references/skill-catalog.md#使用顺序)。

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

- **新项目**：从 Step 0 往下做。标了“按需”的，用不上就跳过。
- **已有项目要修改**：装好后直接看 4.3 和 4.4；系统陌生时，先做 1.5。
- 每条只列最常用的说法。点 skill 名字，可以看它的其他提示词。

### Step 0：安装与入口

0.1 和 0.2 在本包的根目录里发，其余的都在工作区里发。

**0.1 安装到工作区**

```text
把这套 skills 安装到工作区 <工作区路径>，平台是 <Codex / Claude Code / 两个都装>。
先用 scripts/install_skills.py 的 --dry-run 告诉我会写入哪些文件，
我确认后再正式安装，装完用 --check 检查一遍。
不要改动工作区里已有的资料和代码。
```

**0.2 更新已安装的 skills**（按需）

```text
检查工作区 <工作区路径> 里安装的 skills 是不是最新版本，列出不一致的。
如果我在已安装的文件里做过修改，先告诉我改了什么，
等我确认后再用 --update 更新。
```

**0.3 看现状，选起点** · [`fde-workflow`](skills/fde-workflow/README.md#自然语言提示词)

```text
使用 `fde-workflow`，看一下当前项目的现状，告诉我处在哪个阶段、
还缺什么、下一步该用哪个 skill、进入它要满足什么条件。
区分哪些文件你读过、哪些只看到文件名。
先只给建议，不要写文件或改代码。
```

**0.4 接着之前的会话做**（按需） · [`read-session-context`](skills/read-session-context/README.md#自然语言提示词)

```text
使用 `read-session-context`，找到当前项目里<昨天 / 某个日期 / 标题关键词>的会话，完整读一遍。
告诉我当时定了什么、做了什么、还剩什么，每条附上原话和出处。
把我的决定、助手的提议、助手声称已完成的事分开列。
先只整理，等我确认后再继续做。
```

### Step 1：弄清问题

1.3 和 1.4 至少做一个：资料齐全用 1.3，业务说不清用 1.4，两个都做也可以。没有界面的产品不用做 1.6 和 1.8。

**1.1 搭工作区和工程骨架** · [`build-fde-project`](skills/build-fde-project/README.md#自然语言提示词)

```text
使用 `build-fde-project`，在当前工作目录下新建产品工程 <工程目录名>，
产品名称是 <产品名称>，一句话定位是 <定位>。
需要 <frontend/ 和 backend/ / 只要 backend/>。
先只搭好目录和文档模板，保留已有文件，不写产品代码。
```

**1.2 建好放客户资料的目录**（按需） · [`prepare-requirement-materials`](skills/prepare-requirement-materials/README.md#自然语言提示词)

```text
使用 `prepare-requirement-materials`，在当前工作目录的 Raw/ 下准备
confirmed-requirements/，包含 customer-requirements/、
communication-records/、business-agreements/ 三个子目录。
告诉我每类应放哪些文件。先只准备目录，保留已有内容。
```

**1.3 整理客户给的资料** · [`normalize-project-requirements`](skills/normalize-project-requirements/README.md#自然语言提示词)

```text
使用 `normalize-project-requirements`，从 <来源文件夹，例如 Raw/> 中筛选
客户需求、业务约定和沟通记录，统一整理到
docs/01_normalize-project-requirements/，建立索引，并在项目 AGENTS.md 登记入口。
保留原始文件，数字、日期和确认状态不要改。
资料之间有冲突时标出来，不替我决定。
```

**1.4 把说不清的业务问清楚**（按需） · [`understand-business`](skills/understand-business/README.md#自然语言提示词)

```text
使用 `understand-business`，先读 Raw/ 里的资料，再和我逐步弄清业务：
谁在做什么、哪一步有困难、希望改善什么。
每次只问我一个最关键的问题；我不知道的，记成待核实，并给我一句可以直接问客户的话。
最后整理到 docs/01_business-understanding/，把资料原文、我的说法和你的推断分开写。
不写 PRD，不做原型。
```

**1.5 看懂已有系统**（按需） · [`understand-existing-system`](skills/understand-existing-system/README.md#自然语言提示词)

```text
使用 `understand-existing-system`，结合源码和已有文档，帮我弄清 <某项功能或业务>
现在是怎样工作的：从哪里进入、怎么处理、数据怎么变化、失败时怎么办。
整理到 docs/existing-system/，写明代码位置和依据，并在项目 AGENTS.md 登记入口。
文档和代码不一致时两边都列出来。只梳理现状，不改代码。
```

**1.6 自己检查需求有没有对上**（按需） · [`review-project-requirements`](skills/review-project-requirements/README.md#自然语言提示词)

```text
使用 `review-project-requirements`，根据 <需求资料位置，例如 docs/01_normalize-project-requirements/>
梳理客户痛点、对应功能和预期效果，
在 docs/02_requirement-playground/ 生成看板。
每条都要能对应到资料原文；没有依据的指标不要写，待确认的内容标清楚。
```

**1.7 边调边看，探索其他问题**（按需） · [`playground`](skills/playground/README.md#自然语言提示词)

```text
使用 `playground`，做一个可以交互的单文件网页，帮我比较 <要探索的主题>。
我想调整的选项有：<选项一、选项二、选项三>。
改动后立即看到效果，提供几组预设，并生成一段可以复制的提示词。
不依赖外部网络。
```

**1.8 做原型和客户对齐**（按需） · [`build-frontend-prototype`](skills/build-frontend-prototype/README.md#自然语言提示词)

```text
使用 `build-frontend-prototype`，根据 <需求资料位置> 做一个可点击的原型，
让客户看懂 <要讨论的业务流程> 以后会怎样进行。
先做整体设计，再做页面，用模拟数据，不接真实后端。
设计记录放在 docs/03_prototype-design/，页面放在 docs/04_frontend-prototype/。
告诉我怎么打开、按什么顺序体验，哪些是还没确认的假设。
```

### Step 2：写开发依据

按顺序做，前一份文档确认后再写下一份。

**2.1 写产品需求** · [`product-prd`](skills/product-prd/README.md#自然语言提示词)

```text
使用 `product-prd`，根据 <需求资料位置> 和我们前面的讨论，整理成 docs/PRD.md。
写清为什么做、给谁用、做什么、不做什么、怎样算做到，每条需求注明来源。
不确定的列为开放问题，不要编造目标和指标。
先保持草稿状态，把需要我决定的事集中列出来。
```

**2.2 统一共用规则** · [`product-spec`](skills/product-spec/README.md#自然语言提示词)

```text
使用 `product-spec`，把已确认的 docs/PRD.md 转成 docs/specs/product-spec.md。
统一多个功能共用的对象、状态、规则和失败后的处理，每条对应到 PRD 的需求和验收。
不写技术选型。发现 PRD 没覆盖的新需求先告诉我，不要直接加进去。
需要我确认的含义集中列出来。
```

**2.3 拆分功能** · [`feature-spec-planning`](skills/feature-spec-planning/README.md#自然语言提示词)

```text
使用 `feature-spec-planning`，根据已确认的 PRD 和总规格拆分功能。
先把推荐的拆分、依赖和开发顺序给我看，
我确认后写入 docs/specs/feature-map.md。
只做功能清单，先不要展开每个功能的规格。
```

**2.4 选知识检索方案**（按需） · [`select-rag-architecture`](skills/select-rag-architecture/README.md#自然语言提示词)

```text
使用 `select-rag-architecture`，我们需要让系统 <要回答的问题或要查的内容>，
资料在 <数据位置或说明>，限制条件是 <能否外发、延迟、费用等>。
给出推荐方案、理由、没选其他方案的原因，以及什么情况会改变结论。
从最简单、能满足要求的方案开始。先不安装、不建索引。
```

**2.5 选 Agent 执行方案**（按需） · [`select-agent-architecture`](skills/select-agent-architecture/README.md#自然语言提示词)

```text
使用 `select-agent-architecture`，业务流程是 <简述步骤>，
其中 <哪些步骤> 需要人工确认，可能的中断情况是 <等待多久、会不会重启>。
先说明谁做什么、状态存在哪里、失败后怎么恢复，再比较合适的方案。
普通代码能解决就直接说。先不安装任何框架。
```

**2.6 确定整体架构** · [`build-fde-project`](skills/build-fde-project/README.md#自然语言提示词)

```text
使用 `build-fde-project`，根据已确认的 PRD、总规格、功能清单和技术选型，
写好 docs/architecture/architecture.md。
说明前后端、数据、接口和运行方式怎样配合，没定的地方列出来问我。
我确认后再标为已确认。先不写产品代码。
```

### Step 3：逐个功能开发与验证

每个功能重复一遍。3.3 到 3.11 只在功能涉及数据或业务概念时才用，在写代码之前做完，并把结论写回这个功能的 plan.md。3.12 用于工程里还没有代码的第一个功能；从第二个功能起，把提示词里的 `build-fde-project` 换成 `maintain-project`。

**3.1 展开一个功能** · [`feature-spec-planning`](skills/feature-spec-planning/README.md#自然语言提示词)

```text
使用 `feature-spec-planning`，展开 <功能编号，例如 F001>，写好 spec.md、plan.md 和 tasks.md，
并用 `project-evals` 设计验收用例。
计划要以真实代码和已确定的架构为依据，架构没定的地方先告诉我。
完成后运行开工前校验。只做这一个功能的规划，不写代码。
```

**3.2 单独设计或补充验收用例**（按需） · [`project-evals`](skills/project-evals/README.md#自然语言提示词)

```text
使用 `project-evals`，根据 <功能编号，例如 F001> 的验收标准设计用例，
保存到 evals/，写清输入、操作和预期结果。
除了正常情况，也要覆盖失败和边界情况。
没有依据的指标标为待确定。先只设计，不执行。
```

**3.3 给业务数据分类**（按需） · [`classify-project-data`](skills/classify-project-data/README.md#自然语言提示词)

```text
使用 `classify-project-data`，先盘点 <资料位置> 里有哪些类型的文件，再逐个读取内容，
结合业务需求和我讨论怎么分类。
每次只问我一个关键问题，并给出你的建议和理由。
方案写到 docs/data-classification/classification-plan.md，
等我确认后再生成分类索引。不要移动、改名或复制原文件。
```

**3.4 选数据处理方案**（按需） · [`prepare-business-data`](skills/prepare-business-data/README.md#自然语言提示词)

```text
使用 `prepare-business-data`，检查 <资料位置> 和本机环境，
推荐合适的解析和清洗方案，用途是 <检索 / 分析 / 建模等>。
外发要求：<不允许外发 / 只允许指定文件 / 允许>。
说明推荐理由、限制、费用和需要安装的东西。
先只给方案，不安装、不上传、不处理。
```

**3.5 转换文档**（按需） · [`docling`](skills/docling/README.md#自然语言提示词)

```text
使用 `docling`，在本机把 <文件路径> 转成 Markdown，保存到 <输出目录>。
告诉我转换是否成功、共多少页，表格和图片有没有丢失。
没有安装 Docling 时先告诉我，不要自动安装。
```

**3.6 读长文档和扫描件**（按需） · [`mineru`](skills/mineru/README.md#自然语言提示词)

```text
使用 `mineru`，在本机读取 <文件路径>，回答：<问题>。
注明答案在第几页。文档没写的就说没写，没读到的部分也告诉我。
不要使用远程解析，不要上传文件。
```

**3.7 在线解析复杂版面**（按需） · [`paddleocr-doc-parsing`](skills/paddleocr-doc-parsing/README.md#自然语言提示词)

```text
使用 `paddleocr-doc-parsing`，解析 <文件路径>，提取表格、公式和正文，
结果保存到 <输出目录>。
这份文件已确认可以上传到在线服务。只上传这一份，不要处理其他文件。
令牌已经设在环境变量里，不要显示出来。
```

**3.8 从文字里抽取信息**（按需） · [`langextract-usage`](skills/langextract-usage/README.md#自然语言提示词)

```text
使用 `langextract-usage`，从 <文本位置> 中抽取 <要抽取的几类信息>，
每条都要能查到原文位置。
先写一两个贴近业务的例子给我看，再用少量文本试跑。
模型使用 <本机模型 / 已允许的云端模型>，不要换成其他服务。
找不到原文位置的结果单独列出来，不算已证实。
```

**3.9 统一业务概念**（按需） · [`build-ontology`](skills/build-ontology/README.md#自然语言提示词)

```text
使用 `build-ontology`，根据 <数据来源> 为 <分析目标> 建第一版本体。
主要想回答的问题有：<问题一、问题二、问题三>。
数据只读，不要修改。每个概念都要有数据依据，找不到依据的记为缺口。
业务定义不确定时先问我。完成后打开结果页面。
```

**3.10 查看本体**（按需） · [`explore-ontology`](skills/explore-ontology/README.md#自然语言提示词)

```text
使用 `explore-ontology`，打开当前项目正在使用的本体，
告诉我它覆盖了哪些问题、哪些概念缺少依据。只查看，不要修改。
```

**3.11 改进本体**（按需） · [`evolve-ontology`](skills/evolve-ontology/README.md#自然语言提示词)

```text
使用 `evolve-ontology`，根据 <任务记录位置或时间范围> 改进当前本体，
重点解决 <表现不好的问题类型>。
先用快速档，最多 2 轮。开始前说明评测方法和可能产生的费用，等我确认。
只有证明比旧版更好、没有明显退步时，才替换旧版。
```

**3.12 开始写代码** · [`build-fde-project`](skills/build-fde-project/README.md#自然语言提示词)

```text
使用 `build-fde-project`，<功能编号> 的 spec.md、plan.md、tasks.md 已经准备好，开始实现。
先运行开工前校验，通过后按 tasks.md 的顺序写代码。
每个任务真的验证过才打勾，再用 `project-evals` 执行验收并记录结果。
只做这一个功能，不部署、不发布。
```

**3.13 执行验收** · [`project-evals`](skills/project-evals/README.md#自然语言提示词)

```text
使用 `project-evals`，执行 <功能编号> 的验收用例，优先使用项目已有的测试。
把实际命令、结果和没验证的部分记录到 docs/verification/。
不通过就如实报告，不要修改用例或降低标准，也先不要改代码。
```

**3.14 修复没通过的验收**（按需） · [`maintain-project`](skills/maintain-project/README.md#自然语言提示词)

```text
使用 `maintain-project`，<功能编号> 的验收没有通过，结果记录在 <位置>。
先找到原因再修改代码，然后重新运行没通过的和受影响的检查。
不要修改用例、降低标准或删掉检查来通过。
如果发现是需求本身有问题，先告诉我。
```

### Step 4：交付与后续修改

4.3 到 4.6 在日常维护时也会反复用到。

**4.1 交付前整体验收** · [`project-evals`](skills/project-evals/README.md#自然语言提示词)

```text
使用 `project-evals`，对本次交付范围做一次跨功能的整体验收，
逐项列出通过、不通过、没运行和环境受阻，并说明依据。
```

**4.2 整理交付材料** · [`deliver-project`](skills/deliver-project/README.md#自然语言提示词)

```text
使用 `deliver-project`，为 <交付范围和版本> 整理交付材料，接收方是 <客户 / 运维 / 下一任开发者>。
内容包括交付总览、验收结果、运行方法、使用说明和交接事项，放在 docs/delivery/。
没通过、没验证和缺少的内容如实写明，不要把材料齐备写成客户已验收。
只在本地整理，不要对外发送或部署。
```

**4.3 处理客户反馈的问题**（按需） · [`maintain-project`](skills/maintain-project/README.md#自然语言提示词)

```text
使用 `maintain-project`，修复这个问题：<客户原话或现象>。
先读 Raw/ 里相关的来件，复现问题并找到原因，再列出共用这段代码的其他地方。
修复后验证新旧功能，把记录写到 docs/verification/。
已经交付的文件不要覆盖。先不要发布。
```

**4.4 修改或新增功能**（按需） · [`maintain-project`](skills/maintain-project/README.md#自然语言提示词)

```text
使用 `maintain-project`，我想把 <现有行为> 改成 <期望行为>。
先告诉我会影响哪里、有哪些需要我决定的取舍，再动手修改。
同步更新相关文档和验收用例，只改这次要求的部分。
```

**4.5 改动后重新验收**（按需） · [`project-evals`](skills/project-evals/README.md#自然语言提示词)

```text
使用 `project-evals`，刚完成的改动是 <改动内容>。
找出受影响的用例，沿用原来的用例编号，更新需要调整的部分并重新执行。
没受影响、输入也没变的结果可以沿用，过期的标出来。
预期结果只能依据需求变更来改，不能为了通过而改。
```

**4.6 删除、批量修改、发送或发布**（按需） · [`maintain-project`](skills/maintain-project/README.md#自然语言提示词)

```text
使用 `maintain-project`，准备 <删除 / 批量修改 / 发送 / 发布> <对象>。
先查业务约定，列出受影响的具体对象和数量，做好备份，写出可以直接运行的恢复命令。
全部准备好后停下来，等我确认再执行。
```

### 一次说完跨几个步骤的事

**从零做到第一个功能**

```text
使用 `build-fde-project`，根据 Raw/ 里的资料新建产品工程 <工程目录名>，
一句话定位是 <定位>。
按顺序完成需求整理、PRD、总规格、功能拆分和技术选型，再实现第一个功能并通过验收。
每份文档要确认时停下来，把需要我决定的事集中列出来。
第一个功能验收通过就停。
```

**需求变了**

```text
客户要求变更：<变更内容>。来件在 <位置>。
先判断影响到哪一层：产品范围或验收、多个功能共用的规则、单个功能，还是只有实现方式，
告诉我要改哪些文档、功能和验收用例。
我确认后，从上往下更新：范围用 `product-prd`，共用规则用 `product-spec`，
单个功能用 `feature-spec-planning`，代码用 `maintain-project`。
沿用原来的编号，没受影响的内容不要改。
```

**接手同事没做完的工作**

```text
我接手了 <同事没做完的工作>，交接说明在 <位置>。
先查一下本机有没有相关的旧会话，有就用 `read-session-context` 读；
没有就直说，改用交接说明、代码和 Raw/ 里的资料。
交接说明里写的进度和结论不要直接采用，自己运行测试核对，再和最新的客户来件比对。
逐条列出“说明怎么写、实际是什么”，然后用 `maintain-project` 把剩下的做完。
```

### 自己写提示词时

照这个顺序说清五件事，大多数情况就够了：

```text
使用 `<skill 名称>`，<要做什么>。
资料在 <位置>，结果放到 <位置>。
<哪些内容不能动>。
<哪些事要先问我>。
做到 <哪一步> 就停。
```

## 27 个 skill

点名字看详细说明：什么时候用、怎么用、会得到什么、有什么限制。

**入口与接续**

| Skill | 用途 |
|---|---|
| [fde-workflow](skills/fde-workflow/README.md) | 总入口：判断在哪一步、下一步用什么 |
| [read-session-context](skills/read-session-context/README.md) | 读旧会话，接着之前的工作做 |

**Step 1：弄清问题**

| Skill | 用途 |
|---|---|
| [build-fde-project](skills/build-fde-project/README.md) | 新项目起点：建目录和工程骨架 |
| [prepare-requirement-materials](skills/prepare-requirement-materials/README.md) | 建好放客户原件的目录 |
| [normalize-project-requirements](skills/normalize-project-requirements/README.md) | 把客户给的资料整理成能查出处的依据 |
| [understand-business](skills/understand-business/README.md) | 业务说不清时，逐个追问，写成理解稿 |
| [understand-existing-system](skills/understand-existing-system/README.md) | 看懂一套已有系统 |
| [review-project-requirements](skills/review-project-requirements/README.md) | 痛点、功能、效果三列看板，自己检查用 |
| [playground](skills/playground/README.md) | 做一个可以边调边看的网页 |
| [build-frontend-prototype](skills/build-frontend-prototype/README.md) | 给客户点着试的原型 |

**Step 2：写开发依据**

| Skill | 用途 |
|---|---|
| [product-prd](skills/product-prd/README.md) | 产品需求文档 |
| [product-spec](skills/product-spec/README.md) | 多个功能共用的对象、状态和规则 |
| [feature-spec-planning](skills/feature-spec-planning/README.md) | 拆功能，写规格、计划和任务 |
| [select-rag-architecture](skills/select-rag-architecture/README.md) | 选知识检索方案 |
| [select-agent-architecture](skills/select-agent-architecture/README.md) | 选 Agent 的执行方案 |

**Step 3：开发与验证**

| Skill | 用途 |
|---|---|
| [project-evals](skills/project-evals/README.md) | 把验收标准变成检查，执行并记录 |
| [maintain-project](skills/maintain-project/README.md) | 改已有项目：功能、缺陷、反馈、数据操作、发布 |
| [classify-project-data](skills/classify-project-data/README.md) | 和你一起给业务数据分类 |
| [prepare-business-data](skills/prepare-business-data/README.md) | 选解析、清洗、抽取的方案 |
| [docling](skills/docling/README.md) | 把多种文档转成 Markdown 或 JSON |
| [mineru](skills/mineru/README.md) | 读长文档和扫描件，并给出处 |
| [paddleocr-doc-parsing](skills/paddleocr-doc-parsing/README.md) | 在线解析复杂版面，**会上传文件** |
| [langextract-usage](skills/langextract-usage/README.md) | 用大模型从文字里抽取信息 |
| [build-ontology](skills/build-ontology/README.md) | 建立业务概念的统一说明（本体） |
| [explore-ontology](skills/explore-ontology/README.md) | 查看本体，只读 |
| [evolve-ontology](skills/evolve-ontology/README.md) | 用真实任务改进本体 |

**Step 4：交付**

| Skill | 用途 |
|---|---|
| [deliver-project](skills/deliver-project/README.md) | 整理成别人能接手的材料 |

交付前的整体验收用 `project-evals`，交付后的反馈用 `maintain-project`。

## 项目会变成什么样

```text
<工作区>/                      在这里启动 Agent
├── AGENTS.md                  项目规则，两个平台共用
├── CLAUDE.md                  只有一行 @AGENTS.md
├── .agents/  .claude/         安装好的 skills
├── Raw/                       客户原件，只读
└── <产品工程>/
    ├── docs/
    │   ├── 01_…  02_…  03_…  04_…   需求资料 → 看板 → 原型设计 → 原型
    │   ├── PRD.md
    │   ├── specs/                   总规格、功能清单、每个功能的三份文档
    │   ├── architecture/
    │   ├── verification/            验证记录
    │   └── delivery/                交付材料
    ├── evals/                       验收用例
    └── <源码>
```

目录按需生成，不会一开始就建一堆空文件夹。已有项目沿用原来的结构，不强行改成这样。

编号从头连到尾：需求 `REQ-001` → 共用规则 `PSC-001` → 功能 `F001` → 验收 `AC-F001-001` → 任务 `T001` → 检查结果。从任何一项都能往回查到客户的需求。

完整约定见 [conventions.md](skills/fde-workflow/references/conventions.md)。

## 始终遵守的规则

**下面这些事，每次执行前都会单独问你**，即使你已经要求过：

- 生产发布
- 对外发送消息或文件
- 删除数据、批量改写数据
- 付费调用
- 写入外部系统

问之前，它会先做完不影响别人的准备：查业务约定、列出受影响的对象、备份。

其他规则：

- **客户原件不改。** `Raw/` 只读。
- **已交付的文件不覆盖。** 新结果另存一份。
- **客户已有的脚本和配置不直接改。** 先给方案。
- **“按合理默认来”有边界。** 只在原任务范围内选默认，不代表可以加功能。
- **不在真实数据上试。** 误动了会恢复并告诉你。
- **没验证就写没验证。** 编译通过、页面能打开，不算验收通过。
- **不编造。** 没有依据的指标、日期、客户意见，一律写“待确认”。

这些规则由 Agent 遵守，不是系统级的强制拦截。重要操作仍要保留平台自己的权限确认，不要全部放行。

## 安装说明

### 常用命令

```bash
python3 scripts/install_skills.py <工作区>                      # 两个平台都装
python3 scripts/install_skills.py <工作区> --platform claude    # 只装 Claude Code
python3 scripts/install_skills.py <工作区> --platform codex     # 只装 Codex
python3 scripts/install_skills.py <工作区> --dry-run            # 只看会做什么，不写入
python3 scripts/install_skills.py <工作区> --check              # 检查是不是最新
python3 scripts/install_skills.py <工作区> --update             # 更新到当前版本
```

| 参数 | 作用 |
|---|---|
| `--skills a,b` | 只装其中几个，用逗号分开 |
| `--mode copy` | 两个平台各放一份，不用链接 |
| `--no-rules` | 不写 `AGENTS.md` 和 `CLAUDE.md` |
| `--scope user` | 装到用户目录，所有项目可见；不用写工作区路径 |

### 会改动哪些文件

- `skills/` 和 `vendor/` 装到 `.agents/`（Codex）或 `.claude/`（Claude Code）。两个平台都装时，`.claude/` 里是指向 `.agents/` 的链接，没有链接权限时自动改为复制。
- 在工作区 `AGENTS.md` 写入一段“什么情况用哪个 skill”。这段夹在 `fde-routing:begin` 和 `fde-routing:end` 两行标记之间，标记外的内容不动。不要手工改标记之间的文字，下次安装会覆盖。
- 装 Claude Code 时，确保 `CLAUDE.md` 里有一行 `@AGENTS.md`。
- 不属于本包的 skill 不会动。

已装的 skill 和本包不一样时，安装会停下来列出冲突，不直接覆盖。`--update` 会替换，**你在里面的改动也会一起被覆盖**。

### 为什么建议装在工作区，不装在用户目录

装的 skill 很多时，平台可能只显示名字、不显示说明，自动匹配会失灵。试用中，skill 能稳定被用到，主要靠写进工作区 `AGENTS.md` 的那段规则。`--scope user` 不写这段规则，所以不如装在工作区可靠。

## 可选功能

不装也能正常使用核心流程。

| 功能 | 需要什么 | 说明 |
|---|---|---|
| 本体的三个 skill | 接入 `evo-semantic` 服务 | [INSTALL.md](vendor/evoontology/INSTALL.md)。只用 Python 标准库，不联网 |
| 文档解析 | 另装 Docling、MinerU 或 PaddleOCR | 各自的 README。本包只有使用说明，不带程序和模型 |
| 大模型抽取 | 另装 LangExtract，准备模型或密钥 | [说明](skills/langextract-usage/README.md) |
| 结束前自动检查 | 配置 Hook | [project-integration.md](skills/maintain-project/references/project-integration.md) |
| 读 Codex 旧会话 | 能运行 `codex` 命令 | [说明](skills/read-session-context/README.md) |
| 证据格式检查 | `pip install jsonschema` | 只有 `prepare-business-data` 的一个脚本用到 |

密钥和令牌由你自己设成环境变量，不要发到对话里。

## 实测情况与已知限制

各 skill 的脚本基本都有自动测试，只有两个生成看板的脚本没有。更重要的是 Agent 拿到真实任务时会不会照做，所以另外用 16 个用例跑了试用。

### 哪些部分测过（截至 2026-12-16）

| 部分 | 状态 |
|---|---|
| 修改已有系统（路径 D、E） | 测得最多，10 个用例。两个平台多数通过，其余部分通过。明细见 [maintain-project](skills/maintain-project/README.md#限制与实测情况) |
| 弄清业务、评估资料（路径 B） | 2 个用例。Claude Code 通过（其中一个是修订后才通过），Codex 部分通过 |
| 只给建议（路径 A） | 1 个用例。Claude Code 通过，Codex 部分通过 |
| 接着旧会话做 | 1 个用例。Claude Code 通过但有偏差；Codex 因测试环境读不到历史而受阻 |
| 新项目从 PRD 到验收（路径 C） | 1 个用例。Claude Code 修订后通过；Codex 停在 PRD 草稿，修订后没有复测 |
| 交付（路径 F） | 1 个用例。Claude Code 首次不通过，修订后通过；Codex 部分通过，修订后没有复测 |
| 原型、看板、技术选型、文档解析、本体 | 没有单独测过 |

试用方式也有局限：Claude Code 用的是无头模式加代答，Codex 用的是子代理，都还没有真人交互的记录。部分用例在试用后用来改过规则，所以再次通过的说服力有限。

### 已知限制

- 规则变化后，其他功能规格里的旧说法可能没跟着更新，改完最好搜一遍。
- 新项目写的文档偏多，小工具也会写出几十 KB。
- 页面改动还没有在真实浏览器里验证过。
- 没有现成的 AI 回答质量评测集和评分模板。
- 流程停在交付，没有跟踪上线后使用情况和业务效果的工具。

## 常见问题

**Agent 没有用这些 skill，怎么办？**
先确认是在**工作区目录**启动的，并且 `AGENTS.md` 里有 `fde-routing` 那一段。还不行就直接点名：Codex 写 `$名称`，Claude Code 写 `/名称`。

**已有项目能用吗？**
能。装在项目的上一层或项目根目录都可以，直接说要改什么。它会沿用现有结构，不会要求先补齐 PRD。

**一定要从头走到尾吗？**
不用。大多数时候只用到一两个 skill。

**两个平台可以混着用吗？**
可以。规则只有 `AGENTS.md` 一份，skills 也是同一份，还可以在一个平台里读另一个平台的旧会话。

**Windows 上中文变成乱码？**
用 `--file` 传 JSON 文件，不要用 PowerShell 管道。脚本发现乱码会拒绝并提示。

**`.fde/` 目录是什么？**
运行过程的临时记录，已写进 `.gitignore`。正式的验证结果在 `docs/verification/`。

**只想删掉一个平台的安装，要注意什么？**
两个平台都装时，`.claude/` 里是链接。只移除链接本身，不要进到链接里删文件，否则 `.agents/` 里的原文件会一起没了。

**文档里的数据会被传出去吗？**
本包自己的脚本不会把内容传到外网。Agent 会按平台的方式处理它读到的内容；`paddleocr-doc-parsing`、MinerU 的 `--remote`、云端大模型会上传文件，使用前会先征得你的同意。

## 维护本包

```text
├── README.md               本文件
├── skills/                 每个 skill 一个目录
│   └── <名称>/
│       ├── SKILL.md        给 Agent 执行，以它为准
│       ├── README.md       给人看
│       └── references/ scripts/ assets/   按需
├── vendor/                 skills 用到的本地资料和服务
└── scripts/                安装与测试
```

运行测试：

```bash
python3 scripts/run_tests.py                  # 全部
python3 scripts/run_tests.py product-prd      # 只测一个 skill
python3 scripts/run_tests.py installer        # 只测安装脚本和 README 提示词
```

修改时注意：

1. 通用的方法写进 skill；客户事实、业务规则、品牌和命名写进各项目自己的 `AGENTS.md`。
2. 改了 `SKILL.md`，同步改同目录的 `README.md`。这一步没有自动检查。
3. 本文件里带编号的提示词要和对应 skill 的 README 完全一致，改一处就要改另一处。测试会检查，不一致时会指出是哪一条、差在哪一行。
4. 改完运行测试，并记下改了什么、为什么。
5. 自动测试只证明脚本没坏。改了规则，还要在全新会话里用真实任务试，而且要用**没拿来调过规则的新任务**。
6. 来自上游的 skill 和 `emil-design-eng.md` 是中文译文，文件开头注明了来源。更新时先按固定版本核对上游原文，再改译文。`vendor/existing-system-methods/` 里的方法资料保留英文原文。

## 来源与许可

| 内容 | 来源 | 许可 |
|---|---|---|
| `skills/docling` | docling-project/docling | MIT |
| `skills/mineru` | opendatalab/MinerU | Apache-2.0 加附加条款（MinerU Open Source License） |
| `skills/paddleocr-doc-parsing` | PaddlePaddle/PaddleOCR | Apache-2.0 |
| `skills/langextract-usage` | google/langextract | Apache-2.0 |
| 三个本体 skill、`vendor/evoontology` | ruc-datalab/EvoOntology | MIT |
| `vendor/existing-system-methods` | Matt Pocock Skills、Superpowers、GitHub Spec Kit | MIT |
| `build-frontend-prototype/references/emil-design-eng.md` | 见同目录的 [provenance.md](skills/build-frontend-prototype/references/provenance.md) | MIT |

本版把上游 skill 的正文译成了中文（属于对原文件的修改），代码、命令和参数没有改动。各上游 skill 目录里的 `UPSTREAM-LICENSE` 是许可原文。四个解析与抽取 skill 的固定版本记在 [upstream-skills.json](skills/prepare-business-data/references/upstream-skills.json)，方法资料的版本记在 `vendor/existing-system-methods/SOURCES.json`。再分发或商用前请逐项看许可条件。尤其是 MinerU：用它对外提供在线服务时要注明使用了 MinerU，用户量或收入超过一定规模时要另外取得商业许可。
