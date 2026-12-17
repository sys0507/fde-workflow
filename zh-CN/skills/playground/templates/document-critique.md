# 文档审阅模板

页面用于审阅和点评文档时使用本模板：SKILL.md、README、规格、提案，或任何需要以同意/拒绝/评论方式给出结构化反馈的文本。

## 布局

```
+---------------------------+--------------------+
|                           |                    |
|  Document content         |  Suggestions panel |
|  with line numbers        |  (filterable list) |
|  and suggestion           |  • Approve         |
|  highlighting             |  • Reject          |
|                           |  • Comment         |
|                           |                    |
+---------------------------+--------------------+
|  Prompt output (approved + commented items)    |
|  [ Copy Prompt ]                               |
+------------------------------------------------+
```

## 主要组成

### 文档面板（左）
- 带行号显示完整文档
- 用彩色左边框高亮有建议的行
- 按状态用颜色区分：待处理（琥珀色）、已同意（绿色）、已拒绝（半透明红色）
- 点击建议卡片，滚动到对应的行

### 建议面板（右）
- 筛选标签：全部 / 待处理 / 已同意 / 已拒绝
- 顶部显示各状态的数量
- 每张建议卡片显示：
  - 行引用（例如“第 3 行”或“第 17-24 行”）
  - 建议内容
  - 操作按钮：同意 / 拒绝 / 评论（已决定的显示“重置”）
  - 可选的文本框，供用户写评论

### 提示词输出（底部）
- 只根据已同意的建议和用户评论生成提示词
- 分组：已同意的改进、其他反馈、已拒绝（供参考）
- 复制按钮，带“已复制”反馈

## 状态结构

```javascript
const suggestions = [
  {
    id: 1,
    lineRef: "Line 3",
    targetText: "description: Creates interactive...",
    suggestion: "The description is too long. Consider shortening.",
    category: "clarity",  // clarity, completeness, performance, accessibility, ux
    status: "pending",    // pending, approved, rejected
    userComment: ""
  },
  // ... more suggestions
];

let state = {
  suggestions: [...],
  activeFilter: "all",
  activeSuggestionId: null
};
```

## 把建议对应到行

解析 lineRef，把建议对应到文档行（使用“第 3 行”这类中文行引用时，相应修改下面的正则）：

```javascript
const suggestion = state.suggestions.find(s => {
  const match = s.lineRef.match(/Line[s]?\s*(\d+)/);
  if (match) {
    const targetLine = parseInt(match[1]);
    return Math.abs(targetLine - lineNum) <= 2; // fuzzy match nearby lines
  }
  return false;
});
```

## 文档渲染

处理行内的 markdown 格式：

```javascript
// Skip ``` lines, wrap content in code-block-wrapper
if (line.startsWith('```')) {
  inCodeBlock = !inCodeBlock;
  // Open or close wrapper div
}

// Headers
if (line.startsWith('# ')) renderedLine = `<h1>...</h1>`;
if (line.startsWith('## ')) renderedLine = `<h2>...</h2>`;

// Inline formatting (outside code blocks)
renderedLine = renderedLine.replace(/`([^`]+)`/g, '<code>$1</code>');
renderedLine = renderedLine.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
```

## 生成提示词输出

只包含可以执行的条目：

```javascript
function updatePrompt() {
  const approved = state.suggestions.filter(s => s.status === 'approved');
  const withComments = state.suggestions.filter(s => s.userComment?.trim());

  if (approved.length === 0 && withComments.length === 0) {
    // Show placeholder
    return;
  }

  let prompt = 'Please update [DOCUMENT] with the following changes:\n\n';

  if (approved.length > 0) {
    prompt += '## Approved Improvements\n\n';
    for (const s of approved) {
      prompt += `**${s.lineRef}:** ${s.suggestion}`;
      if (s.userComment?.trim()) {
        prompt += `\n  → User note: ${s.userComment.trim()}`;
      }
      prompt += '\n\n';
    }
  }

  // Additional feedback from non-approved items with comments
  // Rejected items listed for context only
}
```

## 高亮样式

```css
.doc-line.has-suggestion {
  border-left: 3px solid #bf8700;  /* amber for pending */
  background: rgba(191, 135, 0, 0.08);
}

.doc-line.approved {
  border-left-color: #1a7f37;  /* green */
  background: rgba(26, 127, 55, 0.08);
}

.doc-line.rejected {
  border-left-color: #cf222e;  /* red */
  background: rgba(207, 34, 46, 0.08);
  opacity: 0.6;
}
```

## 预填建议

为某份文档制作审阅页面时：

1. 读取文档内容
2. 分析并生成建议，包含：
   - 具体的行引用
   - 清楚、可执行的建议
   - 类别标签（clarity 清晰、completeness 完整、performance 性能、accessibility 无障碍、ux 体验）
3. 把文档内容和建议数组都嵌入 HTML

## 用例示例

- 审阅 SKILL.md（定义质量、完整性、清晰度）
- 点评 README（文档质量、缺少的章节、说不清的解释）
- 审阅规格（需求是否清楚、遗漏的边界情况、歧义）
- 反馈提案（结构、论证、缺少的背景）
- 审阅代码注释（docstring 质量、行内注释是否有用）
