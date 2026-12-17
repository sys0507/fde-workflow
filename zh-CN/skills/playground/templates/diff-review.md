# 代码差异审阅模板

页面用于审阅代码差异时使用本模板：git 提交、拉取请求、代码改动，支持逐行评论反馈。

## 布局

```
+-------------------+----------------------------------+
|                   |                                  |
|  Commit Header:   |  Diff Content                    |
|  • Hash           |  (files with hunks)              |
|  • Message        |  with line numbers               |
|  • Author/Date    |  and +/- indicators              |
|                   |                                  |
+-------------------+----------------------------------+
|  Prompt Output Panel (fixed bottom-right)            |
|  [ Copy All ]                                        |
|  Shows all comments formatted for prompt             |
+------------------------------------------------------+
```

差异审阅页面以语法高亮显示 git diff。用户点击某一行添加评论，评论会成为代码审阅反馈提示词的一部分。

## 差异审阅的控件类型

| 功能 | 控件 | 行为 |
|---|---|---|
| 逐行评论 | 点击任意一行差异 | 在该行下方打开文本框 |
| 评论标记 | 有评论的行上显示徽标 | 看出哪些行有反馈 |
| 保存/取消 | 评论框中的按钮 | 保存或放弃评论 |
| 复制提示词 | 提示词面板中的按钮 | 把全部评论复制到剪贴板 |

## 差异渲染

把差异数据解析成结构化格式再渲染：

```javascript
const diffData = [
  {
    file: "path/to/file.py",
    hunks: [
      {
        header: "@@ -41,13 +41,13 @@ function context",
        lines: [
          { type: "context", oldNum: 41, newNum: 41, content: "unchanged line" },
          { type: "deletion", oldNum: 42, newNum: null, content: "removed line" },
          { type: "addition", oldNum: null, newNum: 42, content: "added line" },
        ]
      }
    ]
  }
];
```

## 行类型的样式

| 类型 | 背景 | 文字颜色 | 前缀 |
|---|---|---|---|
| `context` | 透明 | 默认 | ` `（空格） |
| `addition` | 浅绿（浅色 #dafbe1 / 深色 rgba(46,160,67,0.15)） | 绿（浅色 #1a7f37 / 深色 #7ee787） | `+` |
| `deletion` | 浅红（浅色 #ffebe9 / 深色 rgba(248,81,73,0.15)） | 红（浅色 #cf222e / 深色 #f85149） | `-` |
| `hunk-header` | 浅蓝（浅色 #ddf4ff） | 蓝（浅色 #0969da） | `@@` |

## 评论系统

每行差异有唯一标识，用来跟踪评论：

```javascript
const comments = {}; // { lineId: commentText }

function selectLine(lineId, lineEl) {
  // Deselect previous
  document.querySelectorAll('.diff-line.selected').forEach(el =>
    el.classList.remove('selected'));
  document.querySelectorAll('.comment-box.active').forEach(el =>
    el.classList.remove('active'));

  // Select new
  lineEl.classList.add('selected');
  document.getElementById(`comment-box-${lineId}`).classList.add('active');
}

function saveComment(lineId) {
  const textarea = document.getElementById(`textarea-${lineId}`);
  const comment = textarea.value.trim();

  if (comment) {
    comments[lineId] = comment;
  } else {
    delete comments[lineId];
  }

  renderDiff(); // Re-render to show comment indicator
  updatePromptOutput();
}
```

## 提示词输出格式

生成结构化的代码审阅格式：

```javascript
function updatePromptOutput() {
  const commentKeys = Object.keys(comments);

  if (commentKeys.length === 0) {
    promptContent.innerHTML = '<span class="no-comments">Click on any line to add a comment...</span>';
    return;
  }

  let output = 'Code Review Comments:\n\n';

  commentKeys.forEach(lineId => {
    const lineEl = document.querySelector(`[data-line-id="${lineId}"]`);
    const file = lineEl.dataset.file;
    const lineNum = lineEl.dataset.lineNum;
    const content = lineEl.dataset.content;

    output += `📍 ${file}:${lineNum}\n`;
    output += `   Code: ${content.trim()}\n`;
    output += `   Comment: ${comments[lineId]}\n\n`;
  });

  promptContent.textContent = output;
}
```

## 行元素的数据属性

在每行元素上保存元数据，用于生成提示词：

```html
<div class="diff-line addition"
     data-line-id="0-1-5"
     data-file="src/utils/handler.py"
     data-line-num="45"
     data-content="subagent_id = tracker.register()">
```

## 预填真实数据

为某个提交生成差异查看页：

1. 运行 `git show <commit> --format="%H%n%s%n%an%n%ad" -p`
2. 把输出解析成 `diffData` 结构
3. 在页头部分加入提交的元数据

## 主题支持

同时支持浅色和深色模式：

```css
/* Light mode */
body { background: #f6f8fa; color: #1f2328; }
.file-card { background: #ffffff; border: 1px solid #d0d7de; }
.diff-line.addition { background: #dafbe1; }
.diff-line.deletion { background: #ffebe9; }

/* Dark mode */
body { background: #0d1117; color: #c9d1d9; }
.file-card { background: #161b22; border: 1px solid #30363d; }
.diff-line.addition { background: rgba(46, 160, 67, 0.15); }
.diff-line.deletion { background: rgba(248, 81, 73, 0.15); }
```

## 交互功能

- **悬停提示：** 悬停在行上时显示“点击添加评论”
- **评论标记：** 已保存评论的行显示徽标（💬）
- **浮动提示：** 复制后显示“已复制到剪贴板”
- **编辑已有评论：** 允许修改之前保存的评论

## 主题示例

- 审阅 git 提交（单个提交的差异，逐行评论）
- 审阅拉取请求（多个提交，文件级和行级评论）
- 比较代码差异（重构前后）
- 解决合并冲突（带注释显示两个版本）
- 代码审计（逐行列出安全审阅发现）
