# product-spec：多个功能共用的规则

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

把已确认的 PRD 转成一份总规格 `docs/specs/product-spec.md`，统一多个功能都要用到的对象、状态和规则。

举个例子：“批准方案”不等于“已执行”，“事项关闭”不等于“履约完成”。这类含义如果每个功能各写一套，页面、报表和 Agent 就会给出不同的答案。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| PRD 已确认，准备拆功能之前 | 用本 skill |
| 共用的状态或规则变了 | 用本 skill 更新 |
| 产品范围或验收变了 | 先回 `product-prd` |
| 只影响一个功能的行为 | 改那个功能的 Spec，用 `feature-spec-planning` |
| 选技术、定架构 | 写进架构文档，不写在这里 |

## 开始前准备

- `confirmed` 状态的 `docs/PRD.md`。没确认它会停下来。

## 怎样调用

Codex 写 `$product-spec`，Claude Code 写 `/product-spec`。可以这样说：

- “PRD 确认了，写总规格。”
- “订单状态多了一个‘部分发货’，更新总规格并告诉我影响哪些功能。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**写总规格**

```text
使用 `product-spec`，把已确认的 docs/PRD.md 转成 docs/specs/product-spec.md。
统一多个功能共用的对象、状态、规则和失败后的处理，每条对应到 PRD 的需求和验收。
不写技术选型。发现 PRD 没覆盖的新需求先告诉我，不要直接加进去。
需要我确认的含义集中列出来。
```

**共用规则变了**

```text
使用 `product-spec`，<说明哪个对象、状态或规则要改>，请更新总规格。
先告诉我会影响哪些功能，等我确认后再改，编号保持不变。
```

## 它会怎么做

1. 先运行 PRD 的校验。
2. 写清共用的对象、状态怎么变化、不能被单个功能改写的规则、失败怎么恢复、安全与隐私边界。
3. 每条规则给一个 `PSC-001` 编号，写明对应 PRD 里的哪条需求和验收。
4. 检查同一个对象在不同章节里有没有互相矛盾的定义。
5. 把影响多个功能的决定集中给你确认，然后改为 `confirmed` 并校验。

## 会得到什么

一份 `docs/specs/product-spec.md`。特别大的主题可以拆到 `docs/specs/shared/`，但总规格里会保留摘要、编号和链接。

## 需要你决定的事

- 对象和状态的准确含义，哪些转换允许、哪些不允许。
- 必须组合多个功能才能证明的总体验收门槛。

写的时候发现新需求，它会退回 PRD，不会在这里悄悄加。

## 脚本

```bash
python3 <skill目录>/scripts/validate_product_spec.py <项目根> --require-confirmed
```

检查 PRD 是否已确认、编号是否唯一、PRD 的需求和验收是否都有对应规则、每条规则是否有正文。它不判断方案好不好。

## 和其他 skill 的衔接

- 上一步：`product-prd`。
- 下一步：`feature-spec-planning`。

## 限制与实测情况

- 校验脚本有单元测试。在试用中实际用过，结果通过校验。

## 目录内容

| 文件 | 内容 |
|---|---|
| `assets/product-spec.template.md` | 总规格模板 |
| `scripts/validate_product_spec.py` | 校验脚本 |
