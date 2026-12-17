<!-- 译自上游 ruc-datalab/EvoOntology（MIT，见 ../UPSTREAM-LICENSE）。字段名、类型值和示例标识保持原样。 -->

# 本体层 Schema v1

## 用途

本文定义本体层使用的内容表示。

内容层（Content Layer）提供一种受本体启发的表示，把分析要求与底层数据环境中的证据连接起来。完整的本体状态还包括 Schema 层和 Tool 层；本文只定义内容层的对象及其允许的关系。

该 schema 不依赖任何基准测试。具体的语义知识由 Builder Agent 根据工作负载要求和对数据环境的探索产生。

内容层不保存：

- 针对某个基准的答案；
- 隐藏的推理逻辑；
- Agent 的执行策略；
- 硬编码的规则。

内容层保存可复用、有证据支撑的分析知识。

---

# 内容层结构

内容层是一个带类型的语义图，有四类节点和两类边。

**节点类：**

- Term；
- Mapping；
- Constraint；
- Evidence。

**边类：**

- 语义关系（Semantic Relation）；
- 结构引用（Structural Reference）。

为了存储和版本管理，语义关系表示为可寻址的 `Relation` 记录。因此序列化后的内容层包含五种记录：

```
Content Layer
├── Term
├── Mapping
├── Relation
├── Constraint
└── Evidence
```

Term 表示分析概念，Mapping 让它们落到数据结构，Constraint 约束它们的正确使用，Evidence 支持语义主张。语义关系连接 Term；结构引用把 Term 连到 Mapping，并把 Constraint 和 Evidence 挂到它们所约束或支持的对象上。

---

# 1. Term

## 用途

Term 是本体层的基本语义单位。

一个 Term 表示一个可复用的分析概念，分析 Agent 可能需要发现或使用它。

Term 可以表示：

- 业务概念；
- 分析指标；
- 实体；
- 维度；
- 类别。

schema 有意使用统一的 Term 抽象，而不强加固定的本体层级。

Builder Agent 根据工作负载要求确定合适的 Term 类型。

---

## 字段

```yaml
id:
  语义对象的唯一标识

name:
  人可读的语义名称

type:
  语义类别。

  可选值：
  - concept
  - metric
  - entity
  - dimension
  - category

definition:
  对语义含义的清楚说明

scope:
  适用场景或使用边界

aliases:
  其他名称或说法

evidence:
  指向支持证据的引用
```

---

## 示例

```yaml
id:
  labor_cost

name:
  人工成本

type:
  metric

definition:
  与员工相关的运营费用

scope:
  公司运营费用分析
```

---

# 2. Mapping

## 用途

Mapping 把 Term 与底层数据环境中的物理结构连接起来。

Mapping 为语义知识提供可执行的落地。

一条 Mapping 说明某个语义概念在数据库、文件、文档或其他支持的来源中怎样定位或解释。

---

## 字段

```yaml
id:
  唯一标识

term_id:
  相关的语义对象

database_source:
  数据库标识

table:
  相关的数据库表

column:
  相关的数据库列

semantic_filter:
  可选的语义条件，该映射只有在条件成立时才有效。
  说明对数据施加**什么**限制（例如“仅限有效记录”），
  不说明**怎样**写 WHERE 子句。必须有证据依据。

aggregation_semantics:
  从语义上说明该概念应怎样聚合
  （例如“各项费用之和”“跨时间段取平均”）。
  描述聚合的含义，而不是使用哪个 SQL 函数。

grain:
  数据粒度

validation:
  验证信息
```

---

## 示例

```yaml
id:
  mapping_labor_cost

term_id:
  labor_cost

database_source:
  financial_database

table:
  expense_statement

column:
  labor_expense

aggregation_semantics:
  人工费用之和

grain:
  年度
```

---

# 3. Relation（语义关系）

## 用途

Relation 是 Term 之间语义关系边的序列化形式。

语义关系让 Agent 理解孤立概念之外的分析结构，包括层级、组成、等价、派生和更宽泛的关联。

Relation 保存联系**是什么意思**，不保存**怎样查询**。

---

## 字段

```yaml
id:
  唯一标识

source:
  源 Term 的 id

relation_type:
  关系类型。必须是下面定义的五个受控值之一。

target:
  目标 Term 的 id

connection_condition:
  可选。以证据为依据，说明两个概念在数据层面怎样连接。
  这是对连接的语义描述，不是 SQL 查询模板。
  基于数据库的场景可以引用列之间的关系
  （例如“drivers.driverId 对应 results.driverId”）。
  非数据库场景可以描述任何可观察的连接
  （例如“company_id 把各申报期的财务事件连起来”）。

description:
  对关系的说明

evidence:
  支持证据
```

---

## 关系类型

`relation_type` 字段**必须**使用以下五个受控值之一。不允许 `affects`、`belongs_to`、`related_to` 这类自由文本。

### 类型定义

#### `association` — 一般业务关联

两个 Term 在业务领域中语义相关，但在数据层面没有直接或稳定的结构连接。这是一种弱关联，只用于语义理解。

**`connection_condition` 可选。** 存在间接连接路径时可以注明，但要标为间接。

**判断标准：**
- 两个概念在工作负载中经常同时出现或互相引用
- 无法表示为直接的结构连接
- **这是兜底类型。只有其他四种都不适用时才用。**

**示例：**
```yaml
id: rel_driver_nationality
source: term_driver
relation_type: association
target: term_country
connection_condition: ""
description: 车手国籍与国家信息相关，但通过国籍文本列访问，而不是直接用标识符引用国家表
```

---

#### `hierarchy` — is-a 层级

子概念是父概念的**实例或子类**。子概念的值域是父概念值域的子集。

**`connection_condition` 可选。**

**判断标准：**
- 子概念值域 ⊆ 父概念值域（可以比较去重后的值来核实）
- 关系是“是一种”，不是“是其一部分”
- 纯概念示例：`轿车` 是一种 `车辆`；`城市` 是一种 `地理区域`

**与 `composition` 的区别：**
- `hierarchy`：子概念是父类别的一个**实例**
- `composition`：子概念是父整体的一个**组成部分**

**注意：** 子概念只是通过外键与父概念关联时，不要用 `hierarchy`。一场比赛不是“一种”赛道，这种关系属于 `association` 或 `composition`。`hierarchy` 只用于真正的类型/子类型或实例/类别关系。

**示例：**
```yaml
id: rel_vehicle_car
source: term_vehicle
relation_type: hierarchy
target: term_car
connection_condition: ""
description: 轿车是车辆的一种具体类型；轿车的全部属性是车辆属性的子集
```

---

#### `composition` — part-of 组成

子概念是父整体的**组成部分**。没有父记录，子记录就没有意义。

**`connection_condition` 可选。**

**判断标准：**
- 子数据源通过标识符引用父数据源
- 删除父记录会使子记录失去意义
- 关系是“是其一部分”，不是“是一种”

**示例：**
```yaml
id: rel_district_schools
source: term_district
relation_type: composition
target: term_school
connection_condition: 学校通过学区标识引用学区
description: 一个学区由多所学校组成；没有学区就没有学校
```

---

#### `equivalence` — 语义等价

映射到不同物理列（可能在不同的表或数据源）的两个 Term，表达的是**同一个业务概念**。

**`connection_condition` 可选。**

**判断标准（满足任意一条即可）：**
- 不同数据源中的列共享同一值域（通过抽样核实）
- 工作负载中的问题把两个概念名称互换使用
- 名称只在命名习惯上不同（例如 `driver_id` 与 `driverRef`）

**价值：** Agent 查找一个概念时，等价关系帮助它发现其他数据源中的同义表示。

**示例：**
```yaml
id: rel_driver_id_equiv
source: term_driver_id
relation_type: equivalence
target: term_driver_ref
connection_condition: ""
description: drivers.driverId 和 results.driverId 指向同一批车手；driverRef 是另一种人可读的标识
```

---

#### `derivation` — 派生

一个概念（target）由一个或多个源概念**计算或推导**得出。

**`connection_condition` 可选。**

**判断标准：**
- Target = f(source₁, source₂, ...)，其中 f 是定义明确的数学或逻辑公式
- 示例：`growth_rate = (current - previous) / previous`
- 示例：`full_name = first_name || ' ' || last_name`

**价值：** Agent 需要的派生指标没有现成数据列时，派生关系描述可复用的指标语义和依赖，让 Agent 理解该指标是什么意思、依赖什么。

**示例：**
```yaml
id: rel_fastest_lap_derived
source: term_lap_time
relation_type: derivation
target: term_fastest_lap
connection_condition: ""
description: 最快圈速是每位车手每场比赛圈速的最小值
```

---

### 判定优先级

确定 `relation_type` 时，按以下顺序判断：

1. 值域有子集关系（子 ⊆ 父），**且**关系是“是一种” → `hierarchy`
2. 子通过标识符引用父，且子不能独立存在 → `composition`
3. 不同数据源/列表达同一业务概念 → `equivalence`
4. 目标由源概念通过公式计算得出 → `derivation`
5. 以上都不是，但概念在业务上相关 → `association`

### 常见错误

| 错误 | 纠正 |
|---------|-----------|
| `hierarchy` 和 `composition` 混用 | `hierarchy` = 是一种（类型/子类型）；`composition` = 是其一部分（整体/部件） |
| 对不是类型/子类型的外键关系用 `hierarchy` | 比赛通过外键引用赛道，但比赛不是“一种”赛道，应使用 `association` 或 `composition` |
| 从不使用 `equivalence` | 跨来源的同义概念应使用 `equivalence`，帮助 Agent 发现其他表示 |
| 不使用 `derivation` | 有计算关系的指标必须使用 `derivation` |
| 使用 `affects`、`belongs_to` 等自由文本 | 必须使用五个受控类型之一 |
| `connection_condition` 中有 SQL 专用语法 | 从语义上描述连接，不写 SQL 模板 |
| 把表的 JOIN 关系存成语义关系 | JOIN 是物理表的连接，不是本体关系；概念层面的相关用 `association` |

---

# 4. Constraint

## 用途

Constraint 表示正确解释和使用语义对象所需的条件。

它把数据解释规则、业务定义和适用条件写明确、可被发现，从而防止语义被错误应用。

例如：

- 有效时间范围；
- 要求的聚合级别；
- 单位要求；
- 适用场景；
- 枚举值的含义（例如“status=1 表示有效”）。

Constraint 必须能在运行时被发现。`trigger_keywords` 字段让 Agent 即使不知道确切的约束 id 或目标 Term，也能找到相关约束。

---

## 字段

```yaml
id:
  唯一标识

target:
  相关的语义对象（Term 或 Mapping 的 id）

constraint_type:
  约束类别。建议值：
  - enum_semantics：说明枚举值的含义
  - data_quality：记录已知的数据问题或限制
  - business_rule：记录业务逻辑或领域规则
  - unit：规定需要的单位或归一化
  - scope：规定适用的时间范围、场景或条件

trigger_keywords:
  应当触发发现该约束的关键词和短语。
  包括分析问题中会出现的自然语言说法。
  示例：["正常范围", "IGA", "参考值", "健康"]

severity:
  该约束对正确解释有多关键：
  - block：违反会得到错误结果
  - warning：违反可能影响质量
  - info：补充信息

scope:
  该约束的适用场景或使用边界

confidence:
  置信度：high | medium | low

description:
  对约束规则的人可读说明

evidence:
  支持证据
```

---

## 示例

```yaml
id:
  constraint_iga_normal_range

target:
  term_iga_lab_value

constraint_type:
  enum_semantics

trigger_keywords:
  - 正常范围
  - IGA
  - IGA 正常
  - 在正常值内
  - 异常

severity:
  block

scope:
  筛选或解释 IGA 化验结果时适用

confidence:
  high

description:
  IGA 值在 70-400 mg/dL 之间视为正常范围。
  超出该范围表示免疫球蛋白 A 水平异常。
  筛选“正常”IGA 的查询必须使用这一范围。

evidence:
  evidence_iga_range_validation
```

---

# 5. Evidence

## 用途

Evidence 保存支持语义对象和主张的验证信息。

它保证语义知识以底层数据环境中可复现的观察为依据。

每个生效的语义主张都应能追溯到证据。

---

## 字段

```yaml
id:
  唯一标识

source:
  证据来源

query:
  探索数据库的查询

result:
  观察到的结果

validation_method:
  验证方式

timestamp:
  创建时间
```

---

## 示例

```yaml
id:
  evidence_001

source:
  financial_database

query:
  SELECT DISTINCT category FROM expenses

result:
  存在 labor_expense

validation_method:
  核对 schema 和取值
```

---

# 语义对象之间的关系

图中有两类边。

## 语义关系

语义关系连接 Term，以 `Relation` 记录保存。

```mermaid
flowchart LR
    TermA[Term] -- association / hierarchy / composition / equivalence / derivation --> TermB[Term]
```

## 结构引用

结构引用由对象引用产生，不作为独立的语义主张保存。

```mermaid
flowchart LR
    Term -- grounded_by --> Mapping
    Object[Term / Mapping / Relation] -- supported_by --> Evidence
    Governed[Term / Mapping] -- constrained_by --> Constraint
```

---

# 设计原则

## 1. 以证据为依据

每个语义主张都必须有底层数据环境中可复现的证据支持。

没有依据的语义知识不应加入。

---

## 2. 知识可复用

语义对象应表示可复用的分析能力，而不是某一道基准题的解法。

---

## 3. 知识与执行分离

本体层保存含义和数据落地。

它不保存：

- Agent 策略；
- 提示词；
- 执行流程；
- 隐藏规则。

---

## 4. 表示最小化

Builder Agent 只创建支持目标工作负载所必需的语义对象。

避免面面俱到的领域目录。

---

## 5. 便于演化

初始化期间语义 schema 保持稳定。

当证据表明当前设计无法满足分析要求时，以后的演化可以修改：

- 语义内容；
- 交互工具；
- 语义表示架构。
