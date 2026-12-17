# feature-spec-planning：拆功能、写规格、排任务

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

分两段用：先把产品拆成一个个功能（Feature），形成一张总表；再为你选定的功能写三份文档：要做什么、怎么做、拆成哪些任务。

它只做规划，不写代码。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| PRD 和总规格都已确认，要拆功能 | 用本 skill，做 Feature Map |
| 某个功能要开工 | 用本 skill，展开三件套 |
| 已有功能要调整 | 用本 skill，沿用原编号，只改受影响的部分 |
| 缺范围或验收 | 回 `product-prd` |
| 共用对象或状态不清楚 | 回 `product-spec` |

## 开始前准备

- `confirmed` 的 PRD 和总规格。只是讨论拆法时，草稿也可以，但会标明假设。
- 写实施计划之前，架构要已经明确。

## 怎样调用

Codex 写 `$feature-spec-planning`，Claude Code 写 `/feature-spec-planning`。可以这样说：

- “先讨论一下这个产品怎么拆功能，别落盘。”
- “Map 没问题，展开 F001。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**先讨论怎么拆**

```text
使用 `feature-spec-planning`，根据已确认的 PRD 和总规格，给出一套推荐的功能拆分。
说明每个功能的结果、范围、依赖，以及怎样单独验证。
先只讨论，不要写文件。
```

**展开一个功能**

```text
使用 `feature-spec-planning`，展开 <功能编号，例如 F001>，写好 spec.md、plan.md 和 tasks.md，
并用 `project-evals` 设计验收用例。
计划要以真实代码和已确定的架构为依据，架构没定的地方先告诉我。
完成后运行开工前校验。只做这一个功能的规划，不写代码。
```

**确定拆分并写入功能清单**

```text
使用 `feature-spec-planning`，根据已确认的 PRD 和总规格拆分功能。
先把推荐的拆分、依赖和开发顺序给我看，
我确认后写入 docs/specs/feature-map.md。
只做功能清单，先不要展开每个功能的规格。
```

## 它会怎么做

1. **拆分**：给出一套推荐拆法，说明每个功能的结果、范围、依赖，以及怎样单独验证。你确认后写入 `feature-map.md`。
2. **spec.md（做什么）**：流程、状态、边界、失败与恢复、验收。不写技术选型。
3. **验收用例**：验收标准一明确，就用 `project-evals` 写用例，不等实现。
4. **plan.md（怎么做）**：基于真实代码和架构，写改哪些文件、顺序、风险、每条验收怎么验证。
5. **tasks.md（任务）**：每个任务都是一个能单独完成和验证的结果。通常 6–18 个；超过 18 个要说明原因。

## 会得到什么

```text
docs/specs/
├── feature-map.md              功能总表：编号、范围、依赖、状态
└── F001-<名称>/
    ├── spec.md    plan.md    tasks.md
evals/F001.json                 验收用例，由 project-evals 生成
```

任务不按前端、后端分，也不按固定时长分。

## 状态

| 文档 | 状态变化 |
|---|---|
| Feature Map | `draft` → `confirmed` |
| `spec.md`、`plan.md` | `draft` → `ready` |
| `tasks.md`、Map 中的行 | `planned` → `in-progress` → `completed` |

三件套通过 ready 校验才能开工；有真实验证证据才能勾选任务。

## 脚本

```bash
# 开工前
python3 <skill目录>/scripts/validate_feature_specs.py <项目根> --feature F001 --require-ready

# 完成后
python3 <skill目录>/scripts/validate_feature_specs.py <项目根> --feature F001 --require-complete
```

`--feature` 可以重复写多个。脚本检查编号、覆盖、依赖和格式；开工前还要求 `evals/FNNN.json` 已经写好并覆盖全部验收标准。它不判断计划是否合理。

## 需要你决定的事

- 功能的边界和先后顺序。
- 这次展开哪些功能。没点名的不会自动展开。

## 和其他 skill 的衔接

- 上一步：`product-spec`；技术路线不清楚时，先用 `select-rag-architecture` 或 `select-agent-architecture`。
- 下一步：`project-evals` 写用例，然后按任务实现；已有工程的改动用 `maintain-project`。

## 限制与实测情况

- 校验脚本有单元测试。在试用中实际用过；修订后能做到先规格和用例、后代码。

## 目录内容

| 文件 | 内容 |
|---|---|
| `assets/` | Map、spec、plan、tasks 四个模板 |
| `references/feature-decomposition.md` | 怎样拆功能 |
| `scripts/validate_feature_specs.py` | 校验脚本 |
