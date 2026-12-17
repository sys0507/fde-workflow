# 代码图模板

页面用于展示代码架构时使用本模板：组件关系、数据流、分层图、系统架构，并能通过交互评论给出反馈。

## 布局

```
+-------------------+----------------------------------+
|                   |                                  |
|  Controls:        |  SVG Canvas                      |
|  • View presets   |  (nodes + connections)           |
|  • Layer toggles  |  with zoom controls              |
|  • Connection     |                                  |
|    type filters   |  Legend (bottom-left)            |
|                   |                                  |
|  Comments (n):    +----------------------------------+
|  • List of user   |  Prompt output                   |
|    comments with  |  [ Copy Prompt ]                 |
|    delete buttons |                                  |
+-------------------+----------------------------------+
```

代码图页面用 SVG 画布绘制架构图。用户点击组件添加评论，评论会成为生成提示词的一部分。分层和连接筛选让用户聚焦系统的某些部分。

## 代码图的控件类型

| 选择 | 控件 | 示例 |
|---|---|---|
| 系统视图 | 预设按钮 | 完整系统、对话流程、数据流、Agent 系统 |
| 可见的层 | 复选框 | 客户端、服务端、SDK、数据、外部 |
| 连接类型 | 带颜色标识的复选框 | 数据流（蓝）、工具调用（绿）、事件（红） |
| 对组件的反馈 | 点击后弹出评论框 | 打开带文本框的弹窗填写反馈 |
| 缩放级别 | +/−/重置按钮 | 缩放 SVG 查看细节 |

## 画布渲染

使用 `<svg>` 元素，动态生成节点和路径。关键做法：

- **节点：** 圆角矩形，含标题和副标题（文件路径）
- **连接：** 带箭头标记的曲线（贝塞尔），按类型设定样式
- **分层组织：** 按 Y 方向的区间给节点分组（例如 y: 30-80 为客户端，y: 130-180 为服务端）
- **点击评论：** 点击节点 → 打开弹窗 → 保存评论 → 节点出现视觉标记
- **筛选：** 按层切换节点的可见性，按类型切换连接的可见性

```javascript
const nodes = [
  { id: 'api-client', label: 'API Client', subtitle: 'src/api/client.ts',
    x: 100, y: 50, w: 140, h: 45, layer: 'client', color: '#dbeafe' },
  // ...
];

const connections = [
  { from: 'api-client', to: 'server', type: 'data-flow', label: 'HTTP' },
  { from: 'server', to: 'db', type: 'data-flow' },
  // ...
];

function renderDiagram() {
  const visibleNodes = nodes.filter(n => state.layers[n.layer]);
  // Draw connections first (under nodes), then nodes
  connections.forEach(c => drawConnection(c));
  visibleNodes.forEach(n => drawNode(n));
}
```

## 连接类型与样式

定义 3–5 种连接类型，视觉样式各不相同：

| 类型 | 颜色 | 样式 | 用于 |
|---|---|---|---|
| `data-flow` | 蓝（#3b82f6） | 实线 | 请求/响应、数据传递 |
| `tool-call` | 绿（#10b981） | 虚线（6,3） | 函数调用、API 调用 |
| `event` | 红（#ef4444） | 短虚线（4,4） | 异步事件、发布/订阅 |
| `skill-invoke` | 橙（#f97316） | 长虚线（8,4） | 插件/skill 触发 |
| `dependency` | 灰（#6b7280） | 点线 | 导入/引用关系 |

箭头使用 SVG marker：

```html
<marker id="arrowhead-blue" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
  <polygon points="0 0, 8 3, 0 6" fill="#3b82f6"/>
</marker>
```

## 评论系统

代码图的关键特点是点击评论：

1. **点击节点** → 打开弹窗，显示组件名、文件路径和文本框
2. **保存评论** → 加入评论列表，给节点加上视觉标记（彩色边框）
3. **查看评论** → 侧栏列表，含组件名、评论预览和删除按钮
4. **删除评论** → 从列表移除，更新节点外观，重新生成提示词

评论应包含组件的背景信息：

```javascript
state.comments.push({
  id: Date.now(),
  target: node.id,
  targetLabel: node.label,
  targetFile: node.subtitle,
  text: userInput
});
```

## 代码图的提示词输出

提示词把系统背景和用户评论合在一起：

```
This is the [PROJECT NAME] architecture, focusing on the [visible layers].

Feedback on specific components:

**API Client** (src/api/client.ts):
I want to add retry logic with exponential backoff here.

**Database Manager** (src/db/manager.ts):
Can we add connection pooling? Current implementation creates new connections per request.

**Auth Middleware** (src/middleware/auth.ts):
This should validate JWT tokens and extract user context.
```

只包含用户添加的评论。没有显示完整系统时，说明哪些层可见。

## 预填真实数据

针对某个具体代码库，预先填入：

- **节点：** 15–25 个关键组件，用真实的文件路径
- **连接：** 20–40 条关系，依据实际的导入/调用
- **层：** 合乎逻辑的分组（界面、API、业务逻辑、数据、外部）
- **预设：** “完整系统”“仅前端”“仅后端”“数据流”

按层把节点排成水平带，间距一致。

## 分层配色（浅色主题）

| 层 | 节点填充色 | 说明 |
|---|---|---|
| 客户端/界面 | #dbeafe（blue-100） | React 组件、hooks、页面 |
| 服务端/API | #fef3c7（amber-100） | Express 路由、中间件、处理函数 |
| SDK/核心 | #f3e8ff（purple-100） | 核心库、SDK 封装 |
| Agent/逻辑 | #dcfce7（green-100） | 业务逻辑、Agent、处理器 |
| 数据 | #fce7f3（pink-100） | 数据库、缓存、存储 |
| 外部 | #fbcfe8（pink-200） | 第三方服务、API |

## 主题示例

- 代码架构探索（模块、导入、数据流）
- 微服务地图（服务、队列、数据库、API 网关）
- React 组件树（组件、hooks、context、状态）
- API 架构（路由、中间件、控制器、模型）
- Agent 系统（提示词、工具、skills、子代理）
- 数据管线（来源、转换、去向、调度）
- 插件/扩展架构（核心、插件、钩子、事件）
