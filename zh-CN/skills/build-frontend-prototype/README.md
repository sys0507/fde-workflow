# build-frontend-prototype：给客户点着试的原型

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

把需求变成可以点击的页面，用模拟数据演示“以后会怎样用这个系统”，让客户能直接指出哪里和预期不同。

它是讨论工具，不是正式产品：没有真实后端，原型里的技术和规则也不会自动变成正式方案。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 要和客户对齐流程、页面和呈现方式 | 用本 skill |
| 只是自己检查需求是否对上 | `review-project-requirements` |
| 已有正式系统要改页面 | `maintain-project` |
| 产品没有界面（命令行、批处理、数据管线、接口） | 跳过这一步 |

## 开始前准备

- 需求资料，多少都行，不要求先有 PRD、设计稿或技术方案。
- 最好说清三件事：这次要客户看懂或确认什么；想怎样呈现，有没有参考；有没有品牌规范。

## 怎样调用

Codex 写 `$build-frontend-prototype`，Claude Code 写 `/build-frontend-prototype`。可以这样说：

- “根据 Raw 里的资料做一个可点击原型，重点让客户看懂延期订单怎么跟进。”
- “本轮只做整体设计，不写页面代码。”

更完整的启动话术在 [INSTALL.md](INSTALL.md) 第 3 节。

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**做可点击原型**

```text
使用 `build-frontend-prototype`，根据 <需求资料位置> 做一个可点击的原型，
让客户看懂 <要讨论的业务流程> 以后会怎样进行。
先做整体设计，再做页面，用模拟数据，不接真实后端。
设计记录放在 docs/03_prototype-design/，页面放在 docs/04_frontend-prototype/。
告诉我怎么打开、按什么顺序体验，哪些是还没确认的假设。
```

**先只做设计**

```text
使用 `build-frontend-prototype`，本轮只做整体设计，不写页面代码。
说明有哪些页面、各自负责什么、页面之间怎么跳转、哪些信息是共用的，
写到 docs/03_prototype-design/design.md，并列出需要和客户讨论的问题。
```

## 它会怎么做

1. 明确这轮要和客户讨论什么。
2. 先设计整套系统：需求归到哪些功能、页面怎么分工、哪些状态是共用的。
3. 设计每个页面：主工作区、列表怎么找、怎么滚动、点进去再返回会保留什么。
4. 用最简单的方式实现。新建默认是多页 HTML、共用 CSS 和少量 JavaScript，不装框架。
5. 按核心需求走一遍，检查能不能连续完成工作。
6. 收到反馈后，在同一个原型上改，不另起一套。

## 会得到什么

```text
docs/03_prototype-design/
├── design.md           整体设计、场景、待讨论的假设、反馈记录
└── verification.md     实际看过什么、没看什么
docs/04_frontend-prototype/
├── README.md           怎么打开、按什么顺序体验、怎么重置
├── index.html、<业务页面>.html
└── assets/             样式、脚本、模拟数据
```

本地预览（在工程根运行）：

```bash
python3 -m http.server 5198 --bind 127.0.0.1 --directory docs/04_frontend-prototype
```

## 需要你决定的事

- 原型里的拟议流程是否符合客户预期。没有客户反馈前，都记为“待讨论”。
- 什么时候停：本轮核心需求都有体现、主要流程能走通，就可以拿去讨论。

## 和其他 skill 的衔接

- 上一步：`review-project-requirements`（可选）或任何需求资料。
- 下一步：客户认可的用法写进 `product-prd`。
- 它的[产品设计方法](references/product-design.md)也被 `build-fde-project` 和 `maintain-project` 用来设计正式页面。

## 限制与实测情况

- 没有脚本和自动测试，效果要在浏览器里看。
- 可选的 React 路线只在 macOS 上实跑过；Ant Design 路线没有实跑。
- 在这套通用化版本上，还没有单独的试用记录。

## 目录内容

| 文件 | 内容 |
|---|---|
| `INSTALL.md` | 环境准备、启动话术、预览、可选框架 |
| `references/product-design.md` | 页面空间、列表、导航、命名的设计方法 |
| `references/design-template.md` | `design.md` 的模板 |
| `references/output-contract.md` | 01–04 目录约定 |
| `references/stack-selection.md` | 什么时候才需要框架 |
| `references/emil-design-eng.md`、`provenance.md` | 动效与细节方法，及其来源和许可 |
| `references/validation.md` | 已做过的验证范围 |
