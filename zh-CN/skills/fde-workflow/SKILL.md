---
name: fde-workflow
description: 用户问下一步做什么、处在哪个阶段、该用哪个 skill，或要开始、接手、修改、交付一个 FDE 项目时，先调用本 skill，再去找资料或动手。按项目现状选出起点 skill，写明最少产物、停止条件和进入下一步的条件。
---

# FDE 工作流总入口

这套工作流把一句客户需求变成可交付、可验证、可接手的项目。整条链要能随时回答四个问题：

1. **客户实际在做什么？** —— 角色、流程、卡点和依据（Step 1）
2. **我们承诺系统会怎样工作？** —— 产品范围、共享规则与验收（Step 2）
3. **哪一项功能负责兑现这个承诺？** —— Feature 边界、规格与任务（Step 2–3）
4. **用什么证据证明它做到了？** —— 用例、真实检查与交付记录（Step 3–4）

本 skill 只负责判断起点与衔接：读当前情况 → 判断请求类型与授权 → 选一条典型路径 → 交给对应 skill。具体工作由对应 skill 完成。各 skill 是按需选用的工具，不是每个项目都要逐个走完的清单；每次只做当前处境需要的最少工作。

开始前读取 [通用约定](references/conventions.md)（平台适配、目录布局、编号链、状态、原则）。需要每个 skill 的详细用途、输入、产出与衔接时读取 [Skills 使用指南](references/skill-catalog.md)。

## 1. 先看清项目现状

只读检查，不要求用户先回答问卷：

- 工作区根与产品工程在哪里；有没有 `AGENTS.md`、`Raw/`、`docs/`、源码和 `evals/`。
- 已有哪些阶段产物及其状态：需求索引、看板、原型、`PRD.md`、`product-spec.md`、`feature-map.md`、Feature 三件套、`docs/verification/`、`docs/delivery/`。
- 产品形态：有没有面向用户的界面，还是命令行、批处理、数据管线、服务接口或科研工作流。
- 有没有可接续的旧会话（用户提到另一个窗口、昨天、之前的讨论时）。

用 `ls`/`dir` 先列顶层目录并排除 `.claude/`、`.agents/` 等已安装的 skills；不要对工作区根做 `Glob *`、`**/*`（会被 skills 文件淹没并截断，也看不到空目录），判断目录是否存在同样用 `ls`/`dir`。搜索结果被截断时不下“没有资料”“没有源码”的结论。区分“已读”和“仅见文件名”：只对实际读过的文件下状态结论，只见文件名的写成“未读”。

用两三句话复述：现在处在哪种情况、已经具备什么、这次要做什么。只有会改变路线的缺口才提问。

## 2. 判断请求类型与授权

| 用户的说法 | 处理方式 |
|---|---|
| 只问怎么做、在哪个阶段、该用哪个 skill | 给出判断和建议后停下；不写文件、不改代码 |
| 要接着之前的工作（“接着做”“另一个窗口”“昨天的会话”） | 先用 `read-session-context` 读旧会话，再回到原任务对应的 skill；读不到时如实说明并请用户补充，不自选任务 |
| 明确要求做某件事（“帮我把这些资料整理一下”“修复这个问题并验证”） | 视为对该范围的授权，直接转入对应 skill 执行，不再要求确认 |
| 已授权，但缺少会改变业务结果、范围或成本的决定 | 只就这一项提问并给出推荐；不依赖该决定的部分继续推进 |
| 要求中包含不可逆的外部操作（生产发布、对外发送消息或文件、删除数据、付费调用、写入外部系统） | 即使用户在同一句话里已经要求，也在执行前单独确认一次：列出将要执行的内容、已知的业务影响、具体的回滚或恢复步骤（对外发送写明发出后无法撤回），等用户明确同意后再执行。确认前把可逆的部分做完（读业务约定、试运行列出受影响对象、备份、测试、预发布验证），不因这一步停下全部工作；详见 `maintain-project` 第 5 步 |
| 超出本次授权的下一步 | 完成本轮后说明建议的下一步，不自动执行 |

用户已经说清的目标、约束和授权直接沿用，不重复确认，不要求特定口令。用户回答“按合理默认来”时，只授权在原任务范围内选默认，不授权新增功能、改变客户可见的输出、覆盖已交付的文件或修改客户已有的工具、脚本、配置；用户已说“先别做”时，只列出可做的准备供选择。唯一的例外是上表中的不可逆外部操作：它们总在执行前单独确认，确认只对这一次执行有效。

## 3. 典型路径：起点、最少产物与停止条件

先判断本次属于哪条路径。只产出该路径需要的东西，达到停止条件就停下并汇报。

| 路径 | 起点 | 最少产物 | 停止条件 | 不需要做 |
|---|---|---|---|---|
| A. 只讨论、尚未授权开发 | 本 skill；必要时以相关 skill 的“只讨论”方式读资料 | 对话中的判断、建议与待决定事项 | 建议已给出，等待用户决定 | 落盘文件、修改代码、生成看板或原型 |
| B. 需求模糊，先弄清问题 | 客户资料已确认用 `normalize-project-requirements`；需要追问理解用 `understand-business` | 01 索引与有来源的理解稿；客户陈述、FDE 推断、待确认事项分开；下一次值得问客户的问题 | 能解释角色、工作、困难与预期，未知项已标注，交 FDE 校验 | 自动做看板、原型、PRD 或技术方案 |
| C. 新项目，从零到第一个 Feature | `build-fde-project` | 工程骨架；confirmed 的 PRD、Product Spec、Feature Map；该 Feature 三件套与用例；实现与验证记录 | 授权的 Feature 有 `pass` 证据并通过 `--require-complete` | 自动开始下一个 Feature；需要与客户对齐使用方式时才做看板和原型 |
| D. 已有系统的局部修改或新增行为 | 陌生系统先 `understand-existing-system`（只梳理本次相关的入口、接口和共用调用方）；然后 `maintain-project` | 影响分析（对话中）；代码修改；受影响的已有文档条目；新行为验证与共用旧路径的针对性回归 | 新旧路径的验证结果已记录在项目验证记录中；需要发布时，停在发布前的单独确认 | 重做全量需求整理、看板、原型或补建整条文档链；只有改动触及产品范围或共享规则时才回到 PRD / Product Spec |
| E. 缺陷修复或客户反馈“结果不对” | `maintain-project` | 现象与复现依据；修复；原验收重新执行；验证记录 | 原有验收恢复通过，相关旧路径未受影响 | 预期行为不变时修改 PRD 或 Spec |
| F. 交付或移交 | `project-evals`（组合验收）→ `deliver-project` | `docs/delivery/` 与 `delivery-manifest.json` | 材料齐备、版本核对通过、未完成项如实披露 | 把材料齐备说成业务验收或客户签收 |

**判定为路径 D/E 后（已有系统的改动、缺陷修复、含发布或上线的请求），下一步先读取同级 `maintain-project/SKILL.md`，再动手**；不在只加载本 skill 的情况下直接改代码。

**路径 C 的顺序**：PRD → Product Spec → Feature Map → 架构决定（涉及检索或 Agent 编排时用对应选型 skill）→ 本 Feature 的 Plan/Tasks 与用例 → 实现与验证。PRD 阶段可以先做技术探索，用来判断可行性和成本，但探索结论在 Feature Map 确定后才写成架构决定；Plan/Tasks 必须以已确定的架构为依据。

**非界面类产品**（命令行工具、批处理、数据管线、服务接口、科研工作流）：除非确有面向用户的界面，否则跳过看板、可点击原型和界面验看；验收用真实命令、产物或调用结果，沿用已有命令行或作业系统的真实接口。

## 4. 按情况选择 skill（完整对照）

| 当前情况 | 先用 | 然后 | 本轮应留下 |
|---|---|---|---|
| 新项目，只有空目录和几份客户资料 | `build-fde-project`（建工作区与工程骨架） | `prepare-requirement-materials` → `normalize-project-requirements` | `Raw/`、工程骨架、需求资料索引 |
| 客户资料已齐，需要整理成可回查的依据 | `normalize-project-requirements` | 需要自查对应关系时 `review-project-requirements` | `docs/01_normalize-project-requirements/index.md` |
| 业务不熟或需求模糊，说不清谁在做什么 | `understand-business` | 需要自查时 `review-project-requirements` 或 `playground` | `docs/01_business-understanding/index.md` |
| 要接手一套陌生的已有系统 | `understand-existing-system` | 按本次目标转 `maintain-project` 或 `product-prd` | `docs/existing-system/index.md` |
| FDE 想自查痛点、功能和效果是否对应 | `review-project-requirements`（默认三列看板）；其他交互探索用 `playground` | 需要客户试用时 `build-frontend-prototype` | `docs/02_requirement-playground/` |
| 需要客户按工作流程试用、讨论产品形态 | `build-frontend-prototype` | 收到反馈后在同一原型迭代；确认后 `product-prd` | `docs/03_prototype-design/`、`docs/04_frontend-prototype/` |
| 需求已对齐，要写正式开发依据 | `product-prd` → `product-spec` | `feature-spec-planning`（Map） | `docs/PRD.md`、`docs/specs/product-spec.md` |
| 要确定整体技术方案 | 讨论真实约束；涉及检索用 `select-rag-architecture`，涉及 Agent 编排用 `select-agent-architecture` | `feature-spec-planning`（Plan） | `docs/architecture/architecture.md` |
| 要拆 Feature 或展开某个 Feature | `feature-spec-planning` | `project-evals`（设计用例） | `feature-map.md`、`FNNN-*/spec.md`、`plan.md`、`tasks.md` |
| Feature 涉及杂乱数据、文件解析或抽取 | `classify-project-data` → `prepare-business-data`（按需调用 `docling`、`mineru`、`paddleocr-doc-parsing`、`langextract-usage`） | 结论写回该 Feature 的 Plan | `docs/data-classification/`、`docs/data-preparation/` |
| Feature 需要业务本体或语义层 | `build-ontology` → `explore-ontology`；有真实任务记录后 `evolve-ontology` | 结论写回 Plan 与架构 | 本体版本与证据 |
| 上一个功能做完，接着做下一个 | `feature-spec-planning`（展开三件套）→ `project-evals`（写用例） | 开工前校验通过后用 `maintain-project` 实现 | 三件套、用例、代码与验证记录 |
| 按任务实现某个已 ready 的 Feature | 编程 Agent 按 `tasks.md` 实现；已有工程的改动用 `maintain-project` | `project-evals`（绑定并执行检查） | 代码、更新后的任务状态、验证记录 |
| 想知道做对没有 / 要做回归 | `project-evals` | 失败时 `maintain-project`（修复） | `evals/*.json`、`docs/verification/` |
| 本轮功能完成，准备交付或移交 | `project-evals`（组合验收）→ `deliver-project` | 等待客户使用与反馈 | `docs/delivery/` 与 `delivery-manifest.json` |
| 客户反馈“这里不对”或提出新需求 | `maintain-project`（先做影响分析） | 按影响回到 Feature Spec、Product Spec 或 PRD | 本轮改动范围、文档落点与验证 |
| 新窗口要接续旧窗口的工作，或核实某个决定 | `read-session-context` | 回到原任务对应的 skill | 带来源 ID 的接手上下文 |

同一轮可以组合多个 skill，但每次只推进用户授权的范围。

## 5. 进入下一步的条件

| 从 → 到 | 条件 |
|---|---|
| Step 1 → Step 2 | 本期做什么、怎样使用、预期效果和验收方向已与客户明确；已确认与待确认分开保存。原型演示不等于功能已交付。 |
| PRD → Product Spec | PRD 为 `confirmed`，校验器通过，无阻塞型开放问题；PRD 为 `draft` 或有阻塞问题时，由 `product-prd` 关闭问题并确认。 |
| Product Spec → Feature Map | 总规格为 `confirmed`；跨功能对象、状态和规则已统一。 |
| Map → Feature Plan/Tasks | Map 已确认；架构决定足以指导该 Feature 的实现。 |
| 三件套 → 实现 | 本 Feature 通过 `--require-ready` 校验，验收用例已设计。 |
| 实现 → Feature 完成 | 必需用例有有效 `pass` 证据；Task 与 Map 状态按证据更新，通过 `--require-complete`。 |
| Feature 完成 → 交付 | 跨 Feature 的产品级验收已单独执行；未通过、未运行、受阻项如实列出。 |

这些条件适用于走完整文档链的项目（路径 C、F）。路径 D、E 沿用项目已有的需求和验收依据，不为满足条件补建文档链。条件不满足时，说明缺什么、由哪个 skill 补齐，不跳过。

## 6. 反馈与回流

收到新信息时先判断影响层级，再回到对应位置：只影响实现 → Plan/Tasks；只影响单个 Feature 的行为 → Feature Spec；影响共享对象或状态含义 → Product Spec；影响范围、优先级或验收 → PRD。先改上游并按授权确认，再同步受影响的下游，未受影响的约定保持不变。

## 7. 把经验沉淀为自己的资产

一个项目结束后，挑出反复有效的做法：说明适用场景、步骤、输入输出与边界，写入对应 skill 或新建 skill，经人工核对和真实任务试用后再复用。通用方法留在 skill，客户事实与专属规则留在项目资料，案例做法放在示例库而不写进 skill 正文。

## 交付

按第 2 节的请求类型收尾：

- **只讨论**：按四段给出建议，然后停下：①现在处在哪个阶段（依据哪些已读文件）；②还缺什么；③下一个 skill 及其进入条件；④需要用户决定或确认的事项，以及由谁确认。另用一句话单独写明“本轮最少产物与停止条件”：只讨论、不落盘，建议给出即停。它与③不是一回事，③写的是以后进入某个 skill 前要满足什么。
  - ③的次序：PRD 为 `draft` 或有阻塞问题时，下一个 skill 是 `product-prd`（关闭问题并确认），之后才是 `product-spec`、`feature-spec-planning`；不要把确认步骤指给 `normalize-project-requirements` 等其他 skill。
- **已授权执行**：直接转入对应 skill，按该路径的最少产物推进，达到停止条件后汇报做了什么、验证了什么、还剩什么，并说明建议的下一步（不自动执行）。请求中包含不可逆外部操作时，在执行它之前停下，按第 2 节单独确认。
