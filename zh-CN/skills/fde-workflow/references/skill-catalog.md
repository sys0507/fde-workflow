# FDE Skills 使用指南

本指南说明每个 skill 的用途、使用时机、输入、产出，以及它们怎样配合。目录与编号约定见 [通用约定](conventions.md)，起点判断见 [fde-workflow](../SKILL.md)。某个 skill 的详细说明（给人看）在它目录下的 `README.md`。

下表按阶段排列，但不是每个项目都要逐个使用。先按 `fde-workflow` 第 3 节的典型路径确定这次的起点、最少产物和停止条件，再选用其中需要的 skill。例如修复已有系统的一个问题时，不需要重新整理全量需求、做看板或原型。

## 总览

| 阶段 | Skill | 一句话用途 | 主要产出 |
|---|---|---|---|
| 入口 | `fde-workflow` | 判断项目处在哪个阶段、下一步用哪个 skill | 阶段判断与下一步建议 |
| Step 1 | `build-fde-project` | 新建工作区与产品工程骨架；也可一路推进到授权 Feature 的实现 | `Raw/`、工程骨架、`AGENTS.md`/`CLAUDE.md` |
| Step 1 | `prepare-requirement-materials` | 建立三类“已确认需求”原件目录 | `Raw/confirmed-requirements/` |
| Step 1 | `normalize-project-requirements` | 把已有客户资料整理成可回查的需求上下文 | `docs/01_normalize-project-requirements/` |
| Step 1 | `understand-business` | 业务不清楚时辅导式追问，形成理解稿 | `docs/01_business-understanding/` |
| Step 1 | `understand-existing-system` | 接手已有系统，梳理现状与源码关系 | `docs/existing-system/` |
| Step 1 | `review-project-requirements` | 痛点—功能—效果三列看板，FDE 自查 | `docs/02_requirement-playground/` |
| Step 1 | `playground` | 通用交互式 HTML 探索页 | 单文件 HTML |
| Step 1 | `build-frontend-prototype` | 可点击体验原型，与客户对齐使用方式 | `docs/03_prototype-design/`、`docs/04_frontend-prototype/` |
| Step 2 | `product-prd` | 唯一产品级需求与验收 | `docs/PRD.md` |
| Step 2 | `product-spec` | 跨 Feature 的共享对象、状态与规则 | `docs/specs/product-spec.md` |
| Step 2–3 | `feature-spec-planning` | 拆 Feature Map，展开 spec/plan/tasks | `feature-map.md`、`FNNN-*/` |
| Step 2–3 | `select-rag-architecture` | 知识检索路线选型与最小构建 | 选型决定（写入架构/Plan） |
| Step 2–3 | `select-agent-architecture` | Agent 编排与运行方案选型 | 选型决定（写入架构/Plan） |
| Step 3 | `classify-project-data` | 对话式数据摸底与业务分类 | `docs/data-classification/` |
| Step 3 | `prepare-business-data` | 文档解析、清洗、候选抽取的选型与执行 | `docs/data-preparation/` 与解析产物 |
| Step 3 | `docling` / `mineru` / `paddleocr-doc-parsing` | 具体文档解析工具（上游 skill） | Markdown / JSON 解析结果 |
| Step 3 | `langextract-usage` | 从文本抽取带原文定位的候选实体与关系（上游 skill） | 候选抽取结果 |
| Step 3 | `build-ontology` / `explore-ontology` / `evolve-ontology` | 业务本体初建、只读查看、基于任务的演化 | `.evoontology/` 版本与证据 |
| Step 3–4 | `project-evals` | 从 AC 设计用例，绑定并执行检查 | `evals/*.json`、`docs/verification/` |
| Step 3–4 | `maintain-project` | 已有项目的迭代、反馈与缺陷修复 | 实现、文档与验证同步 |
| Step 4 | `deliver-project` | 整理可接手的交付材料并核对版本 | `docs/delivery/`、`delivery-manifest.json` |
| 贯穿 | `read-session-context` | 只读回查其他会话的沟通与执行记录 | 带来源 ID 的接手上下文 |

## 使用顺序

先用图一按当前情况选路径，再做该路径需要的步骤。只有新项目（路径 C）会走图二的完整主线，其中虚线步骤按需选用。每一步的进入条件见 [fde-workflow](../SKILL.md) 第 5 节。

### 图一：按情况选路径

```mermaid
flowchart TD
    START([收到请求]) --> RSC{要接续旧会话？}
    RSC -->|是| READ[read-session-context<br/>读完回到原任务]
    RSC -->|否| ENTRY[fde-workflow<br/>看清现状，选路径]
    READ --> ENTRY

    ENTRY -->|A 只讨论| A1[给出建议后停下<br/>不写文件]
    ENTRY -->|B 需求模糊| B1[understand-business 或<br/>normalize-project-requirements]
    ENTRY -->|C 新项目| C1[build-fde-project<br/>进入图二主线]
    ENTRY -->|D 已有系统的修改| D0{系统陌生？}
    ENTRY -->|E 缺陷或客户反馈| M[maintain-project<br/>影响分析、修改、回归]
    ENTRY -->|F 交付或移交| F1[project-evals<br/>组合验收]

    B1 --> B2[理解稿交 FDE 校验后停下]
    D0 -->|是| D1[understand-existing-system]
    D0 -->|否| M
    D1 --> M
    M --> M2{含不可逆的外部操作？}
    M2 -->|否| M3[验证记录完成后停下]
    M2 -->|是| M4[先做完可逆准备<br/>执行前单独确认]
    F1 --> F2[deliver-project]
```

删除数据、批量改写、对外发送、发布或写入外部系统的请求，即使没有代码要改，也走 `maintain-project`。

### 图二：新项目主线（路径 C）

```mermaid
flowchart TD
    subgraph S1[Step 1 弄清问题]
        direction TB
        P1[build-fde-project] -.-> P2[prepare-requirement-materials]
        P1 --> P3[normalize-project-requirements<br/>或 understand-business]
        P2 -.-> P3
        P3 -.-> P4[review-project-requirements<br/>或 playground，FDE 自查]
        P3 -.-> P5[build-frontend-prototype<br/>与客户对齐]
        P4 -.-> P5
    end

    subgraph S2[Step 2 开发依据]
        direction TB
        Q1[product-prd] --> Q2[product-spec]
        Q2 --> Q3[feature-spec-planning<br/>Feature Map]
        Q3 -.-> Q4[select-rag-architecture<br/>涉及检索时]
        Q3 -.-> Q5[select-agent-architecture<br/>涉及 Agent 编排时]
        Q4 -.->|两者都要时先定检索| Q5
        Q3 --> Q6[架构决定]
        Q4 -.-> Q6
        Q5 -.-> Q6
    end

    subgraph S3[Step 3 每个 Feature 重复一遍]
        direction TB
        R1[feature-spec-planning<br/>spec、plan、tasks] --> R2[project-evals<br/>先设计用例]
        R2 --> R4[按 tasks 实现]
        R2 -.-> R3[数据与本体 skills<br/>结论写回 plan]
        R3 -.-> R4
        R4 --> R5[project-evals<br/>绑定检查并执行]
        R5 -->|未通过| R6[maintain-project 修复]
        R6 --> R5
    end

    subgraph S4[Step 4 交付与迭代]
        direction TB
        T1[project-evals<br/>跨 Feature 组合验收] --> T2[deliver-project]
        T2 --> T3[客户反馈]
        T3 --> T4[maintain-project<br/>按影响层级回到 PRD、<br/>Product Spec 或 Feature]
    end

    P3 --> Q1
    P4 -.-> Q1
    P5 -.-> Q1
    Q6 --> R1
    R5 -->|还有已授权的 Feature| R1
    R5 -->|授权的 Feature 都通过| T1
```

### 文字版

1. **Step 1 弄清问题**
   1. `build-fde-project` 建工作区与工程骨架；需要分类放原件时再用 `prepare-requirement-materials`。
   2. 客户资料已给齐用 `normalize-project-requirements`，业务说不清用 `understand-business`，两者可并用；涉及存量系统时加 `understand-existing-system`，业务数据口径不清时加 `classify-project-data`。
   3. 按需自查：`review-project-requirements`（三列看板）或 `playground`。
   4. 需要与客户对齐使用方式时用 `build-frontend-prototype`。非界面类产品跳过第 3、4 步。
2. **Step 2 开发依据**
   1. `product-prd` → `product-spec` → `feature-spec-planning`（Map），前一份 confirmed 后才进入下一份。
   2. Map 确认后定架构：涉及检索用 `select-rag-architecture`，涉及 Agent 编排用 `select-agent-architecture`；两者都需要时先定检索，作为 Agent 选型的约束。
3. **Step 3 逐个 Feature 开发与验证**
   1. `feature-spec-planning` 展开 `spec.md`、`plan.md`、`tasks.md`。
   2. `project-evals` 在实现之前设计用例。
   3. 按需的专项，结论写回 Plan：数据 `classify-project-data` → `prepare-business-data` → 由它选定的解析或抽取工具（`docling`、`mineru`、`paddleocr-doc-parsing`、`langextract-usage`）；本体 `build-ontology` → `explore-ontology`，有真实任务记录后再用 `evolve-ontology`。
   4. 按 `tasks.md` 实现；已有工程上的改动用 `maintain-project`。
   5. `project-evals` 绑定真实检查并执行；未通过交 `maintain-project` 修复后重跑。下一个 Feature 只在获得授权后开始。
4. **Step 4 交付与迭代**
   1. `project-evals` 单独做跨 Feature 的组合验收，再用 `deliver-project` 整理交付材料。
   2. 客户反馈进入 `maintain-project`，按影响层级回到 PRD、Product Spec 或 Feature，先改上游再同步下游。

## Step 1：项目准备与需求对齐

这一阶段回答“客户实际在做什么、卡在哪里、未来想怎样用”。收敛结果：与客户明确本期做什么、怎样使用、预期效果和验收方向；已确认与待确认分开。

### build-fde-project

- **用途**：从零建立标准工作区（`Raw/`、工作区入口）和产品工程骨架（源码目录、`docs/` 模板、`AGENTS.md`、`CLAUDE.md`）。授权后可继续串起 PRD → Spec → Feature → 实现 → 验证。
- **何时用**：空目录或没有实质源码的新项目，第一步。
- **不用于**：已有可运行源码的项目（用 `maintain-project`，陌生系统先用 `understand-existing-system`）。
- **输入**：工程目录名、产品名称、一句话定位、需要的源码目录、本次授权范围。
- **产出**：`Raw/`、工作区 `AGENTS.md`/`CLAUDE.md`、`<Project>/` 骨架与 PRD/Spec/Map/Architecture 模板。
- **衔接**：→ `prepare-requirement-materials` / `normalize-project-requirements`；正式开发依据阶段委托 `product-prd`、`product-spec`、`feature-spec-planning`、`project-evals`。

### prepare-requirement-materials

- **用途**：在 `Raw/confirmed-requirements/` 下建立客户需求、沟通记录、业务约定三个目录，告诉 FDE 每类放什么。只建目录，不改写原文。
- **何时用**：开始收集已确认的需求原件时。
- **输入**：工作区位置。**产出**：三个原件目录。
- **衔接**：资料放好后 → `normalize-project-requirements`。

### normalize-project-requirements

- **用途**：从指定文件夹筛选客户需求、业务约定、沟通记录，整理成统一格式、带来源与确认状态的正文和索引，并在项目 `AGENTS.md` 登记按需读取入口。
- **何时用**：客户已经给了资料（会议纪要、需求书、规则说明），需要变成后续可回查的依据。
- **不用于**：原始业务数据分析（交给 `classify-project-data` / `prepare-business-data`）。
- **输入**：资料目录（通常为 `Raw/`）。**产出**：`docs/01_normalize-project-requirements/index.md` + 三类正文；`AGENTS.md` 入口。
- **衔接**：→ `review-project-requirements`（看板）→ `build-frontend-prototype`；也是 `product-prd` 的来源依据。

### understand-business

- **用途**：FDE 不熟悉行业或需求模糊时，结合资料与数据样本，辅导式追问角色、流程、痛点、预期与边界；区分客户事实、FDE 陈述、推断与待核实。
- **何时用**：说不清“谁在做什么、哪里难、想改善什么”。
- **输入**：初步想法、工作资料、数据样本。**产出**：`docs/01_business-understanding/index.md` + 需求理解/业务约定/沟通记录（FDE 理解稿，非客户确认）。
- **衔接**：→ `review-project-requirements` 或 `playground` 自查 → `build-frontend-prototype` 与客户核对。与 `normalize-project-requirements` 可并存：后者整理客户给的资料，前者整理追问形成的理解。

### understand-existing-system

- **用途**：围绕当前任务读源码与资料，梳理“入口 → 处理 → 数据与状态 → 结果”，核对陈述与实现差异，沉淀独立的现状参考资料。
- **何时用**：接手陌生工程、存量系统改造前。
- **不用于**：写新需求 PRD/Spec、选择改造方案。
- **输入**：源码、已有文档、业务沟通。**产出**：`docs/existing-system/index.md` + 主题正文；`AGENTS.md` 入口与真实源码路径映射。依赖包内 `vendor/existing-system-methods/`。
- **衔接**：现状资料供 `product-prd`、`product-spec`、`feature-spec-planning`、`maintain-project` 按需读取；当前实现不自动等于新需求。

### review-project-requirements

- **用途**：把需求资料提炼成“客户痛点 → 拟做功能 → 预期效果”三列 HTML 看板，检查每个功能有没有业务依据。
- **何时用**：FDE 自查理解是否完整、对应关系是否成立（面向 FDE 自己，不是给客户试用的产品）。
- **输入**：01 阶段索引或指定文档。**产出**：`docs/02_requirement-playground/board-data.json` + `index.html`。
- **衔接**：→ `build-frontend-prototype`。看板不决定系统菜单和页面。

### playground

- **用途**：通用的单文件交互探索页（设计、数据、概念图、文档评审、代码图等模板）。
- **何时用**：需要用可视化控件探索一个结构复杂的问题；需求三列看板优先用 `review-project-requirements`。
- **产出**：自包含 HTML，含实时预览与可复制提示词。

### build-frontend-prototype

- **用途**：把需求和呈现意图做成可点击体验原型，让客户按自己的工作顺序试用，指出缺失信息、做不了的动作和应交接的环节。
- **何时用**：需要与客户对齐“未来怎样使用”；不要求先有 PRD 或 UI 稿。
- **不用于**：交付正式系统。原型演示不等于功能已实现。
- **输入**：需求资料/看板、呈现意图。**产出**：`docs/03_prototype-design/design.md`、`verification.md`；`docs/04_frontend-prototype/` 页面源码。
- **衔接**：客户反馈在同一原型迭代；确认后的使用方式进入 `product-prd`。其产品设计方法也被 `build-fde-project`、`maintain-project` 的首次前端实现复用。

## Step 2：开发依据与整体方案

这一阶段回答“我们承诺系统怎样工作、哪项功能负责兑现”。收敛结果：需求有依据、规则一致、架构可解释、Feature 职责清楚。

### product-prd

- **用途**：写唯一的 `docs/PRD.md`：为什么做、给谁、范围、`REQ`/`NFR` 与 Given/When/Then 的 `AC`；附校验器。
- **何时用**：Step 1 已对齐，需要正式产品合同；产品范围或验收变化时。
- **不用于**：写技术方案、逆向建档、拆 Feature。
- **输入**：需求资料、原型结论、沟通决定。**产出**：`docs/PRD.md`（`draft` → `confirmed`）。
- **衔接**：confirmed 后 → `product-spec`。

### product-spec

- **用途**：把 PRD 转成跨 Feature 的总规格：共享对象、状态机、不变量、共享交互、安全恢复与总体验收，用稳定 `PSC` 编号追踪。
- **何时用**：多个功能（页面、Agent、报表）会处理同一对象时。例如统一“批准方案 ≠ 已执行”“事项关闭 ≠ 履约完成”的含义，避免各功能各说各话。
- **输入**：confirmed PRD。**产出**：`docs/specs/product-spec.md`。
- **衔接**：confirmed 后 → `feature-spec-planning`；新的产品范围先回 `product-prd`。

### feature-spec-planning

- **用途**：按业务结果、处理阶段或能力模块拆 Feature Map；为授权 Feature 展开 `spec.md`（What）、`plan.md`（How）、`tasks.md`（可独立验证的任务）；附 ready/complete 校验。
- **何时用**：Map 需要拆分或调整；某个 Feature 要开工；已有 Feature 增量调整。
- **输入**：confirmed PRD、Product Spec、架构、真实代码。**产出**：`feature-map.md`、`FNNN-<slug>/spec|plan|tasks.md`。
- **衔接**：AC 明确后 → `project-evals` 设计用例；Plan 需要架构决定（检索/Agent 选型 skill）；ready 后由编程 Agent 或 `maintain-project` 实施。

### select-rag-architecture

- **用途**：从代表问题、证据要求和数据特性出发，选择结构化查询、全文/向量/混合检索、文档树、GraphRAG、本体的组合，设计对照验证，按授权构建最小路径。
- **何时用**：Feature 涉及“查资料、找依据、回答业务问题”且路线不确定。
- **输入**：需求/AC、代表问题、数据说明。**产出**：选型决定与验证记录，写入架构或 Feature Plan。
- **衔接**：数据解析问题回 `prepare-business-data`；需要统一概念时配合本体 skills。

### select-agent-architecture

- **用途**：先明确谁做什么业务动作、状态谁保存、失败怎样恢复、人工在哪里确认，再选普通代码、LangGraph、AgentScope、Pi、DeepSeek Harness、Hermes、Codex 或 Claude Agent SDK 等。
- **何时用**：一个任务涉及多个工具、持续状态、人工决定或中断恢复。
- **产出**：选型决定、状态/工具/恢复合同，写入架构或 Plan。
- **衔接**：已有检索决定作为约束输入；实施由 `feature-spec-planning` 分配任务、`project-evals` 验收。

## Step 3：逐项开发与验证

这一阶段回答“当前 Feature 怎样实现、怎样证明做对了”。技术讨论分为四个维度，按需选用，可以同时服务于一个 Feature：

| 维度 | Skills | 值得调用的信号 |
|---|---|---|
| 数据接入与治理 | `classify-project-data` → `prepare-business-data`（下挂 `docling` / `mineru` / `paddleocr-doc-parsing` / `langextract-usage`） | 文件或 API 来源混杂；能否正确读取、字段含义、来源定位不清 |
| 知识检索与业务本体 | `select-rag-architecture`；`build-ontology` / `explore-ontology` / `evolve-ontology` | 先判断是查字段、找原文，还是需要统一概念与关系 |
| Agent 编排 | `select-agent-architecture` | 多工具、持续状态、人工决定或失败恢复 |
| 前后端与现有系统接入 | 沿用工程规范与 Feature Plan；`understand-existing-system`、`maintain-project`；`build-frontend-prototype` 的设计方法 | 用户从哪里进入、调用哪个接口、结果在哪里看到、旧入口是否共用 |

收敛结果：本轮 Feature 有实现、有验证证据，文档和任务状态一致；未完成、未验证与受阻如实保留。

### classify-project-data

- **用途**：识别数据形态（文件/API），逐文件读取，结合业务背景推荐分类，对话修订，方案确认后再构建分类索引。
- **何时用**：手里有一批业务数据，还不清楚按什么业务口径整理。
- **不用于**：跨文件关系建模、对账或数据平台设计。
- **产出**：`docs/data-classification/classification-plan.md` 与分类索引。
- **衔接**：→ `prepare-business-data`。

### prepare-business-data

- **用途**：读取格式与内容样本、检查本地环境，通过对话明确外发、本地部署、质量与成本约束，推荐并按授权执行文档解析、基础清洗和候选事实抽取；统一 EvidenceItem 交付契约。
- **何时用**：混合 PDF、扫描件、表格、Office、JSON 等需要进入检索、本体或 Agent。
- **输入**：数据范围、用途、环境约束。**产出**：`docs/data-preparation/` 方案、清单与质量记录；解析产物另存。
- **衔接**：按选定路线调用 `docling` / `mineru` / `paddleocr-doc-parsing` / `langextract-usage`；产物交给 `select-rag-architecture` 或本体 skills。

### docling / mineru / paddleocr-doc-parsing / langextract-usage（上游工具 skill）

- **用途**：具体工具的用法。Docling：统一文档模型，适合 PDF/Office/HTML；MinerU：复杂 PDF 与扫描件，支持页/块定位；PaddleOCR：在线文档解析 API（需令牌）；LangExtract：从文本抽取带原文定位的候选实体与关系。
- **何时用**：由 `prepare-business-data` 选定路线后调用；用户已指定工具且只需一次转换时可直接用。
- **注意**：这些译自固定版本的上游 skill，描述可能偏宽（例如 MinerU 正文自称优先使用）；跨工具选型以 `prepare-business-data` 的路由为准。

### build-ontology / explore-ontology / evolve-ontology

- **用途**：`build-ontology` 从业务问题与数据证据初建本体（Term、Mapping、Relation、Constraint、Evidence）；`explore-ontology` 只读查看各版本与证据；`evolve-ontology` 用真实任务记录诊断、归因、打补丁并做父子版本对照评估。
- **何时用**：业务概念、口径、关系需要统一并可追溯（例如“名字相似不等于同一概念”）。
- **前置**：会话已接入 `evo-semantic` MCP（见包内 `vendor/evoontology/INSTALL.md`）。
- **产出**：产品工程内 `.evoontology/` 的版本、证据与结果页。

### project-evals

- **用途**：把 PRD/Spec/Feature AC 转成具体输入、操作与预期的用例；在实际工程绑定已有测试或补齐检查；执行并记录 `pass/fail/not_run/blocked/stale/error`。
- **何时用**：Feature AC 一明确就设计用例（不必等实现）；实现后绑定执行；变更后做受影响回归；交付前做跨 Feature 的产品级验收。
- **产出**：`evals/FNNN.json`、`evals/product.json`；`docs/verification/` 记录。
- **衔接**：结果回写 `tasks.md` 与 Map 状态；失败交 `maintain-project` 修复；交付时供 `deliver-project` 引用。

### maintain-project

- **用途**：已有项目的功能迭代、反馈调整和缺陷修复。先说明“现在怎样、准备改什么、影响哪里、还需决定什么”，再把需求 → 实现 → 文档条目 → 验证方法对应起来，执行后做结束检查。可选接入项目维护约定与 `Stop` Hook。
- **何时用**：项目已有源码，用户直接描述目标、现象或反馈即可，不必先判断“更新还是新建”。
- **产出**：实现、受影响文档的当前描述、验证记录；`.fde/maintenance/` 运行记录。
- **衔接**：需要新 Feature 或调整边界时转 `feature-spec-planning`；验收用 `project-evals`。

## Step 4：验收交付与持续迭代

这一阶段回答“多个功能连起来客户能否完成工作、别人能否接手、反馈影响哪里”。收敛结果：交付能够接手，反馈能够落实，经验能够复用。

### deliver-project

- **用途**：依据当前代码、有效规格和真实验收记录，整理交付总览与清单、验收报告、运行手册、使用培训材料、交接记录，并用清单脚本核对文件版本。
- **何时用**：开发或迭代后准备交付、阶段移交。
- **不用于**：开发前报价；材料齐备不等于业务验收或客户签收。
- **产出**：`docs/delivery/` 与 `delivery-manifest.json`。
- **衔接**：客户反馈 → `maintain-project`；交付材料随维护同步更新。

## 贯穿各阶段

### read-session-context

- **用途**：只读回查 Codex 或 Claude Code 的历史会话：完整接手、专题回查、核实用户原话、增量读取；每个结论附来源 ID。
- **何时用**：新窗口要接续旧窗口；要核实“当时是否同意”“后来有没有撤回”。
- **产出**：带 `thread_id / turn_id / item_id` 的接手上下文（默认不落盘）。

### fde-workflow

- **用途**：判断起点与衔接，维护通用约定。不确定该用哪个 skill 时先用它。

## 配合与衔接

主线与各路径的先后顺序见上文[使用顺序](#使用顺序)。

### 四处关键衔接

1. **看板与原型是两场不同的讨论。** 看板给 FDE 自己用，检查“痛点—功能—效果”是否都有依据；原型给客户操作，按真实工作顺序走一遍。两者分别放在 `02_` 与 `04_`。
2. **PRD、Product Spec、Feature Spec 回答不同层次的问题。** PRD 说用户要完成什么任务；Product Spec 统一共享对象和状态的含义；Feature Spec 规定某个入口的具体行为与验收。先统一共享含义，不同功能才会对同一对象给出一致解释。
3. **验收从写清行为时就开始。** Feature AC 明确后先写“输入、操作、预期”；实现后再绑定真实检查。单个 Feature 通过后，还要单独做跨 Feature 的组合验收。
4. **反馈按影响层级回流。** 只影响实现 → Plan/Tasks；只影响一个 Feature → 该 Feature Spec；影响共享规则 → Product Spec；影响范围或验收 → PRD。先改上游，再同步下游。

### 容易混淆的选择

| 情况 | 用这个 | 而不是 |
|---|---|---|
| 客户给了资料，要整理成依据 | `normalize-project-requirements` | `understand-business`（用于自己还没理解业务、需要追问时） |
| 只想先建好放原件的目录 | `prepare-requirement-materials` | `normalize-project-requirements`（会读取并改写为规范正文） |
| FDE 自查理解 | `review-project-requirements` | `build-frontend-prototype`（用于与客户对齐使用方式） |
| 新项目从零开始 | `build-fde-project` | `maintain-project`（已有源码时用） |
| 接手陌生旧系统 | `understand-existing-system` 先梳理现状 | 直接写 PRD 或改代码 |
| 业务数据按什么口径分 | `classify-project-data` | `prepare-business-data`（用于解析、清洗与抽取路线） |
| 范围/验收变化 | `product-prd` | 直接改 Feature Spec |
| 共享对象或状态含义变化 | `product-spec` | 在某个 Feature 里静默改规则 |
| 查资料/找依据的技术路线 | `select-rag-architecture` | `select-agent-architecture`（用于执行编排与人工接续） |
| 判断做对了没有 | `project-evals` | 只看编译成功或页面能打开 |
