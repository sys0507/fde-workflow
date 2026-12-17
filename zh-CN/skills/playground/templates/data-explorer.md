# 数据探索模板

页面涉及数据查询、API、管线或结构化配置时使用本模板：SQL 构造器、API 设计、正则构造器、管线可视化、cron 计划。

## 布局

```
+-------------------+----------------------+
|                   |                      |
|  Controls         |  Formatted output    |
|  grouped by:      |  (syntax-highlighted |
|  • Source/tables  |   code, or a         |
|  • Columns/fields |   visual diagram)    |
|  • Filters        |                      |
|  • Grouping       |                      |
|  • Ordering       |                      |
|  • Limits         |                      |
|                   +----------------------+
|                   |  Prompt output       |
|                   |  [ Copy Prompt ]     |
+-------------------+----------------------+
```

## 按选择类型选控件

| 选择 | 控件 | 示例 |
|---|---|---|
| 从现有项中选择 | 可点击的卡片/标签 | 表名、列、HTTP 方法 |
| 添加筛选/条件行 | 添加按钮 → 一行下拉框加输入框 | WHERE 列 运算符 值 |
| 连接类型或聚合 | 每行一个下拉框 | INNER/LEFT/RIGHT、COUNT/SUM/AVG |
| 数量限制/偏移 | 滑块 | 结果数 1–500 |
| 排序 | 下拉框 + 升序/降序开关 | 按列排序 |
| 开关类功能 | 开关 | 显示说明、包含表头 |

## 预览渲染

用带颜色类的 `<span>` 标签渲染语法高亮的输出：

```javascript
function renderPreview() {
  const el = document.getElementById('preview');
  // Color-code by token type
  el.innerHTML = sql
    .replace(/\b(SELECT|FROM|WHERE|JOIN|ON|GROUP BY|ORDER BY|LIMIT)\b/g, '<span class="kw">$1</span>')
    .replace(/\b(users|orders|products)\b/g, '<span class="tbl">$1</span>')
    .replace(/'[^']*'/g, '<span class="str">$&</span>');
}
```

管线类页面用定位的 div 和箭头连接，渲染水平或垂直的流程图。

## 数据类的提示词输出

写成“要构建什么”的说明，而不是直接给出原始查询：

> “写一条 SQL 查询：按 user_id 把订单和用户连接起来，筛选 2024-01-01 之后且总额大于 50 美元的订单，按用户分组，返回订单数最多的前 10 个用户。”

包含结构背景（表名、列类型），让提示词可以独立使用。

## 主题示例

- SQL 查询构造器（表、连接、筛选、分组、排序、数量限制）
- API 端点设计（路由、方法、请求/响应字段）
- 数据转换管线（来源 → 筛选 → 映射 → 聚合 → 输出）
- 正则构造器（样例字符串、匹配分组、实时高亮）
- cron 计划构造器（可视时间线、间隔、日期开关）
- GraphQL 查询构造器（类型选择、字段选择、嵌套解析）
