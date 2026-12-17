# langextract-usage：从文字里抽取结构化信息

> 这份说明给人看，由本工作流包编写，不属于上游内容。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 译自上游英文原文。上游自己的 README 讲的是怎样安装到各种工具，译文见 [UPSTREAM-README.md](UPSTREAM-README.md)。

用开源库 LangExtract 和大模型，从文字中抽出人、物、事件、属性和关系，并标出每一条在原文的哪个位置。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 已有文字，要抽出固定几类信息并保留出处 | 用本 skill |
| 手上还是 PDF、扫描件 | 先用 `docling` 或 `mineru` 转成文字 |
| 还没定整体方案 | `prepare-business-data` |
| 表格里已有现成字段 | 直接查表，不需要大模型 |

## 开始前准备

- 安装：`pip install langextract`；用 OpenAI 模型时装 `pip install langextract[openai]`。
- 选模型：Gemini（默认）或 OpenAI 是云端，需要密钥，文字会发出去并产生费用；Ollama 在本机运行，不需要密钥。
- 密钥由你自己设成环境变量，不要发到对话里。
- 准备一两个**贴近业务的例子**，这对效果影响最大。

## 怎样调用

Codex 写 `$langextract-usage`，Claude Code 写 `/langextract-usage`。可以这样说：

- “从这些访谈记录里抽出岗位、动作和遇到的问题，要能查到原句。用本机模型。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**从文字中抽取信息**

```text
使用 `langextract-usage`，从 <文本位置> 中抽取 <要抽取的几类信息>，
每条都要能查到原文位置。
先写一两个贴近业务的例子给我看，再用少量文本试跑。
模型使用 <本机模型 / 已允许的云端模型>，不要换成其他服务。
找不到原文位置的结果单独列出来，不算已证实。
```

**检查抽取效果**

```text
使用 `langextract-usage`，检查 <抽取结果位置> 里哪些条目没有原文位置、
哪些可能是模型改写或编造的。
说明原因，给出改进例子或参数的建议。先不要重新调用模型。
```

## 写例子的要点

1. 例子里要抽的内容必须是原文照抄，不能改写。
2. 按在原文中出现的顺序列。
3. 同一类信息用同一个类别名。
4. 想要哪些属性，例子里就写哪些属性。

`examples/` 里有三个可以运行的脚本：基础抽取、多份文档、关系抽取。

## 常用参数

| 参数 | 作用 |
|---|---|
| `extraction_passes` | 抽几遍。遍数多更全，但更慢更贵，先用 1 |
| `max_char_buffer` | 每段文字的长度 |
| `max_workers` | 并行数，效果取决于所用模型 |
| `context_window_chars` | 带上前一段的文字，帮助理解“它”“该公司”指谁 |

## 会得到什么

一份 JSONL 结果，每条包含类别、原文、属性和位置；还可以生成可视化网页。

## 注意

- 没有位置信息（`char_interval` 为空）的条目，说明没在原文里找到，可能是模型改写或编造的。单独列出来核对，不要当作已证实。
- 有位置也只说明原文里有这段话，不说明关系判断正确。业务结论要由人确认。

## 和其他 skill 的衔接

由 `prepare-business-data` 选定后调用；抽出的候选内容可以供 `build-ontology` 参考。

## 来源、许可与实测情况

- 上游：google/langextract，Apache-2.0 许可，见 `UPSTREAM-LICENSE`。固定版本记录在 `prepare-business-data/references/upstream-skills.json`。
- 在本工作流里还没有实际跑过抽取。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/providers.md` | 各模型服务的配置 |
| `references/prompt-validation.md` | 提前发现例子写错 |
| `references/resolver-params.md` | 调整原文定位 |
| `examples/` | 三个示例脚本 |
