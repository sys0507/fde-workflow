# build-ontology：给业务概念建一份统一说明

> 这份说明给人看，由本工作流包编写。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 主要译自上游英文原文。

“本体”可以理解成一份机器能查的业务词典：有哪些概念、在数据里对应哪张表哪个字段、概念之间什么关系、使用时有什么条件、依据是什么。本 skill 从你的分析问题和真实数据出发，建出第一版。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 同一个词在不同系统里含义不同，Agent 总是查错口径 | 用本 skill |
| 还没有本体，想建第一版 | 用本 skill |
| 已经有一版，想看看 | `explore-ontology` |
| 已经有一版，想改进 | `evolve-ontology` |
| 只是要选检索方案 | `select-rag-architecture` |

只有几个字段要对照时，一张映射表就够了，不必建本体。

## 开始前准备

1. **接入 `evo-semantic` 服务**（必需）。步骤在工作流包的 `vendor/evoontology/INSTALL.md`，Codex 和 Claude Code 各有写法。接好后新开会话，确认工具列表里有 `publish_ontology_build` 等工具。没有这些工具就不能用本 skill。
2. 可以只读访问的数据：数据库或结构化文件。
3. 想回答的分析问题。没有现成清单也行，它会从需求、历史记录和数据里整理。

## 怎样调用

Codex 写 `$build-ontology`，Claude Code 写 `/build-ontology`。可以这样说：

- “为订单履约的数据建一版本体，主要想分析延期原因。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**建第一版**

```text
使用 `build-ontology`，根据 <数据来源> 为 <分析目标> 建第一版本体。
主要想回答的问题有：<问题一、问题二、问题三>。
数据只读，不要修改。每个概念都要有数据依据，找不到依据的记为缺口。
业务定义不确定时先问我。完成后打开结果页面。
```

**先确认环境和范围**

```text
使用 `build-ontology`，先检查当前会话有没有 evo-semantic 工具、
项目里是否已有本体版本，再告诉我你打算用哪些数据、覆盖哪些问题。
先不要开始构建。
```

## 它会怎么做

1. 弄清数据来源和分析目标，记入项目配置。
2. 从问题推出需要哪些概念，不是照着表结构翻译。
3. 去数据里找依据。几个字段都像时逐个比较，不选第一个就停。
4. 写出五类内容：概念（Term）、数据对应（Mapping）、关系（Relation）、使用条件（Constraint）、依据（Evidence）。
5. 校验后发布第一版，自动打开结果页面。

找不到依据的，记为缺口，不编造。

## 会得到什么

工程里的 `.evoontology/` 目录，包含第一版本体 `ontology_v0`，以及一个可离线打开的浏览页面。

已有生效版本时不会重建或覆盖，会引导你用 `evolve-ontology`。

## 需要你决定的事

- 业务定义，例如“在途”从哪一刻算起。字段名不能代替你的确认。
- 哪些数据可以访问。

## 和其他 skill 的衔接

- 上一步：`prepare-business-data`（数据能正确读取）。
- 下一步：`explore-ontology` 查看；有真实使用记录后，用 `evolve-ontology` 改进。
- 结论要写回架构文档或 Feature Plan。

## 来源、许可与实测情况

- 上游：ruc-datalab/EvoOntology，MIT 许可，见 `UPSTREAM-LICENSE`。
- 2026-11-30 在 Windows 上确认过服务能启动并列出 29 个工具。还没有在 Codex 或 Claude Code 里完整建过一版本体。
- 结构校验通过，不代表分析结果准确。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/ontology-schema.md` | 五类内容的格式 |
| `references/workload-experience.md` | 怎样准备问题、记录执行 |
| `references/project-context.md` | 项目配置 |
| `references/ontology-layer-data-boundary.md` | 数据怎样划分，避免拿考题来训练 |
| `references/ontology-interaction-protocol.md` | 怎样查询本体 |
