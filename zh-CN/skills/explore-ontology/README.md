# explore-ontology：查看本体，只看不改

> 这份说明给人看，由本工作流包编写。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 主要译自上游英文原文。

把已有的本体做成一个网页，可以按问题看用到了哪些概念和依据，也可以切换版本、并排比较差异。全程只读。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 想看本体里有什么、依据是什么 | 用本 skill |
| 想比较两个版本改了什么 | 用本 skill |
| 还没有本体 | `build-ontology` |
| 想改进 | `evolve-ontology` |

## 开始前准备

- 已接入 `evo-semantic` 服务，步骤见工作流包的 `vendor/evoontology/INSTALL.md`。
- 工程里已有 `.evoontology/`，并且发布过版本。

## 怎样调用

Codex 写 `$explore-ontology`，Claude Code 写 `/explore-ontology`。可以这样说：

- “打开订单本体看看。”
- “对比 v0 和 v1，改了哪些概念？”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**打开查看**

```text
使用 `explore-ontology`，打开当前项目正在使用的本体，
告诉我它覆盖了哪些问题、哪些概念缺少依据。只查看，不要修改。
```

**比较版本**

```text
使用 `explore-ontology`，比较 <版本一> 和 <版本二>，
说明新增、修改和删除了哪些概念，以及依据有什么变化。
不要改变当前使用的版本。
```

## 会看到什么

页面分四块：

| 页面 | 内容 |
|---|---|
| Results & questions | 每个问题关联哪些概念，实际执行和评测结果 |
| Content | 概念、数据对应、使用条件、依据的关系图 |
| Schema | 内容的结构 |
| Tool | 可用的查询工具 |

所有版本都在同一个离线 HTML 文件里。没有执行记录或评测时，页面会显示为空，不会编数据填满。

## 常见问题

| 提示 | 原因 |
|---|---|
| 工作区没有初始化 | 还没用 `build-ontology` 建过 |
| 没有生效版本 | 建过但没有发布成功 |
| 找到多个工作区 | 要你指明具体路径 |
| 会话里没有相关工具 | 服务没接好，或接好后没有新开会话 |

## 和其他 skill 的衔接

看完觉得要改，用 `evolve-ontology`。

## 来源、许可与实测情况

- 上游：ruc-datalab/EvoOntology，MIT 许可，见 `UPSTREAM-LICENSE`。
- 还没有在真实会话里用过。

## 目录内容

只有 `SKILL.md`、图标和 Codex 的界面信息。页面由 `vendor/evoontology/` 里的程序生成。
