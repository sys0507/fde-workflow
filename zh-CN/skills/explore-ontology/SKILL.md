---
name: explore-ontology
description: 在只读的交互式版本浏览页中查看已有本体：问题、有依据的概念、证据、真实任务结果和演化效果，并可切换、对比版本。
---

<!-- 译自上游 ruc-datalab/EvoOntology（MIT，见 UPSTREAM-LICENSE），并按本工作流包做过适配。 -->

# 浏览本体

把所有本体版本渲染成一个独立、离线、单文件的交互式 HTML 浏览页（“结果与问题”/ Content / Schema / Tool 四个视图），可以在页面内切换版本，并在三个层面上并排对比。差异高亮可以开关，不改变所比较的版本。全程严格只读。

## 流程

1. 确定工作区输入：默认是当前项目的 `.evoontology/`；用户给出明确路径时用该路径。核心接受准确的工作区、`.evoontology` 容器或项目根目录，并根据请求的版本在任意深度查找唯一匹配的嵌套工作区。有多个工作区匹配时，列出候选并询问准确路径，不猜测。
2. 确定初始显示的版本：默认 `active`（`active.json` 指向的版本）。明确指定 `ontology_vN` 只改变页面的初始选择，从不改动 `active.json`；所有可用版本都会嵌入页面。
3. 调用 `evo-semantic` MCP 工具 `visualize_ontology`（唯一的渲染入口），传入工作区的绝对路径，以及可选的 `version` 和 `open_browser`。不要运行 `python -m evoontology.visualization`。

4. `presentation:"codex"`（沿用上游名称）只启动本机回环预览服务，并返回 html_path 和 browser_url；它不会打开外部浏览器。在 Codex 桌面版中，用 presentation:"codex" 和 open_browser:false 调用 visualize_ontology，再用可用的 open_in_codex 工具打开 browser_url：target:{type:"browser",url:browser_url}，placement:"right"。在 Claude Code（或其他宿主）中用同样的调用，再用宿主的浏览器工具打开 browser_url（桌面版浏览器面板、Chrome 扩展或浏览器 MCP）。可以时复用预览标签页。没有浏览器工具时，明确返回 URL 和 HTML 路径，不声称页面已打开。用户明确要求外部浏览器时，用 presentation:"external"。不会重复打开两次浏览器。

`evo-semantic` MCP 服务随包放在 `vendor/evoontology/`；在 Codex 和 Claude Code 中的登记方法见本工作流包的 `vendor/evoontology/INSTALL.md`。

## 边界

- 不在本 skill 内实现 HTML 生成；所有渲染都在 EvoOntology 核心（`evoontology.visualization`）中。
- 绝不修改构建、演化、运行时、`active.json`、`versions/` 或其他本体/演化状态。
- 错误要明确说出：工作区未初始化、没有生效版本、请求的版本不存在，或有多个嵌套工作区匹配。失效引用只产生警告，绝不编造图对象。
- 内容边遵循语义模型：实线的语义关系连接 Term，点线的结构引用按 schema 引用规则挂接 Mapping、Constraint 和 Evidence 记录。

“结果与问题”页面区分语义覆盖、观察到的执行和独立评测。点击一个问题，会高亮与它关联的语义对象。终态运行摘要显示带来源标注的指标和公开任务回放；不暴露保留的验证用例。缺少报告或执行时，保持明确的空状态。绝不为填满页面而编造示例。
