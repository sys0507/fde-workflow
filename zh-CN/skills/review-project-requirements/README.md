# review-project-requirements：痛点、功能、效果三列看板

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

读需求资料，生成一页浅色看板，每一行并排写清：**客户痛点 → 对应功能 → 预期效果**。用来自查需求有没有对上，也方便和同事讨论。

它是给 FDE 自己看的，不是给客户试用的产品，也不决定系统有哪些菜单和页面。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 想检查每个功能是不是真的对应一个痛点 | 用本 skill |
| 想让客户点着试、讨论以后怎么用 | `build-frontend-prototype` |
| 想用可视化控件探索别的问题 | `playground` |
| 分析的是业务数据，不是需求文档 | `classify-project-data` |

## 开始前准备

- 需求资料。默认读 `docs/01_normalize-project-requirements/index.md`；没有的话，直接指定几份文档也行。

## 怎样调用

Codex 写 `$review-project-requirements`，Claude Code 写 `/review-project-requirements`。可以这样说：

- “根据这些文档生成需求看板。”
- “梳理一下客户痛点和我们要做的功能。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**生成需求看板**

```text
使用 `review-project-requirements`，根据 <需求资料位置，例如 docs/01_normalize-project-requirements/>
梳理客户痛点、对应功能和预期效果，
在 docs/02_requirement-playground/ 生成看板。
每条都要能对应到资料原文；没有依据的指标不要写，待确认的内容标清楚。
```

**检查和更新已有看板**

```text
使用 `review-project-requirements`，需求资料更新了，请检查已有看板哪些内容受影响，
在原来的位置更新，不另建一份。
告诉我哪些痛点还没有对应功能，哪些功能找不到对应的痛点。
```

## 它会怎么做

1. 先列痛点，每条都要有文档依据。
2. 给每个痛点配上功能（系统做什么）和效果（客户因此能做到什么）。
3. 把内容写进 `board-data.json`，包括每一行的来源位置。
4. 运行脚本，填进固定模板，生成网页。

原文没写的准确率、响应时间、节省比例，它不会编。

## 会得到什么

```text
docs/02_requirement-playground/
├── board-data.json    内容和来源，改内容改这个
└── index.html         看板页面，可离线打开
```

页面自带字号、行距、留白调节。窄屏会按“痛点、功能、效果”一组一组往下排。

## 脚本

```bash
python3 <skill目录>/scripts/build_board.py --input docs/02_requirement-playground/board-data.json --output docs/02_requirement-playground/index.html
```

- 来源文档变了，脚本会因为校验值不符而报错。先复核内容，再更新校验值，不要只刷新校验值了事。
- 不要直接改 `index.html`，下次生成会被覆盖。
- `scripts/build_panel.py` 生成带来源追溯和评论的详细审阅页，只在你明确需要时使用。

## 需要你决定的事

- 看板里的功能是否都要做，先做哪些。看板不代表客户已经同意。
- 视觉默认不改；项目有自己的视觉规范时，写进项目 `AGENTS.md`，它会按规范调整。

## 和其他 skill 的衔接

- 上一步：`normalize-project-requirements` 或 `understand-business`。
- 下一步：`build-frontend-prototype`，或直接 `product-prd`。

## 限制与实测情况

- 脚本只检查文件和格式，不判断“痛点和功能是否真的对应”，这要靠人看。
- 还没有单独的试用记录，两个生成脚本也没有单元测试。

## 目录内容

| 文件 | 内容 |
|---|---|
| `assets/board.html`、`board-row.html`、`reading-controls.html` | 看板模板、行模板、阅读调节 |
| `assets/illustrations/` | 通用插图，不含品牌 |
| `assets/panel.html`、`references/review-data.md` | 详细审阅页的模板与数据格式 |
| `references/board-data.md` | `board-data.json` 的字段说明 |
