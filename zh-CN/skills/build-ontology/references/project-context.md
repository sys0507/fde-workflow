<!-- 译自上游 ruc-datalab/EvoOntology（MIT，见 ../UPSTREAM-LICENSE）。 -->

# EvoOntology 项目上下文

## 用途

项目上下文保存构建、运行和演化共用的、持久的项目级信息。

它在初始构建时创建，后续演化运行复用。

存放位置：

```text
<project-root>/.evoontology/project.json
```

---

## 字段

```json
{
  "version": 1,
  "mode": "fixed_split | rolling_trajectory",
  "data_source": "...",
  "workload_source": "...",
  "evaluation": {},
  "boundary": {}
}
```

### `mode`

支持的值：

* `fixed_split`
* `rolling_trajectory`

### `data_source`

目标数据环境的位置或标识。

### `workload_source`

`fixed_split` 下，是预先定义的问题/工作负载来源。

`rolling_trajectory` 下，是初始构建使用的种子工作负载。

### `evaluation`

固定划分示例：

```json
{
  "type": "external_evaluator",
  "adapter": "bird",
  "ground_truth_source": "..."
}
```

滚动轨迹示例：

```json
{
  "type": "llm_judge"
}
```

标准答案可以登记给 Evaluator 使用，但 Builder 和 Evolver **不得**读取。

### `boundary`

固定划分示例：

```json
{
  "direction": "A_to_B",
  "evolution_split": "...",
  "validation_split": "...",
  "heldout_split": "..."
}
```

滚动轨迹示例：

```json
{
  "strategy": "rolling_trajectory"
}
```

每次演化的演化池与验证保留集分配写在演化记录里，不写进 `project.json`。

---

## 使用

构建**必须**在语义构建之前确定并保存项目上下文。

演化**必须**复用已保存的模式、数据源和评测设置，而不是重新推断。

项目上下文不保存：

* 当前生效的本体版本；
* Task 轨迹；
* 演化检查点；
* 候选版本历史。
