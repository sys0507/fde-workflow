# classify-project-data：和你一起给数据分类

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

手上有一批业务文件，不清楚该按什么口径整理时用它。它先读内容、提出分类建议，再和你一项一项定，你确认方案后才动手整理。

分类口径由你决定，它负责读资料和提建议。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 一堆 PDF、表格、邮件，要按业务整理 | 用本 skill |
| 分类已经清楚，要解析、清洗、抽取 | `prepare-business-data` |
| 整理的是需求书、纪要、约定 | `normalize-project-requirements` |
| 只想知道数据够不够开始做 | `understand-business` |

## 开始前准备

- 资料放在哪里，这次处理哪些。
- 整理出来给谁用、做什么用。

## 怎样调用

Codex 写 `$classify-project-data`，Claude Code 写 `/classify-project-data`。可以这样说：

- “Data 目录下的文件帮我理一理，先看看有哪几类。”
- “只盘点有哪些格式，别分类。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**一起给数据分类**

```text
使用 `classify-project-data`，先盘点 <资料位置> 里有哪些类型的文件，再逐个读取内容，
结合业务需求和我讨论怎么分类。
每次只问我一个关键问题，并给出你的建议和理由。
方案写到 docs/data-classification/classification-plan.md，
等我确认后再生成分类索引。不要移动、改名或复制原文件。
```

**只盘点**

```text
使用 `classify-project-data`，只盘点 <资料位置> 里有哪些文件类型、各有多少、
哪些读不了。先不分类，也不生成其他文件。
```

## 它会怎么做

1. 按文件形态盘点：PDF、CSV、Excel、JSON、邮件、图片、音视频等。
2. 逐个文件读内容，记下读到什么、读了多少、哪里不清楚。
3. 每轮只问一个最关键的分类问题，给出建议和理由。
4. 写出完整方案：有哪些类、每个文件归哪类、要生成什么、会不会动原文件。
5. **等你确认方案**，再生成结果。没有反对不算同意，只认可某一类也不算同意整个方案。

## 会得到什么

```text
docs/data-classification/
├── classification-plan.md     分类方案和你做过的决定
└── index.md                   按业务类别排好的索引，指回原文件
```

默认只建索引，不移动、不改名、不复制原文件。你明确同意后，才会生成解析结果或分类副本。

## 需要你决定的事

- 分几类、边界在哪、一个文件涉及多个主题时怎么放。
- 要不要动原文件。

## 脚本

没有自己的脚本。统计表格时用 `prepare-business-data` 的 `profile_table.py`，只给数量，不打印个人信息。

## 和其他 skill 的衔接

- 下一步：`prepare-business-data`。两者不是必须前后都用。

## 限制与实测情况

- 不做跨文件对账、去重合并、实体关联或知识图谱。
- 还没有单独的试用记录。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/classification-format.md` | 方案和索引的格式 |
| `references/dialogue-examples.md` | 对话示例 |
