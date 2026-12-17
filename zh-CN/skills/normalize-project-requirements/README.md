# normalize-project-requirements：把客户资料整理成依据

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

从你指定的文件夹里挑出客户需求、业务约定和沟通记录，整理成格式统一、能查到原文出处的资料，并建一份索引。以后写 PRD、做原型、讨论方案，都从这份索引查依据。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 客户已经给了需求书、会议纪要、规则说明 | 用本 skill |
| 只有一句话或一份访谈，业务还说不清 | `understand-business` |
| 手上的是订单、工单、检验记录这类业务数据 | `classify-project-data` 或 `prepare-business-data` |

和 `understand-business` 可以并用：本 skill 整理**客户给的**，后者整理**追问出来的**。

## 开始前准备

- 来源文件夹的路径，通常是 `Raw/`。
- 当前项目在哪里，结果要写进哪个工程。

## 怎样调用

Codex 写 `$normalize-project-requirements`，Claude Code 写 `/normalize-project-requirements`。可以这样说：

- “把 Raw 里的客户资料整理一下，有争议的业务问题不要替我决定。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**整理客户资料**

```text
使用 `normalize-project-requirements`，从 <来源文件夹，例如 Raw/> 中筛选
客户需求、业务约定和沟通记录，统一整理到
docs/01_normalize-project-requirements/，建立索引，并在项目 AGENTS.md 登记入口。
保留原始文件，数字、日期和确认状态不要改。
资料之间有冲突时标出来，不替我决定。
```

**补充新资料**

```text
使用 `normalize-project-requirements`，把新收到的 <文件名或文件夹>
补充到已有的需求资料里，沿用原来的编号和目录。
告诉我新增了什么、和原有内容有没有冲突。
```

## 它会怎么做

1. 先看目录和文件名，筛出三类需求资料，列出范围。业务数据、系统导出、图片音视频不会因为在同一个文件夹就被纳入。
2. 逐份读取，统一标题和元数据，给每个条目加编号和来源定位。
3. 保留原意：数字、限定条件、日期、确认状态都不改。发现冲突就标出来，不替你裁决。
4. 写索引，说明每份资料覆盖什么主题、有什么问题。
5. 在项目 `AGENTS.md` 里登记一个读取入口，不把整套资料复制进去。
6. 核对来源文件没有被改动、链接和定位都能用。

## 会得到什么

```text
docs/01_normalize-project-requirements/
├── index.md        先看这个：范围、主题、路径、已知问题
├── 客户需求/
├── 业务约定/
└── 沟通记录/
```

读不完整、加密或无法识别的文件会在索引里列明，不会算作已处理。

## 需要你决定的事

- 资料之间互相矛盾时，以哪个为准。
- 已有同名输出目录时，是更新还是另放。

## 和其他 skill 的衔接

- 上一步：`prepare-requirement-materials`（可选）。
- 下一步：自查对应关系用 `review-project-requirements`，与客户对齐用法用 `build-frontend-prototype`，写正式依据用 `product-prd`。

## 限制与实测情况

- 没有脚本，格式是否正确靠 Agent 逐项核对。
- 不需要数据库、向量检索或额外的模型接口。
- 还没有单独的试用记录。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/material-format.md` | 三类资料的格式和元数据要求 |
| `references/agents-md-guide.md` | 怎样在 `AGENTS.md` 里登记入口 |
