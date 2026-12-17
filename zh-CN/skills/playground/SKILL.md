---
name: playground
description: 制作交互式 HTML 页面：自包含的单文件探索器，用户通过控件直观调整选项，实时看到效果，并复制出一段提示词。用户想要针对某个主题的 playground、探索器或交互工具时使用。
---

# 交互页面生成器

新建的通用 playground 是一个自包含的 HTML 文件，有交互控件、实时预览和可复制的提示词。用户提供了具体模板，或项目里已有具体模板时，保留该模板，只加入当前请求需要的交互。

页面文字和生成的提示词使用用户的语言。本 skill 和模板代码块里的英文界面文字只是示例，生成时换成对应的中文。

## 什么时候使用

用户想要针对某个主题的交互页面、探索器或可视化工具时使用，尤其是输入空间很大、偏视觉或有结构，难以用纯文字表达的时候。

## 先复用具体模板

- 在选择下面的通用模板之前，先查看用户给的模板或已有的认可页面。保留它的布局、内容层级、视觉风格和现有入口，调整内容和所需控件；不要把模板当作重新设计的视觉灵感。
- 要做展示客户痛点、拟做功能和预期效果的需求看板时，可用的话走同级 [review-project-requirements](../review-project-requirements/SKILL.md) 的流程：用 `scripts/build_board.py` 填充 `assets/board.html` 中已认可的浅色三列模板。保留它的配色、卡片、装饰插图和默认阅读控件，按实际需求调整内容、行数和高度。不要把那份 HTML 复制到本 skill，也不要套用下面的通用深色主题。
- 在需求看板流程中，“逐条审阅”指的是各行要便于比较，本身并不要求审批状态、评论、进度跟踪、来源查看、下载或保存功能。字号、间距和恢复默认控件已是默认模板的一部分；除非用户要求静态版本，否则保留。
- 复用具体模板时，遵循那个流程的约定。下面的通用提示词输出和 3–5 个预设，不是必须加到已有需求看板上的内容。
- 实现之前，说明复用哪个模板、需要做哪些小改动。交付之前，除了检查所要求的交互，还要把实际页面与该模板对照，只使用当前会话允许的验证方式。用户要自己看外观时，提供预览并说明视觉验看由用户完成。只有功能测试不能证明忠于模板。

## 新建通用页面

1. 从用户的请求中**判断页面类型**
2. 从 `templates/` **加载对应的模板**：
   - `templates/design-playground.md`：视觉设计选择（组件、布局、间距、颜色、字体）
   - `templates/data-explorer.md`：数据与查询构造（SQL、API、管线、正则）
   - `templates/concept-map.md`：学习与探索（概念图、知识缺口、范围梳理）
   - `templates/document-critique.md`：文档审阅（对建议做同意/拒绝/评论）
   - `templates/diff-review.md`：代码审阅（git diff、提交、PR，逐行评论）
   - `templates/code-map.md`：代码架构（组件关系、数据流、分层图）
3. **遵循所选模板的结构。** 没有完全合适的模板时，只在用户任务需要的地方调整最接近的那个。不要仅仅因为别的模板里有，就合并无关流程或加入多余的面板和功能。
4. **在允许的浏览器中打开并对照。** 遵守工作区的浏览器规则，检查所选模板的结构，并在桌面和窄屏上核实所要求的控件。

## 新建通用页面的核心要求

- **单个 HTML 文件。** 所有 CSS 和 JS 都内嵌，没有外部依赖。
- **实时预览。** 每次改动控件立即更新，没有“应用”按钮。
- **提示词输出。** 用自然语言，而不是罗列数值。只提非默认的选择。包含足够的背景，让人不看页面也能执行。实时更新。
- **复制按钮。** 复制到剪贴板，并短暂显示“已复制”。
- **合理的默认值和预设。** 第一次打开就好看。提供 3–5 个有名称的预设，一键把所有控件切到协调的组合。
- **深色主题。** 界面用系统字体，代码/数值用等宽字体。装饰从简。

## 状态管理方式

只用一个状态对象。每个控件写入它，每次渲染读取它。

```javascript
const state = { /* all configurable values */ };

function updateAll() {
  renderPreview(); // update the visual
  updatePrompt();  // rebuild the prompt text
}
// Every control calls updateAll() on change
```

## 提示词输出方式

```javascript
function updatePrompt() {
  const parts = [];

  // Only mention non-default values
  if (state.borderRadius !== DEFAULTS.borderRadius) {
    parts.push(`border-radius of ${state.borderRadius}px`);
  }

  // Use qualitative language alongside numbers
  if (state.shadowBlur > 16) parts.push('a pronounced shadow');
  else if (state.shadowBlur > 0) parts.push('a subtle shadow');

  prompt.textContent = `Update the card to use ${parts.join(', ')}.`;
}
```

## 要避免的常见错误

- 提示词只是罗列数值 → 写成自然的指令
- 一次给出太多控件 → 按关注点分组，把高级项放进可折叠区域
- 预览没有立即更新 → 每次改动控件都要立即重新渲染
- 没有默认值或预设 → 打开时是空的或坏的
- 有外部依赖 → CDN 一断，页面就不能用
- 提示词缺少背景 → 写足信息，让它离开页面也能执行
