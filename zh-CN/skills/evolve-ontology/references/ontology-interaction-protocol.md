<!-- 译自上游 ruc-datalab/EvoOntology（MIT，见 ../UPSTREAM-LICENSE）。 -->

# 语义交互协议 v1

## 用途

本协议规定分析 Agent 怎样通过 MCP 使用本体层。

本体层支持：

1. 发现语义；
2. 让概念落地；
3. 从分析需要导航到数据库字段。

它不代替数据库分析，也不产出最终结论。查询数据、核实证据、推理和撰写最终输出，仍由分析 Agent 负责。

---

# 架构

```text
分析 Agent
    |
    v
语义 MCP 服务
    |
    v
本体层存储
```

语义 MCP 服务提供：

1. 自动生成的 Manifest；
2. `browse_semantics`；
3. `resolve_semantics`。

Manifest 说明有什么可用，以及这些工具打算怎样配合。

MCP 工具针对具体任务发现语义并使其落地。

---

# Manifest

## 作用

Manifest 是自动生成的工具指南，在分析 Agent 连接语义 MCP 服务时展示给它。

它简要说明：

1. 当前生效的本体层版本；
2. 可用的语义工具；
3. 语义指引与原生数据分析之间的预期关系。

Manifest 是有边界的导航辅助。它帮助 Agent 了解有什么可用、从哪里开始，但不规定分析框架，也不决定最终答案。

## 示例

```text
Ontology layer version: ontology_v4
Active constraints: 0

## Semantic MCP Tools

- browse_semantics(query, kind, limit)
  Discover semantic concepts relevant to an analytical need.

- resolve_semantics(mentions, context)
  Resolve selected concepts to database-grounded mappings.

## Suggested Use

Use browse_semantics to discover relevant concepts.
Use resolve_semantics to ground selected concepts in database fields.
Use native analysis tools to query and validate the data.
Use semantic results as guidance, not as final answers.
```

（以上是服务实际输出的英文文本。）

Manifest 应保持简短，反映实际可用的工具，不嵌入针对具体任务的结论或强制的分析流程。

---

# 1. browse_semantics

## 用途

发现与当前分析需要相关的语义对象。

## 接口

输入示例：

```json
{
  "query": "cost factors affecting profitability",
  "kind": "metric",
  "limit": 5
}
```

输出示例：

```json
{
  "results": [
    {
      "semantic_id": "labor_cost",
      "type": "metric",
      "name": "Labor Cost",
      "definition": "Employee-related operating expenses"
    }
  ]
}
```

返回的对象用于发现和定位，本身不能证明数据库里有相应数据，也不能证明分析正确。

---

# 2. resolve_semantics

## 用途

把选定的概念解析成落到数据库的映射。

## 接口

输入示例：

```json
{
  "mentions": [
    "labor cost"
  ],
  "context": "company profitability analysis"
}
```

输出示例：

```json
{
  "results": [
    {
      "semantic_id": "labor_cost",
      "status": "supported",
      "mapping": {
        "table": "financial_statement",
        "column": "labor_expense",
        "fact_name": "labor_cost"
      },
      "constraints": [
        "available after 2018"
      ]
    }
  ]
}
```

返回的映射帮助 Agent 定位和解释数据。用于分析之前，Agent 仍应查询并核实底层数据库。

---

# 交互流程

预期的交互是：

1. Agent 收到 Manifest。
2. 语义工具对当前任务有帮助时，Agent 使用它们。
3. `browse_semantics` 支持发现。
4. `resolve_semantics` 支持落到数据库。
5. 原生数据工具提供分析所用的证据。
6. 推理和最终输出仍由 Agent 负责。

这是通用的交互方式，不是必须遵守的固定顺序。

---

# 协议原则

## 1. 语义指引不是最终答案

Manifest 和语义工具指引发现、解释和落地，不代替证据收集或最终推理。

## 2. 语义信息应可追溯

语义结果应能连到本体层中的定义、映射、约束或支持证据。

## 3. 原生数据操作仍是证据来源

用 SQL、数据库查询、Python 或其他原生分析工具核实数据、支持分析结论。

## 4. 初始交互面保持简单

初始协议由以下部分组成：

1. Manifest；
2. `browse_semantics`；
3. `resolve_semantics`。

以后只有在演化实验证明有必要时，才改动 Manifest、工具或交互方式。
