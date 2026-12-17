# prepare-business-data：给数据选解析和清洗方案

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

资料又杂又多（PDF、扫描件、表格、Word、JSON）时用它。它先看文件和本机环境，再和你确定限制，推荐合适的工具，并在你同意后处理。处理结果都能查回原文位置，原文件不改。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 不确定用哪个工具解析、要不要联网、质量够不够 | 用本 skill |
| 工具已经定了，只转换一次 | 直接用 `docling`、`mineru`、`paddleocr-doc-parsing` 或 `langextract-usage` |
| 不知道该按什么业务口径分类 | `classify-project-data` |
| 要选检索方案 | `select-rag-architecture` |

## 开始前准备

- 文件路径和处理后的用途。
- 两个关于外发的决定：**允不允许把文件交给外部服务**；**交出去之前怎么处理个人信息**。没有你的同意，它不会试传。
- 愿不愿意装依赖、下载模型；有没有 GPU 或自建服务。

## 怎样调用

Codex 写 `$prepare-business-data`，Claude Code 写 `/prepare-business-data`。可以这样说：

- “这些合同有扫描件也有 Word，不能上传外网，用什么处理好？”
- “先统计一下这份工单表有多少空值、多少条带手机号。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**推荐处理方案**

```text
使用 `prepare-business-data`，检查 <资料位置> 和本机环境，
推荐合适的解析和清洗方案，用途是 <检索 / 分析 / 建模等>。
外发要求：<不允许外发 / 只允许指定文件 / 允许>。
说明推荐理由、限制、费用和需要安装的东西。
先只给方案，不安装、不上传、不处理。
```

**先试小样本**

```text
使用 `prepare-business-data`，按已确定的方案，先挑几份有代表性的文件试处理。
核对编号、金额、表格和出处是否正确，告诉我哪些内容不可靠。
原文件不要改，结果另外存放。我确认效果后再处理全部。
```

**只统计表格**

```text
使用 `prepare-business-data`，统计 <表格路径> 的行数、时间范围、空值、
同一含义的不同写法，以及含个人信息的行数。
只给数量，不要显示个人信息，不要修改文件。
```

## 它会怎么做

1. 运行只读脚本，看文件格式、大小和本机环境；表格做全量计数。
2. 抽有代表性的内容来读，不靠后缀判断。
3. 一次问一个最影响选型的问题。
4. 给一个主方案，必要时加一个备选，说明依据、限制、费用和依赖。
5. 你同意后，先拿小样本试，核对编号、金额、表格和出处，再处理全部。

本地处理失败时，不会自动改成上传到外部服务。

## 会得到什么

- 方案、清单和质量记录，放在 `docs/data-preparation/`。
- 解析结果，另放目录，并排除出 Git。
- 需要时，带原文定位的候选事实。候选事实要由你确认，不会直接当作业务结论。

## 脚本

```bash
# 看文件格式和本机环境；不联网、不装东西
python3 -B <skill目录>/scripts/inspect_inputs.py <文件或目录>

# 统计表格：行数、日期范围、空值、不同写法、含个人信息的行数
python3 -B <skill目录>/scripts/profile_table.py <表格.csv|.tsv|.jsonl>

# 检查抽取出来的证据文件格式；需要先 pip install jsonschema
python3 -B <skill目录>/scripts/validate_evidence.py <证据.jsonl>
```

`profile_table.py` 识别手机号、邮箱、身份证号和地址，只给行数，不打印内容。识别靠规则，可能有漏判。

## 和其他 skill 的衔接

- 上一步：`classify-project-data`（可选）。
- 会调用：`docling`、`mineru`、`paddleocr-doc-parsing`、`langextract-usage`。
- 下一步：`select-rag-architecture`，或本体 skills。

## 限制与实测情况

- `profile_table.py` 在试用中实际用过，统计结果正确。
- 选型对话和真实解析还没有单独的试用记录。
- 本机没装 `jsonschema` 时，证据检查的 9 项测试会跳过。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/providers.md` | 各工具适合什么、限制是什么 |
| `references/output-contract.md`、`quality-gates.md` | 产物要求、质量检查与停止条件 |
| `references/evidence-contract.md`、`evidence-item.schema.json`、`evidence-examples.jsonl` | 证据文件的字段、格式和示例 |
| `references/data-governance.md`、`modeling-handoff.md` | 数据管理要求，以及交给建模环节的约定 |
| `references/upstream-skills.json` | 四个上游工具 skill 的固定版本和校验值 |
